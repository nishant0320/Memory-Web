from __future__ import annotations

import re
import time
import requests

from config import settings
from database.tigergraph import tg_client
from utils.gemini import count_tokens, generate_text, gemini_pricing_usd, parse_graph_context_payload


GRAPHRAG_BASE_URL = settings.GRAPHRAG_URL


def _normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def _extract_entities(query: str) -> list[str]:
    query_norm = _normalize(query)
    query_terms = set(query_norm.split())
    matched: list[str] = []
    seen: set[str] = set()

    # Generic words that should not drive entity matching.
    stop_words = {
        "sanctioned",
        "sanctions",
        "entity",
        "entities",
        "company",
        "individual",
        "person",
        "group",
        "holdings",
        "capital",
        "limited",
        "ltd",
        "inc",
        "llc",
        "corp",
        "fund",
        "trust",
        "offshore",
        "indirect",
        "exposure",
        "risk",
        "firm",
        "firms",
    }

    for entity in tg_client.list_entities():
        entity_norm = _normalize(entity)
        if not entity_norm or entity_norm in seen:
            continue

        entity_words = entity_norm.split()
        first_word = entity_words[0] if entity_words else ""
        first_is_generic = first_word in stop_words

        # Exact normalized match, unless first term is generic.
        if not first_is_generic and entity_norm in query_norm:
            matched.append(entity)
            seen.add(entity_norm)
            continue

        # Multi-word match on meaningful words only.
        meaningful_words = [word for word in entity_words if word not in stop_words and len(word) >= 4]
        if meaningful_words and all(word in query_terms for word in meaningful_words):
            matched.append(entity)
            seen.add(entity_norm)
            continue

        # First-word fuzzy match for distinctive non-generic names.
        if len(first_word) >= 8 and first_word not in stop_words and first_word in query_terms:
            matched.append(entity)
            seen.add(entity_norm)

    return matched


def _query_strategy(query: str, entity_count: int) -> tuple[bool, int]:
    query_lower = query.lower()
    use_ego = True
    depth = 2

    # 3-hop keywords — ownership chains, layering, cross-border.
    if any(
        kw in query_lower
        for kw in [
            "offshore",
            "jurisdiction",
            "ultimate",
            "ultimately",
            "beneficial owner",
            "beneficiar",
            "chain behind",
            "layered",
            "cross-border",
            "indirect exposure",
            "indirect",
            "layering",
            "shell layer",
            "how many shell",
        ]
    ):
        depth = 3

    # 4-hop keywords — full propagation queries.
    if any(
        kw in query_lower
        for kw in [
            "propagate",
            "downstream",
            "correspondent bank",
            "laundering path",
            "trace",
            "transaction flow",
            "degrees of separation",
            "offshore jurisdictions",
            "chain behind",
            "jurisdiction",
        ]
    ):
        depth = 4

    return use_ego, depth


def _edges_to_context(edges: list[dict]) -> str:
    if not edges:
        return "No graph context found for this query."
    lines: list[str] = []
    seen: set[tuple[str, str, str]] = set()
    for edge in edges:
        src = str(edge.get("source", ""))
        tgt = str(edge.get("target", ""))
        rel = str(edge.get("type", "LINKED"))
        key = (src, rel, tgt)
        if not src or not tgt or key in seen:
            continue
        seen.add(key)
        lines.append(f"{src}-[{rel}]->{tgt}")
    if not lines:
        return "No graph context found for this query."
    return "\n".join(sorted(lines))


def _local_graph_answer(query: str, graph_context: str, nodes: list[dict]) -> str:
    pattern = re.compile(r"(.+?)-\[(.+?)\]->(.+)")
    steps: list[str] = []
    for raw_line in graph_context.splitlines():
        line = raw_line.strip()
        match = pattern.fullmatch(line)
        if not match:
            continue
        src, rel, tgt = match.groups()
        steps.append(f"{src} {rel.lower().replace('_', ' ')} {tgt}")

    entities = [str(node.get("id", "")).strip() for node in nodes if str(node.get("id", "")).strip()]
    entities_part = ", ".join(entities[:10]) if entities else "No explicit entities listed"

    if steps:
        chain = "; ".join(steps[:6])
        return (
            f"Graph evidence for '{query}': {chain}. "
            f"Entities involved: {entities_part}. "
            "This answer is derived strictly from the traversal path."
        )

    return (
        f"Graph evidence for '{query}': {graph_context}. "
        f"Entities involved: {entities_part}. "
        "This answer is derived strictly from the traversal path."
    )


def _fallback_graph_context(query: str) -> tuple[str, list[dict], list[dict], list[str]]:
    entities = _extract_entities(query)
    use_ego, depth = _query_strategy(query, len(entities))

    if len(entities) >= 2 and not use_ego:
        graph_data = tg_client.get_shortest_path(entities[0], entities[-1])
    elif entities:
        graph_data = tg_client.get_ego_graph(entities, depth=depth)
    else:
        graph_data = {"nodes": [], "edges": [], "path": []}

    nodes = graph_data.get("nodes", [])
    edges = graph_data.get("edges", [])
    path = graph_data.get("path", [])

    context = _edges_to_context(edges)

    return context, nodes, edges, path


def _fetch_graph_context(query: str) -> tuple[str, list[dict], list[dict], list[str]]:
    try:
        response = requests.post(
            f"{GRAPHRAG_BASE_URL}/query",
            json={
                "query": query,
                "retriever": "HybridSearch",
                "top_k": 5,
                "num_hops": 3,
                "community_level": 2,
            },
            timeout=15,
        )
        response.raise_for_status()
        payload = response.json()
        context, nodes, edges, path = parse_graph_context_payload(payload)
        if context:
            return context, nodes, edges, path
    except Exception:
        pass

    return _fallback_graph_context(query)


async def run_graphrag(query: str) -> dict:
    t_graph_start = time.time()
    graph_context, nodes, edges, path = _fetch_graph_context(query)
    t_graph = round(time.time() - t_graph_start, 3)

    entity_list = ", ".join(n.get("id", "") for n in nodes if n.get("id"))
    prompt = (
        f"GRAPH PATH:\n{graph_context}\n\n"
        f"ENTITIES: {entity_list}\n\n"
        f"Q: {query}\n\n"
        "Answer in 2-3 sentences max. "
        "Name every entity involved using exact names from the graph. "
        "State the relationship chain clearly (A owns B, B controls C). "
        "Do not add information not in the graph above."
    )

    t_llm_start = time.time()
    fallback_text = "No graph-derived answer available."
    result = generate_text(
        prompt,
        system_instruction="Financial crime graph analyst. Be precise and concise. Use exact entity names.",
        max_tokens=256,
        fallback_text=fallback_text,
    )
    t_llm = round(time.time() - t_llm_start, 3)
    total_latency = round(t_graph + t_llm, 3)

    answer_text = result.text
    completion_tokens = result.completion_tokens
    if (
        answer_text.strip() == fallback_text
        and graph_context
        and "No graph context found" not in graph_context
    ):
        answer_text = _local_graph_answer(query, graph_context, nodes)
        completion_tokens = count_tokens(answer_text)

    total_tokens = result.prompt_tokens + completion_tokens

    return {
        "pipeline": "GraphRAG",
        "answer": answer_text,
        "prompt_tokens": result.prompt_tokens,
        "completion_tokens": completion_tokens,
        "total_tokens": total_tokens,
        "tokens_total": total_tokens,
        "latency_seconds": total_latency,
        "latency_ms": round(total_latency * 1000, 1),
        "graph_lookup_seconds": t_graph,
        "llm_seconds": t_llm,
        "cost_usd": round(gemini_pricing_usd(result.prompt_tokens, completion_tokens), 6),
        "graph_hops": 3,
        "graph_context": graph_context,
        "graph_nodes": nodes,
        "graph_edges": edges,
        "reasoning_path": path,
    }

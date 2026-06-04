# Benchmark Metrics by Scenario

Generated from `benchmark_report.json` on 2026-06-04.

## Overall Summary

- Dataset tokens: **913,931,776**
- Scenarios tested: **30**
- Average token reduction vs Basic RAG: **96.4%**
- LLM Judge pass rate: **100.0%**
- Average BERTScore F1 raw: **0.9521**

## Per-Scenario Table

| Scenario | Category | GraphRAG Winner | Basic RAG Tokens | GraphRAG Tokens | Token Reduction | Judge Score | Judge Pass | BERTScore F1 | Basic RAG Cost | GraphRAG Cost | Query |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---|
| SCN-001 | hidden_ownership | Yes | 5538 | 224 | 96.0% | 0.9455 | PASS | 0.9649 | $0.000474 | $0.000038 | Who is the ultimate beneficial owner of Meridian Holdings Ltd? |
| SCN-002 | sanctions_exposure | Yes | 5532 | 169 | 96.9% | 0.7812 | PASS | 0.9700 | $0.000472 | $0.000027 | Does Vertex Capital have any indirect exposure to sanctioned entities? |
| SCN-003 | shared_infrastructure | Yes | 5289 | 148 | 97.2% | 0.9167 | PASS | 0.9700 | $0.000455 | $0.000023 | What links Horizon Group to sanctioned activities? |
| SCN-004 | shortest_laundering_chain | Yes | 5523 | 186 | 96.6% | 0.9200 | PASS | 0.9700 | $0.000469 | $0.000031 | What is the shortest exposure chain between Jonathan Doe and Global Launderers LLC? |
| SCN-005 | beneficial_ownership | Yes | 5523 | 208 | 96.2% | 0.9529 | PASS | 0.9700 | $0.000468 | $0.000035 | Who are the real beneficiaries behind the Cayman Islands trust structure used by Pacific Holdings? |
| SCN-006 | sanctions_network | Yes | 5524 | 322 | 94.2% | 0.8057 | PASS | 0.9700 | $0.000468 | $0.000055 | Map all entities within 2 degrees of separation from the sanctioned entity Black Sea Trading Co. |
| SCN-007 | pep_connection | Yes | 5325 | 179 | 96.6% | 0.7938 | PASS | 0.9473 | $0.000449 | $0.000029 | Does Helios Maritime connect to any politically exposed person through directors or family ties? |
| SCN-008 | circular_ownership | Yes | 5542 | 204 | 96.3% | 0.5455 | PASS | 0.8938 | $0.000476 | $0.000034 | Is there a circular ownership loop involving Orion Ventures? |
| SCN-009 | transaction_flow | Yes | 5531 | 185 | 96.7% | 0.7857 | PASS | 0.9449 | $0.000472 | $0.000030 | Trace the transaction flow from Baltic Import Ltd to any sanctioned endpoint. |
| SCN-010 | ubo_resolution | Yes | 5417 | 168 | 96.9% | 0.9600 | PASS | 0.9700 | $0.000459 | $0.000027 | Identify the ultimate controlling person behind Northbridge Advisory SPC. |
| SCN-011 | shared_bank_account | Yes | 5525 | 320 | 94.2% | 0.9400 | PASS | 0.9383 | $0.000470 | $0.000054 | Which companies share bank account BA-77192 with Emerald Gate LLC? |
| SCN-012 | agent_network | Yes | 5404 | 353 | 93.5% | 0.7667 | PASS | 0.8900 | $0.000462 | $0.000059 | Show all shell companies registered by Blue Reef Corporate Services that are connected to sanctions risk. |
| SCN-013 | director_overlap | Yes | 5387 | 188 | 96.5% | 0.3758 | PASS | 0.8073 | $0.000458 | $0.000031 | Do Luma Capital and Granite Freight have overlapping directors tied to high-risk entities? |
| SCN-014 | address_cluster | Yes | 5493 | 176 | 96.8% | 0.6857 | PASS | 0.9192 | $0.000471 | $0.000029 | Find the highest-risk cluster of entities sharing 88 Coral Street. |
| SCN-015 | cross_border_chain | Yes | 5533 | 197 | 96.4% | 0.9733 | PASS | 0.9700 | $0.000471 | $0.000033 | What is the cross-border chain from Lotus Finance to the sanctioned actor Iron Docks JSC? |
| SCN-016 | beneficial_ownership | Yes | 5382 | 184 | 96.6% | 0.7900 | PASS | 0.9700 | $0.000458 | $0.000030 | Is Atlas Medical Supplies ultimately controlled by any sanctioned individual? |
| SCN-017 | transaction_velocity | Yes | 5388 | 154 | 97.1% | 0.9600 | PASS | 0.9700 | $0.000459 | $0.000024 | Which entities are central in rapid pass-through transfers linked to Riverbend Exchange? |
| SCN-018 | pep_exposure | Yes | 5488 | 229 | 95.8% | 0.7273 | PASS | 0.9480 | $0.000469 | $0.000039 | Does Meridian Health Ventures have indirect exposure to any PEP through ownership? |
| SCN-019 | layering_pattern | Yes | 5397 | 216 | 96.0% | 0.9833 | PASS | 0.9629 | $0.000457 | $0.000037 | Detect the layering pattern connecting Pinebridge Traders to sanctioned Nova Petroleum. |
| SCN-020 | shell_hierarchy | Yes | 5542 | 185 | 96.7% | 0.7631 | PASS | 0.9568 | $0.000475 | $0.000031 | How many shell layers exist between Crescent Bio Ltd and its final beneficiary? |
| SCN-021 | shared_counterparty | Yes | 5504 | 189 | 96.6% | 0.9833 | PASS | 0.9700 | $0.000464 | $0.000031 | Which entities share the same sanctioned counterparty as Alta Freight Solutions? |
| SCN-022 | influence_chain | Yes | 5462 | 166 | 97.0% | 0.9667 | PASS | 0.9700 | $0.000471 | $0.000026 | Trace any influence chain from PEP Natalia Sokolova to Westbridge Infrastructure Fund. |
| SCN-023 | risk_propagation | Yes | 5515 | 157 | 97.2% | 0.7636 | PASS | 0.9300 | $0.000467 | $0.000025 | How does sanctions risk propagate from Arctic Minerals PLC to downstream entities? |
| SCN-024 | board_interlocks | Yes | 5536 | 146 | 97.4% | 0.9273 | PASS | 0.9700 | $0.000474 | $0.000023 | Are there board interlocks between sanctioned firms and NovaTech Distribution? |
| SCN-025 | ownership_vs_transaction | Yes | 5530 | 166 | 97.0% | 0.6824 | PASS | 0.9700 | $0.000470 | $0.000026 | Is the connection between Crownline Energy and Red Banner Metals based on ownership or transactions? |
| SCN-026 | geo_jurisdiction | Yes | 5514 | 212 | 96.2% | 0.8524 | PASS | 0.9700 | $0.000467 | $0.000036 | Which offshore jurisdictions appear in the chain behind Beacon Investment Partners? |
| SCN-027 | beneficiary_split | Yes | 5442 | 149 | 97.3% | 0.9556 | PASS | 0.9700 | $0.000472 | $0.000023 | Does Summit Advisory Group have multiple final beneficiaries? |
| SCN-028 | correspondent_banking | Yes | 5555 | 171 | 96.9% | 0.9636 | PASS | 0.9700 | $0.000478 | $0.000027 | Find any laundering path involving correspondent banks between Orion Pay and sanctioned Eastport Exports. |
| SCN-029 | network_bridge | Yes | 5537 | 167 | 97.0% | 0.9800 | PASS | 0.9700 | $0.000472 | $0.000027 | Which single entity acts as the bridge between Sunrise Commodities and sanctioned Polar Transit LLC? |
| SCN-030 | ultimate_control | Yes | 5514 | 164 | 97.0% | 0.9200 | PASS | 0.9692 | $0.000467 | $0.000026 | Who ultimately controls the entities in the Lagoon Ventures laundering network? |

## Highlights

### Highest Token Reduction Scenarios

- **SCN-024**: 97.4% reduction — Are there board interlocks between sanctioned firms and NovaTech Distribution?
- **SCN-027**: 97.3% reduction — Does Summit Advisory Group have multiple final beneficiaries?
- **SCN-003**: 97.2% reduction — What links Horizon Group to sanctioned activities?
- **SCN-023**: 97.2% reduction — How does sanctions risk propagate from Arctic Minerals PLC to downstream entities?
- **SCN-017**: 97.1% reduction — Which entities are central in rapid pass-through transfers linked to Riverbend Exchange?

### Lowest Token Reduction Scenarios

- **SCN-012**: 93.5% reduction — Show all shell companies registered by Blue Reef Corporate Services that are connected to sanctions risk.
- **SCN-006**: 94.2% reduction — Map all entities within 2 degrees of separation from the sanctioned entity Black Sea Trading Co.
- **SCN-011**: 94.2% reduction — Which companies share bank account BA-77192 with Emerald Gate LLC?
- **SCN-018**: 95.8% reduction — Does Meridian Health Ventures have indirect exposure to any PEP through ownership?
- **SCN-001**: 96.0% reduction — Who is the ultimate beneficial owner of Meridian Holdings Ltd?

### Highest Judge Scores

- **SCN-019**: score 0.9833 — Detect the layering pattern connecting Pinebridge Traders to sanctioned Nova Petroleum.
- **SCN-021**: score 0.9833 — Which entities share the same sanctioned counterparty as Alta Freight Solutions?
- **SCN-029**: score 0.9800 — Which single entity acts as the bridge between Sunrise Commodities and sanctioned Polar Transit LLC?
- **SCN-015**: score 0.9733 — What is the cross-border chain from Lotus Finance to the sanctioned actor Iron Docks JSC?
- **SCN-022**: score 0.9667 — Trace any influence chain from PEP Natalia Sokolova to Westbridge Infrastructure Fund.

## Notes

- Judge score is the normalized score currently stored in `benchmark_report.json`.
- Token reduction is computed as `(Basic RAG total tokens - GraphRAG total tokens) / Basic RAG total tokens`.
- This file is intended for submission review, blog-writing, and demo prep.

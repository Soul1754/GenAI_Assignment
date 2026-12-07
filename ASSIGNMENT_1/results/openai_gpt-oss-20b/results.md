# Assignment 1 results

Model: `openai/gpt-oss-20b`. Scores refer to the six predictions evaluated in the final report.

| Pair | Strategy | Gold type | Predicted type | Type match | Claim agreement | Explanation (1–5) |
|---|---|---|---|---|---|---:|
| pair1 | [direct](../../outputs/openai_gpt-oss-20b/pair1_direct.json) | replication failure | effect size disagreement | no | Yes | 3 |
| pair1 | [evidence_comparison](../../outputs/openai_gpt-oss-20b/pair1_evidence_comparison.json) | replication failure | replication failure | yes | Yes | 3 |
| pair2 | [direct](../../outputs/openai_gpt-oss-20b/pair2_direct.json) | replication failure | contradictory results | no | Partial | 3 |
| pair2 | [evidence_comparison](../../outputs/openai_gpt-oss-20b/pair2_evidence_comparison.json) | replication failure | replication failure | yes | Partial | 4 |
| pair3 | [direct](../../outputs/openai_gpt-oss-20b/pair3_direct.json) | methodological disagreement | methodological disagreement | yes | Yes | 4 |
| pair3 | [evidence_comparison](../../outputs/openai_gpt-oss-20b/pair3_evidence_comparison.json) | methodological disagreement | methodological disagreement | yes | Yes | 4 |

Direct prompting matched 1 of 3 gold labels and averaged 3.3/5 for explanation quality. Revised evidence comparison matched 3 of 3 and averaged 3.7/5. The revision was developed after reviewing errors on these same pairs.

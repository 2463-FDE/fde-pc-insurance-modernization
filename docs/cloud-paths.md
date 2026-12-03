# Optional cloud teaching paths

Local execution is the only baseline. These mappings preserve the curriculum’s AWS, GCP, and Both paths without provisioning resources or claiming equivalent service behavior. Live model calls go only through the FDE program gateway (`docs/model-access.md`).

| Week | Local baseline | AWS path | GCP path | Both path |
| --- | --- | --- | --- | --- |
| 1 | `DeterministicSummaryGateway` | Bedrock model access and Converse-style adapter, quotas, cross-region inference, optional guardrails | approved model adapter and parity evidence for Gemini/Claude placement | identical gateway contract, structured-output cases, budget and latency comparison |
| 2 | plain-text corpus and keyword retriever | Chroma on an optional ECS-oriented map | Chroma on GKE plus BigQuery/Vertex AI Search trade-off map | same eval set and citation contract across placements |
| 3 | tool schemas and local audit | OTLP to an ADOT/CloudWatch/X-Ray design | OTLP to a Cloud Trace design | portable semantic attributes and correlation IDs |
| 4 | no orchestration runtime | ChatBedrock adapter behind the gateway | provider-swap adapter and Gemini Enterprise mock connector analysis | one typed state schema and human interrupt contract |
| 5 | relational relationship JSON export | self-managed Neo4j topology map | self-managed/Aura connectivity and data-gravity map | placement memo comparing data movement, governance, query cost, and operations |

## Safety

No Terraform, Ansible, cloud CLI, hosted service, cloud credential, or email sender is required by this repository. The only model endpoint is the FDE program gateway, reached with the learner's own gateway key. A learner may add optional profiles only when their task calls for them. Instructions must stop at plan, configuration, or mock/evaluation boundaries unless a separately authorized environment exists.

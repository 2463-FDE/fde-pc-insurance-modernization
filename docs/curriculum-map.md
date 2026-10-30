# Weeks 1–5 curriculum map

The accepted curriculum is authoritative. This map states where the starter creates practice surfaces without reproducing the private source or completing learner deliverables.

| Week | Verified objective cluster | Implemented baseline | Unsolved learner request | Optional placement only |
| --- | --- | --- | --- | --- |
| 1 | Production LLM engineering, model/provider choice, Bedrock invocation concepts, quotas/retry, cost, structured output, prompting, guardrails, validation, regression evidence | `ModelGateway` contract and deterministic zero-cost fallback | `JVM-101`: provider-backed, budgeted, validated summary path | AWS Bedrock first; GCP provider parity and Both comparison documented, never called by default |
| 2 | RAG ingestion/chunking, embeddings, Chroma modes, dense/sparse/hybrid retrieval, reranking, evaluation and failure analysis | Claim-scoped keyword retriever, synthetic corpus, visible evaluation cases | `JVM-202`: Chroma ingestion, citations, strategy comparison, evaluation harness | ECS/GKE Chroma, BigQuery, Vertex AI Search placement maps only |
| 3 | LangChain single agents, tool schemas/errors/idempotency, MCP, memory/state, human approval, tracing and structured logs | Two read-only tool schemas and server permission boundary | `JVM-303`: one bounded adjuster assistant with approval and OTel-compatible evidence | ADOT/CloudWatch/X-Ray and Google Cloud Trace export maps only |
| 4 | Multi-agent patterns, LangGraph state/checkpoints/interrupts, CrewAI Crews/Flows, typed handoffs, budgets, correlation, provider swap | `WorkflowCheckpointStore` protocol; no runtime or agent swarm | `JVM-404`: catastrophe intake orchestration with a defended framework choice | Provider swap and Gemini Enterprise mock-MCP discussion only |
| 5 | Property graphs, Cypher, constraints/indexes/import, GraphRAG retrievers, Chroma plus Neo4j, context assembly, grounding and cost | Relational relationship export explicitly labeled non-Neo4j | `JVM-505`: graph model, local Neo4j profile, Cypher/evaluation evidence, GraphRAG trade-off | Self-managed versus Aura and cross-cloud topology maps only |

## Deliberate non-placement

Kafka/event-driven pipelines begin in Week 6, Terraform/Ansible/CI/CD in Week 7, observability/SRE depth in Week 8, security/governance hardening in Week 9, and production rollout in Week 10. This solo repository may introduce a concept needed for safe baseline behavior, such as authorization, audit logs, or trace-compatible fields, but it does not turn later-week objectives into completed Weeks 1–5 assignments.

## Delivery rhythm

Each request asks learners for executable behavior, evaluation or trace evidence, an architecture decision, and an executive/technical explanation. The repository does not score these artifacts. The scenario assets provide formative ambiguity, constraints, delayed pushback, and coaching questions only.

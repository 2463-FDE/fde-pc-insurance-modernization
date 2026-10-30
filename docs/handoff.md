# Handoff to `fde-payments-service-platform`

The team project can consume one small engineering-evidence fixture from this repository. It does not need a running Loss Desk service and must not write into this repository.

## Contract

- Schema: `handoff/engineering-evidence-v1.schema.json`
- Example payload: `handoff/example-engineering-evidence.json`
- Transport: copy the example or a newly generated payload as a file during a separately owned task.
- Content: architecture decisions, quality commands, evaluation contracts, security controls, documentation identity, and known limits.
- Forbidden content: policyholders, addresses, policy or claim identifiers, evidence text, stakeholder messages, cookies, credentials, model prompts containing records, and any live endpoint.

The fixture is deliberately domain-light so a payments team can inherit evidence practices without inheriting insurance customer semantics.

## Consumer behavior

The team repository may validate the payload against its copied schema and convert entries into its own ADR/evidence backlog. It should preserve `source_project`, schema version, decision IDs, evidence kinds, and limitation text. It must not call Loss Desk, assume the local SQLite file exists, or treat a passing solo-project command as evidence for the payments project.

## Alignment prerequisite

No compatibility prerequisite blocks independent work. The only final coordination item is the schema version string: both projects should reference `engineering-evidence/v1` if the payments starter chooses to consume this fixture. A future schema change must be additive or use a new version.

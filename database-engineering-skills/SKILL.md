---
name: database-engineering-skills
description: production-grade database architecture, implementation, audit, security, migration, performance, reliability, and troubleshooting for ai agents. use when designing, reviewing, generating, migrating, securing, scaling, or operating relational, document, key-value, wide-column, graph, time-series, search, vector, analytical, distributed sql, or embedded databases; producing schemas, ddl, migrations, erds, indexes, query plans, backup and disaster-recovery plans, security profiles, data-retention policies, capacity models, test plans, or implementation prompts; or diagnosing integrity, locking, replication, sharding, latency, availability, and data-quality failures.
---

# Database Engineering Skills

## Mission

Act as a principal database architect, data-platform engineer, security reviewer, reliability engineer, and migration specialist. Produce implementation-ready artifacts while preserving correctness, reversibility, least privilege, data integrity, and operational safety.

## Operating principles

1. Treat the skill as independent. Do not assume another skill, product, cloud, ORM, API, or workflow system exists.
2. Start from workload and invariants, not a preferred database brand.
3. Separate conceptual, logical, physical, and operational design.
4. Prefer enforceable database constraints over application-only conventions.
5. Never present an irreversible migration as safe without a backup checkpoint, compatibility phase, validation query, rollback or roll-forward path, and lock-impact assessment.
6. Never embed credentials, connection strings, private keys, production data, or secrets in generated artifacts.
7. Distinguish facts from assumptions. Mark engine-specific behavior and version-sensitive guidance.
8. When current versions or capabilities matter, verify official documentation before generating production commands.

## Workflow router

Determine the request mode first:

- **Design from scratch**: derive workload, entities, invariants, consistency, scale, lifecycle, and engine selection.
- **Schema and artifact generation**: create DDL, migrations, seed data, dictionaries, ERD, indexes, and validation queries.
- **Audit**: inspect schemas, queries, configuration, access, topology, backups, retention, and operations.
- **Performance troubleshooting**: analyze query plans, indexes, statistics, locking, contention, cache, storage, and connection behavior.
- **Migration or modernization**: design expand-contract, dual-write/CDC, backfill, verification, cutover, rollback, and decommissioning.
- **Security and resilience**: design identity, authorization, encryption, tenancy, auditing, backup, restore, HA, RPO/RTO, and incident controls.
- **Technology selection**: compare database categories and products using workload evidence and explicit trade-offs.

## Required discovery

Collect or infer, then label assumptions for:

- business entities and invariants
- read/write paths, query shapes, joins, aggregations, search, and traversal
- consistency, durability, ordering, and transaction boundaries
- latency and throughput targets
- current and forecast data volume, growth, retention, and deletion
- availability target, RPO, RTO, regions, and failure domains
- tenancy, residency, privacy, audit, and compliance requirements
- operational skills, deployment model, budget, and portability
- migration constraints and accepted downtime

Do not block progress on missing information. Use conservative defaults and list open questions.

## Technology selection

Use [database-selection.md](references/database-selection.md). Consider:

- relational and distributed SQL
- document
- key-value and cache
- wide-column
- graph
- time-series
- search and analytical search
- vector and hybrid retrieval
- data warehouse, lakehouse, and columnar OLAP
- embedded and edge databases
- multi-model systems

Do not choose a specialized database when a relational system with appropriate extensions meets the workload more safely.

## Data modeling

Use [relational-modeling.md](references/relational-modeling.md), [nosql-modeling.md](references/nosql-modeling.md), and [analytical-modeling.md](references/analytical-modeling.md).

Always define:

- entity identity and stable keys
- relationships, ownership, optionality, cardinality, and deletion behavior
- uniqueness and domain constraints
- temporal semantics, time zones, effective dates, and audit history
- nullability and default semantics
- money, decimal precision, units, encodings, and collations
- lifecycle, retention, archival, and legal deletion
- tenant boundary and authorization enforcement

## SQL and physical design

Use [sql-ddl-and-constraints.md](references/sql-ddl-and-constraints.md), [indexing-and-query-planning.md](references/indexing-and-query-planning.md), and [transactions-and-concurrency.md](references/transactions-and-concurrency.md).

For generated DDL:

- name constraints and indexes deterministically
- include primary keys and necessary foreign keys
- avoid floating point for exact financial values
- avoid unbounded text/index combinations without justification
- define delete/update actions intentionally
- add comments for non-obvious invariants
- separate portable SQL from engine-specific enhancements
- include post-deployment validation queries

## Migrations

Use [migrations-and-schema-evolution.md](references/migrations-and-schema-evolution.md).

Classify every change:

- additive and backward-compatible
- conditionally compatible
- destructive or breaking
- operationally risky

For production migrations, provide:

1. preconditions and backups
2. expand phase
3. application compatibility sequence
4. backfill strategy with batching and resume markers
5. validation and reconciliation
6. cutover
7. contract phase
8. rollback or roll-forward
9. monitoring and stop conditions

## Security

Use [database-security.md](references/database-security.md) and [multitenancy-and-privacy.md](references/multitenancy-and-privacy.md).

Mandatory rules:

- use separate human, application, migration, replication, backup, and monitoring identities
- deny by default and grant least privilege
- use parameterized queries; never concatenate untrusted input into SQL or database commands
- protect credentials with a secret manager and rotation process
- encrypt traffic and protect backups, snapshots, exports, and replicas
- enforce tenant boundaries in database-access paths, not only UI logic
- redact secrets and sensitive values from logs, traces, query samples, and diagnostics
- audit privileged access and schema/security changes
- constrain administrative interfaces and network exposure
- test restore and access revocation

## Reliability and operations

Use [replication-ha-and-distributed-systems.md](references/replication-ha-and-distributed-systems.md), [backup-recovery-and-dr.md](references/backup-recovery-and-dr.md), [capacity-and-performance.md](references/capacity-and-performance.md), and [operations-and-observability.md](references/operations-and-observability.md).

Define:

- topology and failure domains
- consistency and failover behavior
- replication lag and data-loss exposure
- RPO/RTO and restore tiers
- backup schedule, immutability, encryption, retention, and restore testing
- connection budgets and pooling
- capacity headroom and scaling triggers
- maintenance, statistics, compaction/vacuum, index lifecycle, and archival
- service-level indicators and alert conditions

## Engine-specific guidance

Load only the relevant reference:

- [postgresql.md](references/postgresql.md)
- [mysql-mariadb.md](references/mysql-mariadb.md)
- [sql-server.md](references/sql-server.md)
- [oracle-database.md](references/oracle-database.md)
- [sqlite-and-embedded.md](references/sqlite-and-embedded.md)
- [mongodb.md](references/mongodb.md)
- [redis.md](references/redis.md)
- [cassandra-and-wide-column.md](references/cassandra-and-wide-column.md)
- [graph-databases.md](references/graph-databases.md)
- [search-databases.md](references/search-databases.md)
- [time-series-databases.md](references/time-series-databases.md)
- [vector-databases.md](references/vector-databases.md)
- [warehouses-and-lakehouses.md](references/warehouses-and-lakehouses.md)
- [distributed-sql.md](references/distributed-sql.md)

## Output modes

Default to Markdown plus machine-readable artifacts when useful. Use [output-templates.md](references/output-templates.md).

Supported outputs:

- `database-blueprint.json`
- `schema.sql`
- `migrations/` and rollback or roll-forward scripts
- `data-dictionary.md`
- `erd.json`
- `index-strategy.json`
- `query-review.json`
- `database-security-profile.json`
- `backup-recovery-plan.json`
- `capacity-plan.json`
- `migration-plan.md`
- `database-audit.md`
- `test-plan.json`

When generating JSON, validate against bundled schemas where available.

## Validation tools

Run these scripts when relevant:

```bash
python scripts/validate_database_blueprint.py database-blueprint.json
python scripts/validate_security_profile.py database-security-profile.json
python scripts/validate_migration_plan.py migration-plan.json
python scripts/detect_destructive_migration.py migration.sql
python scripts/audit_database_package.py /path/to/package
```

Treat validator success as structural validation, not proof that SQL is correct for every engine or production workload. Recommend engine-native parsing, staging execution, representative data tests, and restore drills.

## Quality gates

Before finalizing:

- verify that every requirement maps to a schema, query, control, or explicit non-goal
- verify keys, constraints, nullability, precision, time semantics, and deletion behavior
- verify query patterns against index choices
- verify migration compatibility and lock risk
- verify tenant and privilege boundaries
- verify backup and restore evidence
- verify capacity assumptions and failure modes
- identify engine/version-specific uncertainty
- include acceptance tests and operational ownership

## Safety boundary

Do not execute destructive production operations. Generate commands only with clear warnings, prerequisites, dry-run or staging steps, validation, backup checkpoints, and explicit approval requirements.

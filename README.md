# Database Engineering Skills

Production-grade database architecture, schema design, migration, security, performance, reliability, audit, and troubleshooting guidance for AI agents.

## Coverage

Relational and distributed SQL, document, key-value, wide-column, graph, time-series, search, vector, analytical, lakehouse, and embedded databases. The skill is vendor-neutral with engine-specific references for PostgreSQL, MySQL/MariaDB, SQL Server, Oracle, SQLite, MongoDB, Redis, Cassandra, graph, search, time-series, vector, warehouse/lakehouse, and distributed SQL systems.

## Deliverables

- database blueprints and technology decisions
- SQL DDL, migrations, backfills, validation and rollback plans
- ERDs and data dictionaries
- index and query reviews
- security and multitenancy profiles
- backup, restore, RPO/RTO and disaster-recovery plans
- capacity, performance and operations plans
- database audits and troubleshooting reports

## Install

Upload `dist/skill.zip` to a compatible Skills interface.

## Validation

```bash
python -m unittest discover -s tests -v
python tools/validate_skill.py database-engineering-skills
python database-engineering-skills/scripts/audit_database_package.py database-engineering-skills
```

## Safety

The skill does not execute destructive production operations. Generated destructive or breaking changes require explicit review, backups, validation, compatibility planning, and rollback or roll-forward procedures.

## License

MIT

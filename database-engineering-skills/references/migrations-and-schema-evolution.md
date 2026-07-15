# Migrations and Schema Evolution

Prefer expand-contract. Add before removing. Deploy readers before writers when formats change. Backfill in resumable bounded batches. Avoid table rewrites and long blocking DDL during peak load. Validate row counts, checksums, null rates, constraints, and application behavior. For online migration define dual-read/write ownership, CDC ordering, reconciliation, cutover, rollback, and decommission criteria.

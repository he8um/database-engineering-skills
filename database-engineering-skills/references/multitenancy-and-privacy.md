# Multitenancy and Privacy

Choose database-per-tenant, schema-per-tenant, shared-table, or hybrid isolation based on risk, scale, operations, and residency. In shared tables, require tenant keys on all tenant-owned rows, tenant-aware uniqueness and indexes, authorization in every access path, and tests against cross-tenant joins. Use row-level security where reliable and still test application identities. Define classification, minimization, retention, legal hold, erasure, export, tokenization, and re-identification risk.

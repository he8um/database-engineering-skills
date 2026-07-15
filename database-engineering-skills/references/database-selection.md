# Database Selection

## Decision sequence
1. Define invariants and consistency.
2. Define dominant access paths.
3. Define transaction and join needs.
4. Define scale, locality, retention, and failure requirements.
5. Select the simplest category that satisfies the constraints.

## Categories
- Relational: strong integrity, transactions, joins, broad tooling.
- Distributed SQL: relational semantics with horizontal distribution, with latency and operational trade-offs.
- Document: aggregate-oriented data and flexible document evolution.
- Key-value: simple access by key, caching, sessions, counters, coordination with care.
- Wide-column: high write scale and query-first denormalized models.
- Graph: traversal-heavy connected data.
- Time-series: time-ordered ingestion, retention, downsampling.
- Search: relevance, text, faceting, aggregations; not primary truth by default.
- Vector: similarity retrieval; define metadata filters, freshness, deletion, and source-of-truth linkage.
- Warehouse/lakehouse: analytical scans and transformations, not low-latency transactional writes.
- Embedded: local-first, edge, desktop, mobile, and single-node workloads.

Avoid technology selection by popularity alone. Record rejected alternatives and exit criteria.

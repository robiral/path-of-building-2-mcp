# Migrate a contract

Build a consumer inventory before estimating scope. For each producer, reader or writer record owner, version, discovery method, deployment order and proof of migration. Include re-exports, dynamic lookup, generated clients, scripts, stored payloads, queued jobs and external consumers. Mark unknowns. A clean symbol search covers only direct references.

Define the target and rollback boundary. For internal callers shipped together, migrate them and remove the obsolete API in one verified change. For independent deployments, expand support first, migrate writers and stored data, then retire compatibility after a measured exit condition. Test each supported old/new pairing.

Example. Rename a persisted field. Deploy readers accepting both keys with a defined conflict policy. Keep writing the old key until all readers understand the new one. Switch writers, then backfill in resumable batches. Dry-run the transform, compare values and counts, rerun to show zero further changes and check a delayed old event.

Before cutover define what stops rollout, who can revert and how to restore access to new data. In the example, switch writers back while retaining dual readers. Reconstruct old keys before reverting readers. Rehearse against a copy. Delay destructive cleanup until recovery is proven and old traffic has cleared its retention window. Report migrated, remaining and unaccounted consumers.

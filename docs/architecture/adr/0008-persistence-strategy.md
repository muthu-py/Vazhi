# ADR-0008 · Temporary MVP state and durable PostgreSQL

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 183–185, 208–209, 272–275, 347. **Related decisions.** HLD-05, TS-05, LLD-D17.

## Context

Active sessions are transient. Durable settings, history and learning will eventually require persistence.

## Problem

Keep key-free initial startup while preserving a clear route to data durability.

## Decision drivers

Low setup burden, privacy, separate domain and storage models and controlled migrations.

## Alternatives considered

In-memory, Redis, SQLite, MySQL, document database and PostgreSQL were considered for different lifecycle stages.

## Decision

Use temporary in-memory session storage initially. PostgreSQL becomes mandatory for durable product data. Redis is conditional on shared transient state.

## Rationale

Different data lifetimes call for different storage guarantees.

## Positive consequences

No startup database dependency and a clear path to transactions and schema migrations.

## Negative consequences and trade-offs

In-memory state is lost on restart. Durable data later requires retention, backups and access controls.

## Implementation implications

Use inward repository contracts and design SQLAlchemy, psycopg and Alembic integration when introduced.

## Current implementation status

Storage remains documented and unimplemented.

## Future evolution

Introduce durable preference/history data, tested migrations and approved retention.

## Related requirements and decisions

FR-16.03/08/10, NFR-15, SC-06/07. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).

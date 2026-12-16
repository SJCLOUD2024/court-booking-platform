# ADR 0001: Use the Strangler Fig pattern to decompose the monolith

- **Status:** Accepted
- **Date:** 2026-12-16

## Context
The Court Hearing Booking System is a monolith: courts, hearings and notifications are deployed as a single application. Any change, however small, requires the whole application to be rebuilt, retested and redeployed. A fault in one area (e.g. notifications) can take down the entire service, and teams cannot release independently.

We want to move to independently deployable services without stopping feature delivery or taking on the risk of a large rewrite.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **Big-bang rewrite** – build all microservices, then switch over | Clean design from the start | High risk; no value delivered until the end; two systems maintained in parallel for a long time |
| **Leave as a monolith** | No migration effort | Slow, risky releases continue; problem gets worse as the codebase grows |
| **Strangler Fig** – extract one capability at a time behind a routing layer | Low risk; each step is small and reversible; value delivered continuously | Temporary duplication; routing layer is an extra component to run |

## Decision
Use the **Strangler Fig pattern**. An **Nginx** routing layer sits in front of the monolith. One capability at a time is extracted into its own service, and traffic is gradually routed to it. **Notifications** will be extracted first because it holds no data shared with other areas and has a clear boundary.

The switch between old and new code paths will be controlled by a **feature toggle**, so it can be turned off instantly if problems occur.

## Consequences
- ✅ Each extraction is small, tested and reversible, which reduces delivery risk
- ✅ The service stays available throughout the migration
- ✅ Demonstrates incremental refactoring (S22) and feature toggling (S20)
- ⚠️ Old and new code co-exist for a period; toggles must be removed once migration is complete to avoid "toggle debt"
- ⚠️ Nginx becomes a critical component and must be monitored

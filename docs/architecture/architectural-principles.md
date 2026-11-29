# Architectural principles

## Through the codebase

- Put business rules with the capability responsible for them. Keep workflow knowledge, navigation decisions, evidence evaluation, instruction wording and progression distinct.
- Use SOLID, separation of concerns and a small composition root to protect changes at boundaries. Add a port when a provider, persistence layer or test seam actually needs replaceability.
- Keep modules cohesive and imports acyclic. Introduce shared types only when their scope and consumers justify them.
- Keep runtime work incremental. An adapter or an independent deployment can be introduced when it serves an approved use case.
- Keep logs diagnostic and data collection minimal. Users control all external application actions. The product must clearly identify reported versus observed evidence.

Module-first placement reduces the files touched when one capability changes. Selective layering lets a pure rule module remain smaller than a task coordinator that wires multiple capabilities. Framework and storage details belong at the edges. Setup remains reproducible through pinned dependency resolution and independent tests.

Sources pp. 81–96, 117–132, 319 and 334–343. See [layers](architectural-layers.md), [boundary rules](module-dependencies.md) and [coding conventions](../design/coding-conventions.md).

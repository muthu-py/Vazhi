# Coding conventions

Use snake_case for Python packages, files and functions, PascalCase for classes and uppercase constants. TypeScript module directories use snake_case, ordinary file names camelCase, components PascalCase and hooks a camelCase name starting with `use`. Language resources use BCP 47 tags where appropriate and workflow resources use descriptive snake_case. API paths are lowercase and versioned. Test files follow pytest or the local Vitest/Playwright naming patterns.

Keep type checking strict and dependencies explicit. Prefer small modules and direct data structures. Put business invariants in domain/core code. Avoid framework helpers in pure decision policies. Public imports use `public.py` or `index.ts` when applicable. Shared code needs demonstrable consumers. Do not add speculative files to mirror a directory diagram.

Apply lint, formatting and tests before review. Track changes to requirements and design and avoid logging private user data. The [quality gates](../testing/quality-gates.md) list current commands and [module development](module-development-process.md) defines the approval flow. Source pp. 319 and 350–351.

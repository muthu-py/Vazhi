# Codebase structure

LLD-01 organizes a GitHub monorepo with separately installable applications. Frontend and backend each own dependency resolution, tests and image builds. The root owns integration, engineering documentation and repo automation.

## Iteration 0 physical scaffold

This snapshot lists the original Iteration 0 scaffold and excludes installed packages and generated output. The subsequent project skills are indexed in [agent skills](../development/agent-skills.md), and the [Iteration 1 planning and governance docs](../development/iteration-1/iteration-1-plan.md) extend the documentation baseline.

```text
vazhi/
├── .github/
│   ├── workflows/
│   │   └── ci.yml
│   └── dependabot.yml
├── backend/
│   ├── src/
│   │   └── vazhi/
│   │       ├── api/
│   │       │   └── v1/
│   │       │       └── technical.py
│   │       ├── bootstrap/
│   │       │   └── application.py
│   │       ├── core/
│   │       │   ├── config/
│   │       │   │   └── settings.py
│   │       │   └── logging/
│   │       │       └── configuration.py
│   │       ├── __init__.py
│   │       └── main.py
│   ├── tests/
│   │   └── integration/
│   │       └── api/
│   │           └── test_technical.py
│   ├── .dockerignore
│   ├── .python-version
│   ├── Dockerfile
│   ├── pyproject.toml
│   └── uv.lock
├── docs/
│   ├── api/
│   │   ├── overview.md
│   │   └── technical-endpoints.md
│   ├── architecture/
│   │   ├── adr/
│   │   │   ├── 0001-modular-monolith.md
│   │   │   ├── 0002-clean-architecture.md
│   │   │   ├── 0003-wispr-first-input.md
│   │   │   ├── 0004-rest-first-communication.md
│   │   │   ├── 0005-state-management.md
│   │   │   ├── 0006-deterministic-mvp.md
│   │   │   ├── 0007-container-deployment.md
│   │   │   ├── 0008-persistence-strategy.md
│   │   │   ├── 0009-module-first-codebase.md
│   │   │   ├── 0010-public-module-contracts.md
│   │   │   ├── 0011-coordinated-session-storage.md
│   │   │   ├── 0012-incremental-module-development.md
│   │   │   └── README.md
│   │   ├── architectural-layers.md
│   │   ├── architectural-principles.md
│   │   ├── communication-architecture.md
│   │   ├── cross-cutting-concerns.md
│   │   ├── deployment-architecture.md
│   │   ├── module-catalogue.md
│   │   ├── module-dependencies.md
│   │   ├── overview.md
│   │   ├── state-ownership.md
│   │   ├── system-data-flow.md
│   │   └── technology-stack.md
│   ├── decisions/
│   │   ├── decision-register.md
│   │   ├── open-decisions-and-risks.md
│   │   └── source-reference-index.md
│   ├── deployment/
│   │   ├── ci-cd-strategy.md
│   │   ├── docker-architecture.md
│   │   ├── environment-configuration.md
│   │   └── local-setup.md
│   ├── design/
│   │   ├── modules/
│   │   │   └── README.md
│   │   ├── codebase-structure.md
│   │   ├── coding-conventions.md
│   │   ├── integration-boundaries.md
│   │   ├── module-development-process.md
│   │   └── shared-contracts.md
│   ├── development/
│   │   ├── development-workflow.md
│   │   ├── iteration-0-report.md
│   │   ├── iteration-strategy.md
│   │   └── project-status.md
│   ├── product/
│   │   ├── feature-catalogue.md
│   │   ├── mvp-scope.md
│   │   ├── problem-and-users.md
│   │   ├── product-overview.md
│   │   └── product-workflow.md
│   ├── requirements/
│   │   ├── acceptance-criteria.md
│   │   ├── functional-requirements.md
│   │   ├── non-functional-requirements.md
│   │   ├── requirements-traceability.md
│   │   ├── system-constraints.md
│   │   └── use-cases.md
│   ├── testing/
│   │   ├── manual-testing-strategy.md
│   │   ├── quality-gates.md
│   │   └── test-strategy.md
│   └── README.md
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── App.tsx
│   │   │   ├── providers.ts
│   │   │   └── router.tsx
│   │   ├── infrastructure/
│   │   │   └── api/
│   │   │       └── health.ts
│   │   ├── modules/
│   │   │   └── presentation/
│   │   │       ├── pages/
│   │   │       │   └── FoundationPage.tsx
│   │   │       └── index.ts
│   │   ├── styles/
│   │   │   └── index.css
│   │   └── main.tsx
│   ├── tests/
│   │   ├── integration/
│   │   │   └── foundation.test.tsx
│   │   └── setup.ts
│   ├── .dockerignore
│   ├── .prettierignore
│   ├── Dockerfile
│   ├── eslint.config.js
│   ├── index.html
│   ├── nginx.conf
│   ├── package-lock.json
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
├── scripts/
│   └── README.md
├── tests/
│   ├── e2e/
│   │   ├── foundation.spec.ts
│   │   ├── package-lock.json
│   │   ├── package.json
│   │   └── playwright.config.ts
│   └── manual/
│       └── README.md
├── .editorconfig
├── .env.example
├── .gitattributes
├── .gitignore
├── .pre-commit-config.yaml
├── AGENTS.md
├── CONTRIBUTING.md
├── docker-compose.yml
└── README.md
```

## Intended evolved codebase

The target below preserves provisional LLD-01 locations. Existing files remain in use where they have real consumers. Follow future module approvals to finalize filenames and contracts. Curated shape from PDF pp. 319–351.

```
vazhi/
├── backend/                  # Installable src-layout Python application
├── frontend/                 # React/Vite browser application
├── tests/
│   ├── e2e/                  # Browser and API system verification
│   └── manual/               # Host and real-app protocols
├── docs/
│   ├── product/, architecture/adr/, requirements/
│   ├── design/modules/, api/, testing/, deployment/
│   └── development/, decisions/
├── scripts/                  # Shared developer automation as needed
├── .github/workflows/ and .github/dependabot.yml
├── docker-compose.yml, .env.example, .gitignore, .gitattributes
├── .editorconfig, .pre-commit-config.yaml
└── README.md, CONTRIBUTING.md, AGENTS.md, LICENSE (pending selection)
```

### Backend target

```
backend/
├── src/vazhi/
│   ├── __init__.py, main.py
│   ├── bootstrap/
│   │   └── application.py, dependencies.py, lifecycle.py
│   ├── api/
│   │   ├── router.py, dependencies.py, error_handlers.py
│   │   └── v1/
│   │       └── technical.py, router.py, sessions.py, interactions.py, preferences.py, schemas/
│   ├── modules/               # See package internals below
│   │   ├── conversation/, goal_understanding/, workflow_definition/
│   │   ├── navigation/, task_orchestration/, step_verification/
│   │   ├── guidance/, dictation_assistance/, user_preferences/
│   │   └── screen_understanding/, learning_performance/ (deferred)
│   ├── session/
│   │   ├── __init__.py, public.py
│   │   ├── application/ (session_service.py, interaction_service.py, ports.py)
│   │   ├── domain/ (session.py, session_snapshot.py)
│   │   └── infrastructure/ (in_memory_repository.py, session_lock_manager.py)
│   ├── shared/
│   │   ├── domain/ (identifiers.py, language.py)
│   │   ├── application/ (clock.py)
│   │   └── infrastructure/
│   └── core/
│       ├── config/settings.py
│       ├── logging/configuration.py
│       ├── errors/exceptions.py
│       └── security/
├── tests/
│   ├── unit/ (one folder per applicable module and session)
│   ├── integration/ (api/, interactions/, session/)
│   ├── contracts/
│   └── conftest.py
└── pyproject.toml, uv.lock, .python-version, Dockerfile, .dockerignore
```

Bootstrap composes the application. The API validates and serializes HTTP. Domain rules live inside capability packages. Session coordinates state and storage. Shared code requires actual cross-module usage. Core packages contain focused technical capabilities.

### Backend module internals

```
conversation/
├── __init__.py
├── public.py
├── application/
│   ├── conversation_service.py
│   └── interaction_router.py
├── domain/
│   ├── conversation_state.py
│   └── interaction_type.py
└── resources/
    └── command_aliases.json
```

```
goal_understanding/
├── __init__.py
├── public.py
├── application/
│   └── goal_understanding_service.py
├── domain/
│   ├── goal.py
│   ├── goal_type.py
│   └── goal_matcher.py
└── resources/
    └── goal_aliases.json
```

```
workflow_definition/
├── __init__.py
├── public.py
├── domain/
│   ├── workflow.py
│   ├── workflow_step.py
│   └── workflow_rules.py
├── infrastructure/
│   ├── json_workflow_loader.py
│   └── workflow_schema.py
└── resources/
    └── workflows/
        ├── gmail_send_email.json
        └── maps_public_transport.json
```

```
navigation/
├── __init__.py
├── public.py
└── domain/
    ├── navigation_engine.py
    ├── navigation_decision.py
    └── recovery_policy.py
```

```
task_orchestration/
├── __init__.py
├── public.py
├── application/
│   └── task_orchestrator.py
└── domain/
    ├── task.py
    ├── task_state.py
    ├── task_event.py
    ├── state_machine.py
    └── transition_policy.py
```

```
step_verification/
├── __init__.py
├── public.py
└── domain/
    ├── evidence.py
    ├── verification_result.py
    └── manual_verifier.py
```

```
guidance/
├── __init__.py
├── public.py
├── application/
│   └── guidance_service.py
├── domain/
│   └── guidance_instruction.py
└── resources/
    └── templates/
        ├── en-IN.json
        ├── ta-IN.json
        └── hi-IN.json
```

```
dictation_assistance/
├── __init__.py
├── public.py
├── application/
│   └── dictation_service.py
└── resources/
    └── templates/
        ├── en-IN.json
        ├── ta-IN.json
        └── hi-IN.json
```

```
user_preferences/
├── __init__.py
├── public.py
├── application/
│   └── preference_service.py
└── domain/
    ├── user_preferences.py
    └── preference_policy.py
```

### Frontend target

```
frontend/
├── src/
│   ├── main.tsx
│   ├── app/ (App.tsx, router.tsx, providers.ts, bootstrap.ts as needed)
│   ├── modules/
│   │   ├── presentation/, voice_input/, speech_synthesis/, user_preferences/
│   │   └── screen_observation/ (deferred)
│   ├── interaction/
│   │   ├── application/ (interactionCoordinator.ts, audioCoordinator.ts)
│   │   ├── contracts/ (interaction.types.ts)
│   │   └── state/ (interactionStore.ts)
│   ├── session/ (application/, contracts/, infrastructure/)
│   ├── shared/ (components/, contracts/, hooks/, utilities/)
│   ├── infrastructure/
│   │   ├── api/ (health.ts, httpClient.ts and apiError.ts as needed)
│   │   └── browser/
│   ├── localization/ (i18n.ts, locales/en-IN.json, locales/ta-IN.json, locales/hi-IN.json)
│   ├── config/
│   └── styles/
├── public/
├── tests/
│   ├── unit/ (voice_input/, speech_synthesis/, interaction/, user_preferences/)
│   ├── integration/ (presentation/, session/)
│   └── setup.ts
└── package.json, package-lock.json, tsconfig.json, vite.config.ts, eslint.config.js
    index.html, nginx.conf, Dockerfile, .dockerignore, .prettierignore
```

Presentation consumes application state and actions. Interaction and audio coordination manage local lifecycle. The session client projects backend state. Infrastructure implements browser/API edges, and localization contains UI resources.

### Frontend module internals

```
presentation/
├── index.ts
├── pages/
│   ├── AssistantPage.tsx
│   ├── WelcomePage.tsx
│   └── SettingsPage.tsx
├── components/
│   ├── VoiceInputPanel.tsx
│   ├── InstructionPanel.tsx
│   ├── ConversationPanel.tsx
│   ├── TaskProgress.tsx
│   ├── InteractionControls.tsx
│   └── StatusIndicator.tsx
└── hooks/
```

```
voice_input/
├── index.ts
├── application/
│   └── voiceInputService.ts
├── contracts/
│   └── voiceInput.types.ts
└── hooks/
    └── useVoiceInput.ts
```

```
speech_synthesis/
├── index.ts
├── application/
│   └── speechService.ts
├── contracts/
│   ├── speechProvider.ts
│   └── speech.types.ts
└── infrastructure/
    └── browserSpeechProvider.ts
```

```
user_preferences/
├── index.ts
├── application/preferenceService.ts
├── contracts/preferences.types.ts
└── hooks/usePreferences.ts
```

The conditional browser recognition adapter belongs at `voice_input/infrastructure/browserSpeechRecognition.ts`. The current `presentation/pages/FoundationPage.tsx` is the Iteration 0 screen. Browser-independent provider contracts and localized resources enter the physical tree when consumed.

## Foundation-specific choices

- Keep FastAPI creation and lifespan in `bootstrap/application.py`. The one technical router has no separate dependency or error handler module. Namespace subpackages can acquire `__init__.py` if later needed.
- Use `app/providers.ts` for the QueryClient singleton and compose providers in `App.tsx`. Keep probe-specific Fetch code in `infrastructure/api/health.ts`. Common HTTP helpers require another actual use.
- The system smoke suite has its own npm manifest and lockfile under `tests/e2e/`. Repository-level Git line endings make the Windows and Linux checks consistent.
- Deferred module files, business tests and the pending license stay out of the physical scaffold until needed or approved.

See [coding conventions](coding-conventions.md), [shared contracts](shared-contracts.md) and [module catalogue](../architecture/module-catalogue.md).

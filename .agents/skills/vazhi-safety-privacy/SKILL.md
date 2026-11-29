---
name: vazhi-safety-privacy
description: >-
  Enforces Vazhi's guide-only safety, privacy, and security boundaries: users
  perform all consequential actions in real Gmail/Maps, no simulated external
  UIs, no passwords/OTPs/raw audio persistence, strict distinction between
  user-reported and observed evidence, key-free startup, and private backend
  networking. Use when implementing or reviewing workflows, logging, APIs,
  session storage, containers, or privacy/security controls.
---

# Vazhi Safety & Privacy

## Purpose

Protect older-adult users from unsafe autonomous actions and protect private credentials, emails, OTPs, voice data, and screen information across code, logs, fixtures, and containers.

## When to Use

- Designing or implementing workflows (M06), verification (M09), dictation assistance (M11), session storage, logging, or API endpoints.
- Reviewing Docker Compose, Nginx, environment configuration, or CI/dependency security.
- Checking test fixtures, error messages, and operational logs for sensitive data leakage.

## Required Project References

- [System constraints SC-02, SC-03, SC-05, SC-08, SC-11, SC-12](../../../docs/requirements/system-constraints.md)
- [Non-functional requirements NFR-05 & NFR-06](../../../docs/requirements/non-functional-requirements.md)
- [Cross-cutting concerns CC01 & CC02](../../../docs/architecture/cross-cutting-concerns.md)
- [MVP scope](../../../docs/product/mvp-scope.md) and [System data flow DF-05, DF-06, DF-08, DF-11](../../../docs/architecture/system-data-flow.md)
- [Environment configuration](../../../docs/deployment/environment-configuration.md) and [Docker architecture](../../../docs/deployment/docker-architecture.md)

## Mandatory Constraints

1. **Guide-only boundary (SC-03, NFR-06.08):** Vazhi guides the user; the user performs every click, navigation, form entry, email send, payment, or submission in real external applications. Never automate external browser/OS actions or bypass user confirmation.
2. **Real external apps only (SC-02):** Never build simulated Gmail or Google Maps interfaces presented as the real product.
3. **No sensitive data collection or retention (NFR-06.01–06.05):**
   - Never collect, request, or store passwords, OTPs, payment details, or private email contents.
   - Do not persist raw audio recordings by default.
   - Exclude user input, private transcripts, email bodies, and credentials from operational logs (keep Uvicorn/Nginx access logs off by default where URLs/queries could leak context), test fixtures, and Git.
4. **Evidence provenance honesty (FR-09.04, NFR-06.11, SC-05, SC-12):** Strictly distinguish `user_reported` confirmation from `system_observed` evidence. In the deterministic MVP (before M12/M13 are approved), never claim or imply that Vazhi verified Gmail or Google Maps on screen.
5. **Minimal retention & user stop (NFR-06.07, NFR-06.10):** Keep MVP state temporary in-memory with explicit session expiry; let the user pause or cancel assistance at any time. Future screen observation (M12/M13) requires explicit opt-in consent and immediate revocation.
6. **Key-free startup & container hardening (SC-11, NFR-05.04–05.10, NFR-13.04–13.05):**
   - Core startup and MVP functionality must work with zero `.env` file and zero external API keys.
   - Never expose secrets in frontend builds, client env vars, URLs, or Git.
   - Keep backend on an internal Docker network with no published host port; publish only loopback `127.0.0.1` ingress via Nginx; run containers as non-root users.

## Recommended Practices

- Validate all incoming backend payloads with strict Pydantic v2 schemas (`extra="forbid"` where appropriate) and size bounds before processing.
- Use opaque, unpredictable session identifiers (`secrets.token_urlsafe`) and isolate session lookups so one session cannot access another (NFR-05.02–05.03).
- When errors occur, return safe, actionable domain/transport error messages without stack traces, SQL errors, or internal paths.

## Execution Procedure

1. Audit every new input, state field, log event, and fixture against NFR-06 (minimization, no passwords/OTPs/email bodies/audio).
2. Verify task completion and step verification (M09) label evidence explicitly as user-reported and require explicit user review before consequential external steps (e.g., sending email).
3. Inspect Dockerfiles, `docker-compose.yml`, `nginx.conf`, and `frontend/` build outputs for non-root execution, internal networking, security headers, and absence of secrets/skills bloat.
4. Confirm startup succeeds with no `.env` file and no external API keys.

## Validation Checklist

- [ ] No autonomous external clicking, typing, sending, or OS automation.
- [ ] No simulated Gmail/Maps UIs; guidance directs users in real external apps.
- [ ] No passwords, OTPs, private email content, raw audio, or unnecessary transcripts stored or logged.
- [ ] Verification results clearly mark user-reported provenance; no premature screen-verification claims.
- [ ] Startup works with no `.env` and no API keys; zero secrets in frontend code, fixtures, or Git.
- [ ] Backend container remains private (`internal: true`), non-root, and fronted only via loopback Nginx ingress.

## Completion Criteria

- Security and privacy review passes with zero Critical/High findings, key-free startup verified, and all privacy/provenance boundaries preserved.

## Prohibited Changes

- Introducing autonomous browser automation (e.g., Playwright/Puppeteer acting as a product agent in user Gmail/Maps).
- Logging raw user utterances, email content, OTPs, or secrets.
- Adding mandatory API keys, `.env` requirements, or public backend port bindings.
- Claiming automatic screen verification before M12/M13 are explicitly authorized and implemented.

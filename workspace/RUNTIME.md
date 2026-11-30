# Runtime capability record

Status: partially observed; security controls unverified.

- Host: Codex desktop; host version not verified.
- Permission mode: host reports unrestricted filesystem and network; approval policy never. This is not isolation.
- Native agents: two read-only-scoped assignments dispatched, /root/market and /root/product; restrictions are instructions, not verified enforcement.
- Network and connectors: available capabilities and credential scope not comprehensively verified. No credentials requested or used.
- Reviewer tool restrictions and independent-review capability: unverified.
- Test date: 2026-11-30. No adversarial runtime security tests performed.
- Limitations: no production access or sensitive work delegated; verify controls before relying on them.

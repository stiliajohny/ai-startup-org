# Track-day deep dive — 30 November 2026

Research actors /root/market, /root/apps_research, /root/telemetry; source-backed landscape in docs/research/track-day-landscape.md. /root/frontend added Qstarz LT-9000S and BL-818GT, Dual XGPS160, VRacer, Track Attack!, 130R, Lapster and LapTracker with sourced images. AiM Solo products were not added because exact product photos could not be reliably retrieved.

Frontend reports final `bun run typecheck` and `bun run build` passed. /root observed 24 listings and verified Qstarz search and detail in browser. /root/qa checked selected vendor claims and visually inspected the eight new images, found no actionable errors in the sample, and checked all 24 IDs have PNGs and manifest entries. QA did not exhaustively check all claims or licensing. Image rights, exact remote-byte provenance, prices and availability remain unverified; no lifecycle or release gate passed.

Final hashes (uncommitted):
- docs/research/track-day-landscape.md: 61d0b655555863b6138db4d3488559f10dae37c57af5bb9800f9400b1b38e506
- apps/web/lib/catalogue.ts: 9fb5f0a59d352bfa50f6bffa37648e07aa74ecd01ed70397ca46580941520710
- apps/web/IMAGE_SOURCES.md: a819bb86193b9d6f0eaa695db77e5cd3d9294a21be4e90c53803f8b30feba09a

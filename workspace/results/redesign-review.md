# ApexGPS redesign review — 30 November 2026

Founder corrected product scope to motorsport GPS performance devices and apps. Reference mcpservers.org inspected: search-first directory, categories and cards. /root/frontend implemented a distinct motorsport visual design and eight listings. /root/market provided source research in motorsport-research.md.

Verification: `bun run typecheck` and final `bun run build` passed. /root observed browser app filter, dragy Lap details including hardware requirement, and two-device comparison. Initial hot reload mixed old and new modules; full reload restored the current site. /root/qa independently reviewed source and selected product distinctions and found low contrast. Root adjusted muted text, rechecked by QA; QA found dark about-section label issue, which root then adjusted. That last change has not been independently reviewed. Full keyboard, responsive, theme, axe and Lighthouse reviews remain outstanding. No release or lifecycle gate passed.

Final SHA-256 (uncommitted):
- apps/web/app/page.tsx: 81c7fcb240fd6743d6285ef126f7412ba5a3cf2f13d935bcbe0270901b23e8f2
- apps/web/app/globals.css: 5558bd127290ccc52dd71ab1ed552785f2894f2e082640d94d33bf4ade725a5b
- apps/web/lib/catalogue.ts: eed5807846162e841381674a440b2378bb3912ba30459c7663a12bc12dab4c06

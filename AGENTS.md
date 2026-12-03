# AGENTS.md · Case Labs repository contract

## Mission
Build original, evidence-based, immersive business case lessons. Treat each case as a durable learning asset, not a summary article. Do not imply institutional endorsement.

## File architecture
- `cases/NNN-slug/case.json`: sole catalog source; permanent unique ID and slug; three-digit ID prefix.
- `cases/NNN-slug/index.html`: standalone responsive lesson, native SVG/HTML, keyboard-accessible decisions.
- `cases/NNN-slug/slides.pptx`: editable 16:9 presentation with teacher notes, decisions separated from reveals.
- Optional `assets/`: case-specific rights-cleared local assets; use relative paths; no secrets, PII, or third-party tracking.
- `site/index.html`: catalog shell. `scripts/build.py`: validates manifests and generates dist/index.html, catalog.json, case files.
- `dist/` is generated; never hand-edit or commit. Do not rename existing IDs or slugs.

## Pedagogical contract
Scenario → role card → cold call → decision → consequence/reveal → evidence exhibits → interactive simulator → role reversal → counterfactual → debrief → transfer → reflection. Require at least one consequential decision, explainable model, source list and applied reflection. Do not reveal the answer before a decision. Label invented dialogue and all simulated values, assumptions, units and limitations. Prefer original SVG/MathML to screenshots, responsive layout, legible contrast, visible focus, no horizontal scroll at 390px. Store notes locally with case-specific keys and provide reset/export where appropriate. Never send student notes to a server.

## Evidence and editorial
Use primary sources where possible; record source URLs, dates, and what they substantiate in each lesson. Separate verified history, disputed claims, interpretation and hypothetical data. Do not claim official Stanford/Harvard affiliation or reproduce protected cases. Do not assume a license for external media; avoid publishing material without permission.

## Publishing
1. Read existing manifests; allocate the next unused ID, copy template, create both artifacts.
2. Set status to preview only while an explicitly identified missing artifact is pending; do not represent a missing download as available. Set published only with valid HTML + PPTX; update version and SHA-256 when changing assets.
3. Run python scripts/build.py --check, then python scripts/build.py. Inspect dist/catalog.json and links. Open the case on desktop and mobile; test decisions, model boundaries, notes and export. Check presentation renders and PPTX integrity. Report what was and was not tested.
4. Prefer small PRs for subsequent cases; do not alter unrelated cases or bypass repository protections. After authorized merge, Pages workflow builds only public lesson assets. Verify deployment job and actual public URLs including PPTX download, then report commit, links and blockers. Never claim live without verification.

## Quality gates
Unique IDs/slugs; required metadata and valid hashes; published artifacts must exist, PPTX must be a valid OOXML archive; relative URLs compatible with /case-labs/ base; build reproducibility; no dead download links. Do not change historical artifacts merely to hide a publication blocker.

## Reusable authoring skill
For new or revised immersive lessons, load [business-case-lab](.pi/skills/business-case-lab/SKILL.md). Use its shared blueprint, dual-artifact production and validation workflow; this repository contract governs paths and publication.

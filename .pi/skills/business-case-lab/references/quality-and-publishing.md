# Quality gate and release

## Gates (record evidence, not merely checkmarks)
| Gate | Required evidence |
| --- | --- |
| Facts | Ledger maps every consequential claim to dated sources; contested claims marked; simulated values labeled |
| Pedagogy | Central decision, plausible alternatives, decision before reveal, role reversal, counterfactual and transfer; timings sum |
| Consistency | Act/decision/exhibit crosswalk; same default inputs, units and factual numbers; deck includes teacher notes |
| HTML | Desktop and mobile screenshots; entire flow, keyboard, model boundaries/reset, reload, notes/export; console/link inspection |
| PPTX | Valid ZIP/OOXML, count and notes, native editable content, every slide rendered and inspected |
| Catalog | finalize.py --check; build.py --check and normal build; manifest counts/hashes; relative links |
| Publication | Exact commit; deployment job success; actual public HTML and PPTX bytes/hash verified |

If a gate cannot run, log NOT RUN with reason and the risk. If a gate fails, fix and repeat; never claim full completion from structural checks alone. For full publication, follow repository AGENTS.md and only publish both artifacts. A preview state is an explicit incomplete exception.

## Release sequence
1. Inspect git status, current branch and manifests. Preserve unrelated changes. Copy repository templates/case.json; fill actual title, tags, acts, duration, language, date, HTTPS sources, disclaimer, version and status. Use paths index.html/slides.pptx.
2. Run the skill finalizer, verify both hashes and actual slide count; set published only when appropriate. Never generate a pretend hash for an absent PPTX.
3. Run repository build and examine dist/index.html and catalog.json. Make sure both files are copied and the download link is real. Do not commit dist or private notes.
4. Prefer focused PRs; only merge/push/publish as authorized. After deployment, fetch the actual Pages URLs, confirm a successful response, inspect HTML and compare downloaded PPTX SHA-256 against manifest; verify not an HTML error page. If checks are pending, report pending.
5. Binary limitations: use actual Git/GitHub binary-capable tooling if available (base64 Git blob API only with actual bytes). If unavailable, keep the original file, provide an upload package and leave preview status; no fake link or claim.

## Skill-creator evaluation protocol
Use evals/evals.json with 3 realistic prompts: existing historical case, new corporate case, and a bounded-time transfer scenario. Run with-skill and without-skill in isolated workspaces under identical model/tool/time conditions; save actual HTML/PPTX/manifest, grading.json, timing and tokens if available. Use deterministic file tests and human review for pedagogy/visual quality. Grade each assertion with text/passed/evidence; record NOT RUN separately. Compare pass rates and failures, revise generalized instructions, rerun against held-out topics. Do not conflate structural unit tests with agent benchmark results. If isolated agents are unavailable, state benchmark not run.

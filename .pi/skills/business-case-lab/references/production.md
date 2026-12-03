# Dual-format production

## Shared source of truth
Use one filled case plan and one evidence ledger; never independently improvise the second artifact. The lesson and deck must agree on decision date, role, options, act order/timing, exhibit labels, facts, units, defaults and interpretation. Add a crosswalk from act IDs to slide numbers and HTML section IDs.

## HTML
- Single UTF-8 document; embed CSS and JavaScript where practical. Use semantic main/nav/section headings, labels, visible keyboard focus, readable contrast and reduced motion. If assets are needed, bundle under assets/ and use relative URLs.
- Default visual language: warm paper, ink, muted burgundy accent, navy/teal for competing concepts, spacious cards and editorial typography. Adapt the aesthetic to the subject; do not use school logos or mimic institutional endorsement.
- Role cards, timeline, evidence tables, causal diagrams, payoff matrices and charts should teach a concept. Prefer native SVG with viewBox and accessible title/description, MathML or readable formulas, and explicit units/legends. Avoid ungrounded imagery.
- Reveal the outcome only after a decision, but let the student revisit/reset decisions. Explain consequences for each option. Simulators must recompute all dependent values on input, handle ties/bounds and include initial/reset states. Show assumptions beside inputs.
- Store notes/progress with a versioned case-specific localStorage key; handle storage denial and corrupt data gracefully; export locally via Blob/download with a meaningful filename. No student data network calls. Escape any user-controlled content before DOM insertion.
- No mandatory CDN or absolute project-root paths. Test with HTTP serving from /case-labs/ equivalent and offline where feasible. Desktop and 390px mobile, keyboard, decision navigation, reset, reload and export; inspect console and broken resources.

## PPTX
- 16:9; use editable native text, tables, shapes and charts, not slide-sized raster images. Use rights-cleared imagery sparingly. Aim for one concept per slide, consistent margins, substantial font sizes (typically 28–36pt headings, 18–24pt body), adequate contrast and readable legends. Avoid dense screenshot replicas.
- Opening: title + central question + role briefing. For each act, use decision/cold call, pause, evidence reveal, discussion/debrief. Keep historical answers off decision slides and presenter notes only where appropriate.
- Include editable model snapshot and worked example matching HTML defaults, counterfactuals, transfer task, reflection and source page(s). For models that cannot be live, use static example states and direct students to HTML. Do not imply PPTX sliders are live.
- Instructor notes on every slide: purpose, timing or pacing, question, facilitation guidance, evidence/assumption reference when needed. Total timing matches course duration; no unintended reveal on a student-facing decision slide.
- Use actual presentation tooling; reopen OOXML, verify slides and notes, render every slide to PDF/PNG if tooling allows, inspect text overflow, overlap, clipping, missing fonts, colors and chart labels; correct and rerender. Test that substantive elements remain editable. If visual inspection is unavailable, report that gate as NOT RUN, not PASS.

# Additional design sources — load only for the task

These modules extend the existing toolkit; they are not five new mandatory dependencies. The brief, product facts, brand, stack, accessibility and measured evidence remain authoritative. Use `references/maintenance.md` to inspect the active manifest, then open its exact `snapshots/<active>/<source-file.local>` paths. A repo slug or a successful update check alone is not source-content verification.

## Motion craft: LottieFiles/motion-design-skill
**Load when:** designing a motion identity, coordinated entrance, state transition or narrative focal moment. Stay with CSS/GSAP/the project's current engine unless an actual requirement justifies another runtime.

Start with `skills/motion-design/director/motion-personality.md` and `director/choreography.md`; use `reference/timing-easing-tables.md`, `reference/property-selection.md` and `reference/quality-checklist.md` for implementation/review. All paths in this paragraph are below `skills/motion-design/`, except the fully qualified first path. The snapshot retains the complete upstream Markdown reference subtree and its MIT licence.

Produce a compact motion spec: visitor task, focal element, continuity, easing/duration rationale, interruptibility, lifecycle cleanup, reduced-motion/static state and performance budget. Upstream timing ranges and cinematic/ambient suggestions are heuristics, not requirements to animate everything. Lottie runtime and Creator MCP are not prerequisites for website animation. Use the existing asset workflow for actual rendered video; do not install a second renderer or call a paid service merely because an upstream export section suggests it.

## Imagery, brand assets and type: leonxlnx/taste-skill
**Load when:** selecting photos/crops, directing editorial imagery, making a small logo/wordmark/SVG asset, or refining a type system.

Use the selected source files directly:
- `skills/taste-skill/subskills/image-direction/SKILL.md`
- `skills/taste-skill/subskills/brand-mark/SKILL.md`
- `skills/taste-skill/subskills/type/SKILL.md`
- `skills/taste-skill/references/type-elements.md`

This is a curated MIT-licensed subset, not a complete Taste installation. The umbrella SKILL.md remains retained for provenance but references other subskills/assets not bundled here; do not assume those capabilities or run its installer/hooks. Load only the selected document needed. Existing native Taste/Impeccable guidance stays in place. Preserve supplied brand marks, image rights, factual authenticity, font licences, responsive crops, image dimensions and alt-text intent. Upstream aesthetic bans and framework preferences do not override an established brand or non-React implementation. Verify contrast, real content wrapping, layout shift and mobile crop/focal point in the actual page.

## Source-review checklist: vercel-labs/web-interface-guidelines
**Load when:** analysing or refining interface code, or reviewing a candidate before browser QA. Open pinned `command.md`, not a catalogue's abbreviated wrapper or an unpinned remote refresh command.

Use it to inspect semantic controls, accessible labels/names, keyboard/focus, forms/errors, navigation/state, responsive layout, image sizing, animation preferences and loading/empty states. Record file/line evidence where source is available. Cross-check findings in the browser and with the target's existing tests; the checklist does not prove WCAG conformance or a numerical performance score. Opinionated defaults are review prompts, not automatic reasons to rewrite working native behaviour. MIT licence retained; no Vercel hosting account or package is required.

## Optional Motion / official AI-kit route — opt-in
**Load when:** the project already uses Motion or the owner specifically chooses it. `motiondivision/motion` provides pinned README and MIT licence; match implementation APIs to the target lockfile, not this documentation revision. Do not add Motion alongside GSAP for the same element/lifecycle without an explicit technical reason.

The official AI kit is at `https://github.com/motiondivision/ai-kit`; the inspected entry-point revision is `293de53a125d2f1626a5a315fe33d99b0b5349a6`. Its skills are served by Motion MCP. **Service status: not connected or smoke-tested by this integration.** This module makes the route discoverable; it does not claim a working remote capability. No explicit redistribution licence was found in the inspected AI-kit tree, so its installer/skill code is not vendored. The permissively licensed Motion runtime reference and this original adapter are separate from that service.

If Motion tools are already exposed in the current session, inspect their schemas and use the documented docs/spring capability for the scoped task. If absent, use the host's normal connector/MCP discovery and approval flow to connect the official service when that task actually needs it; do not run the upstream multi-agent installer or hand-edit global configs. Do not infer paid Motion+ access. Source-search/audit features, authentication, service terms and potential code transmission require the target's normal authorisation. Without the service, use pinned context and project-local APIs/tests and state the capability gap; do not fabricate MotionScore results or treat failure to connect as permission to install a different engine.

## Optional interactive 3D: CloudAI-X/threejs-skills — opt-in
**Load when:** the approved brief calls for real interactive 3D and its value outweighs mobile/GPU/download costs. A request for a polished ordinary website is not that condition.

The MIT-licensed reference pack retains all 13 topic skills, not runtime libraries or downloaded models. Start with `skills/threejs-fundamentals/SKILL.md` and `skills/threejs-performance/SKILL.md`. Then load only the relevant topic: `threejs-loaders`, `threejs-asset-pipeline`, `threejs-interaction`, `threejs-animation`, `threejs-geometry`, `threejs-materials`, `threejs-textures`, `threejs-lighting`, `threejs-shaders` or `threejs-postprocessing`; each path is `skills/<topic>/SKILL.md`. Use `threejs-react-three-fiber` only for an existing/approved compatible React stack. Do not migrate non-React sites to React for 3D.

Before installation inspect existing project packages and versions. Implement with the smallest suitable existing stack; dependencies/models require the actual project scope and asset rights. Retain a meaningful semantic DOM/static fallback, loading/error behaviour and reduced-motion path. Bound pixel ratio, texture/model size and frame work; pause when hidden/offscreen where appropriate. Test keyboard/touch and real narrow/mobile rendering. Dispose geometries, materials, textures/render targets, renderer instances, observers and listeners on teardown. A copied example or passing Python reference test is not proof of WebGL compatibility, framerate, asset licence or a rendered website.

## Completion claims
Distinguish **source available**, **service connected**, **dependency installed**, **implemented**, **browser-verified** and **deployed**. Read-only audits and reviewer roles stay read-only. This integration introduces no automatic connection, paid action, per-profile job, deployment or website package upgrade.

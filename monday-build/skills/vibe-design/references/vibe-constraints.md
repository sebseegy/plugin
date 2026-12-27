# Vibe constraints every design skill obeys

Checked 2026-12-27 against the monday-build skills. Viewer access, credits, board limits,
background work and code access live in `../../monday-vibe/references/vibe-facts.md`, which wins
over this file. Re-verify anything client-facing that is more than 3 weeks old.

| # | Constraint | What it means for design work | Source |
|---|---|---|---|
| C1 | Code can be read (`vibe_get`) and saved (`vibe_edit_code`) only where the monday MCP is connected to the app's account and the user is an owner or editor. Elsewhere it's prompts only. Editing isn't tested on a real client app yet. | Prompts stay the default output. With access, read the source to find the cause and cite files. Exact small values (colour, size, duration, easing) may go in as a code edit through `monday-vibe-builder`, after Basti's OK. Never reach into a client account for this. | vibe-facts.md; monday-vibe-builder/SKILL.md |
| C1b | A source export from Basti is evidence too. | Check it isn't older than the last prompt before relying on it. | vibe-prompt-injection, App card |
| C2 | React web app (TanStack + server functions). | Web rules apply. React Native, Swift and native APIs do not. | platform-facts.md |
| C3 | The builder picks libraries; you can't install. Whether npm libs load is an open question. | Never prescribe a library (Motion, Sonner, Base UI). Describe the behaviour. | platform-facts.md; vibe-board-builder/references/platform-facts.md |
| C4 | Toolkit guidance: keep UI simple, no heavy animations. Official docs list "Create hover effects", "Make it responsive", "Switch to dark mode" as normal refinements. | Feedback motion is fine; decorative and scroll-driven motion is not. | monday-vibe/SKILL.md; prompt-playbook.md; support article 34101891654034 |
| C5 | Describe behaviour and data, not code. One change per prompt, under ~350 words. | Every output prompt follows `prompt-format.md`. | prompt-playbook.md |
| C6 | You can't see the rendered app, even with code access. No pixel promises without a human visual check. | Ask for screenshots; mark anything judged without one as unverified. | prompt-playbook.md |
| C7 | Semantic theme tokens (bg/fg/border); design direction block in prompt 0; brand in account Memory. Theme-from-URL and design gallery are UI-only. | Direction output = design block + Memory entry. | monday-vibe/SKILL.md; prompt-playbook.md |
| C8 | Runs in the monday mobile app; no offline; no building on the desktop app; guests can't use mobile. | Mobile checks happen on a real phone inside the monday app. | platform-facts.md |
| C9 | Mock boards then swap to live (Boards header, UI). Vibe DB draft and live may share one DB. Initial load stops ~500 items unless paginated. | Stress tests use a mock board, never live data or Vibe DB. | data-layer.md |
| C10 | Screenshots, sketches and Figma exports work as prompt context (not embedded). Element selection tool references an element. | Hand Vibe pictures, not descriptions of pictures. | support article 34101891654034; monday-vibe/SKILL.md |
| C11 | Credits: ~35-454 per build prompt; budget failed prompts as charged. | Batch findings into few, high-value prompts; never iterate on cosmetics while correctness is open. | platform-facts.md §4 |

Unverified (don't promise): whether Vibe-generated code uses a specific component library;
whether page-level meta tags (viewport, theme-color) are controllable from an app; how `dvh`
and `@starting-style` behave in the monday mobile app; whether reduced-motion is honoured by default.

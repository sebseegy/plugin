# Start here (Grok and other tools)

Claude loads `CLAUDE.md` on its own; other tools start here. This file holds no client facts and is the same in every client folder.

1. Read in this order:
   - `~/CLAUDE.md`: Basti's rules for every tool
   - `~/AI/HANDOFF.md`: who is working on what
   - `../CLAUDE.md`: shared client rules
   - `CLAUDE.md`: this client
   - `Client Context/project-state.md`, if it exists: where work stopped
2. In a `CLAUDE.md`, a line starting with `@` names a file to open and read. `\ ` in it is a space.
3. Always:
   - Never send or finalize anything to the client. Drafts only; Basti sends.
   - The client's account is read-only unless Basti approves the change. Stricter rules in `CLAUDE.md` win.
   - Never open or print keys (`.env`, `mcp.json`).
4. Before you stop, do the handoff described in `~/CLAUDE.md`.

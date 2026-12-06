# BriefReady — collaboration starter (not a working product)

This is AI-assisted boilerplate and a proposed contract/test fixture, not implementation of any of the four modules. Review hackathon build-window and disclosure requirements before using it; if not permitted, use it as a planning reference only.

## Windows PowerShell (from this folder)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

Visit http://127.0.0.1:8000/docs and try GET /health. Stop server with Ctrl+C. The test suite verifies only starter contracts and the health endpoint; no AI or integration tests pass yet because no modules are implemented.

## Contracts and ownership

- Part 1: backend/requirement_engine/engine.py — raw prompt to validated requirements.
- Part 2: backend/clarification_engine/engine.py — state to dependencies and ranked questions; preserve existing answers and IDs.
- Part 3: backend/decision_engine/engine.py — state to interpretation/scenario questions; apply an explicit decision and produce semantic lock.
- Part 4: backend/orchestration/engine.py and backend/main.py — call the other modules, save state, expose API, generate final brief. Add storage and tests during implementation.

Everyone reads backend/shared/schemas.py and the JSON fixtures in tests/mock_data. These are proposed contracts, not final. All interpretation and scenario cards are Question records with different kinds. Choice answers use option IDs; defer never resolves a requirement. For non-choice answers the API must offer a separate defer action. Evidence must be a verbatim client quote or linked approved decision, not just any text from the prompt. A quote match alone does not establish semantic support. Store exclusion separately from status. Keep proposed AI implications unconfirmed. Any changes to shared models must be agreed by all four members. No Blast Radius or full graph.

## Integration target (not implemented)

POST /api/projects/analyze -> ProjectState; GET /api/projects/{id} -> ProjectState; GET /api/projects/{id}/questions -> list[Question]; POST /api/projects/{id}/answer -> updated ProjectState; GET /api/projects/{id}/brief -> ProjectBrief.

Part 4 can stub the others with fixture data for integration during development. Merge all questions, map dependencies, rank applicable questions; after each answer validate, save and regenerate only as needed, preserving answered/deferred records. No actual provider selected yet. Use one shared LLM client when provider is agreed.

During Live Share, host opens the repo; guests edit their assigned directories, host runs tests and Git commands. Do not switch branches in a shared worktree. Keep API keys outside the shared workspace where feasible; never share a terminal that displays secrets. Commit and disclose starter boilerplate separately if allowed.

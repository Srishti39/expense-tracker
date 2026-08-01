# AI Usage Notes

## 1. Which parts were AI-generated vs. written by me

- **AI-generated (Claude):** 
The initial code for `src/main.py` (API routes), `src/models.py` (Pydantic data models), `src/storage.py` (in-memory + JSON persistence logic), and `tests/test_api.py`, based on my requirements: add/view/filter/total/delete expenses using FastAPI.

- **Done by me:** 
I set up the entire project myself end-to-end — creating the folder structure, virtual environment, installing dependencies, running and debugging the server, and testing every single endpoint manually before considering it done. This was also my first time using FastAPI and Pydantic; I used the AI-generated code as a way to learn the framework's structure (routing decorators, request/response models, dependency-free in-memory storage) rather than just pasting it in blindly.

## 2. What I validated, tested, or changed, and why

- **I ran into and fixed a real bug myself:** while starting the server, I got a `pydantic.errors.PydanticUserError` because the `date` field name in `models.py` clashed with the `date` type imported from Python's `datetime` module. I understood the root cause (a naming collision) and fixed it by renaming the import (`from datetime import date as date_type`), then confirmed the server started cleanly afterward.

- **I manually tested all 4 endpoints via Swagger UI (`/docs`)** before trusting the code:
  - Added three expenses via `POST /expenses` and confirmed each got a correct, unique auto-incrementing `id`.
  - Confirmed `GET /expenses` returned all three expenses accurately.
  - Confirmed `GET /expenses/total` returned the correct calculated total (136.5 for 3 × 45.5) and correct category breakdown — I checked this math myself against what I'd entered.
  - Deleted an expense via `DELETE /expenses/{id}` and confirmed a 204 response with an empty body, then re-checked `GET /expenses` to confirm it was actually removed.
- **I ran the full automated test suite** (`pytest tests/ -v`) on a clean run and confirmed all 9 tests passed before treating the project as complete.
- I also worked through several environment issues on my own (PowerShell execution policy blocking `venv` activation, `pip.exe` being blocked by an Application Control policy, needing `python -m pip` instead) — these weren't code bugs, but troubleshooting them was necessary to get the project actually running on my machine.

## 3. AI suggestions I decided not to use, and why

- I chose not to implement any of the optional bonus features (search, monthly summary endpoint, Swagger docs beyond the default, Docker support) — Swagger docs came for free with FastAPI, but I intentionally skipped the others to focus my time on making sure the 5 core required features were fully correct and tested, rather than spreading effort across extra features I hadn't verified as thoroughly.
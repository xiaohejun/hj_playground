# Repository Guidelines

## Project Structure & Module Organization
- `sim_app/`: library code.
  - `sim_engine/exe_sim_engine/`: execution engine scaffolding (`settings.py`, `typing.py`, `engine.py`, `runner.py`).
  - `infrastructure/docker_container_pool.py`: Docker container pooling utilities.
  - `common/thread_safe/`: concurrency helpers (`dict.py`).
- Entry points and scripts: `main.py`, `command.py`, `dc.py`, `state.py`.
- Assets: none tracked. Add new modules under `sim_app/<domain>/...`.

## Build, Test, and Development Commands
- Create venv: `python3 -m venv .venv && source .venv/bin/activate`.
- Install deps: `pip install docker pydantic pytest`.
- Run examples:
  - `python3 dc.py` — demo container pool with Alpine/Nginx.
  - `python3 main.py` — repository entry (if used).
- Lint/format (optional): `pip install black ruff && black . && ruff check .`.

## Coding Style & Naming Conventions
- Indentation: 4 spaces; follow PEP 8 with type hints.
- Naming: `snake_case` for files, modules, and functions; `CapWords` for classes. Prefer `sim_app/infrastructure/docker_container_pool.py` over `DockerContainerPool.py`.
- Imports: module paths rooted at `sim_app` (e.g., `from sim_app.thread_safe.dict import ThreadSafeDict`).
- Docstrings: concise module/class/method docstrings; include short examples where helpful.

## Testing Guidelines
- Framework: `pytest`. Place tests under `tests/` mirroring `sim_app/` (e.g., `tests/common/thread_safe/test_dict.py`).
- Naming: files `test_*.py`, tests `test_*`.
- Run: `pytest -q`. Aim for meaningful coverage of threading utilities and Docker boundaries; mock Docker for unit tests.

## Commit & Pull Request Guidelines
- Commits: follow Conventional Commits (`feat:`, `fix:`, `refactor:`, `docs:`). Keep messages imperative and scoped.
- PRs: include summary, rationale, run instructions, and risk notes. Link issues; attach logs or screenshots for behavior changes, especially around Docker runtime.

## Security & Configuration Tips
- Docker: requires a local Docker daemon. Avoid privileged containers; parameterize image, resource limits, and user via `ImageSpec`.
- Settings: `ExeSimEngineSettings` reads from environment; override `name`, `version`, `image` via env vars (e.g., `IMAGE=python:3.13-slim`).

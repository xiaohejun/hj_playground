from __future__ import annotations

from typing import TypeVar

from pydantic import BaseModel

# from .engine import ExecSimEngine
# from .runner import SimTaskRunner
# from .settings import ExeSimEngineSettings
# from .state import SimTaskRunnerState

# TExeSimEngineSettings = TypeVar("TExeSimEngineSettings", bound=ExeSimEngineSettings)
# TExeSimEngine = TypeVar("TExeSimEngine", bound=ExecSimEngine)
# TSimTaskRunner = TypeVar("TSimTaskRunner", bound=SimTaskRunner)
# TSimTaskRunnerState = TypeVar("TSimTaskRunnerState", bound=SimTaskRunnerState)
TSimTask = TypeVar("TSimTask", bound=BaseModel)
# TSimResult = TypeVar("TSimResult", bound=BaseModel)

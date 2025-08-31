"""
包的类型模块
"""

from __future__ import annotations

from typing import TypeVar, TYPE_CHECKING

if TYPE_CHECKING:
    from pydantic import BaseModel
    from .engine import ExeSimEngine
    from .settings import ExeSimEngineSettings
    from .runner import SimTaskRunner
    from .state import (
        SimTaskRunnerState,
        SimTaskPreparingRunState,
        SimTaskRunningState,
        SimTaskProcessingResultState,
        SimTaskFinishedState,
    )

SimTaskT = TypeVar("SimTaskT", bound="BaseModel")
ExeSimEngineSettingsT = TypeVar("ExeSimEngineSettingsT", bound="ExeSimEngineSettings")
ExeSimEngineT = TypeVar("ExeSimEngineT", bound="ExeSimEngine")
SimTaskRunnerT = TypeVar("SimTaskRunnerT", bound="SimTaskRunner")
SimTaskRunnerStateT = TypeVar("SimTaskRunnerStateT", bound="SimTaskRunnerState")
SimTaskPreparingRunStateT = TypeVar("SimTaskPreparingRunStateT", bound="SimTaskPreparingRunState")
SimTaskRunningStateT = TypeVar("SimTaskRunningStateT", bound="SimTaskRunningState")
SimTaskProcessingResultStateT = TypeVar(
    "SimTaskProcessingResultStateT", bound="SimTaskProcessingResultState"
)
SimTaskFinishedStateT = TypeVar("SimTaskFinishedStateT", bound="SimTaskFinishedState")

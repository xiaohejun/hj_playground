from __future__ import annotations

from abc import ABC, abstractmethod
from enum import Enum
from typing import TYPE_CHECKING, ClassVar, Generic, TypeVar

from sim_app.sim_engine.exe_sim_engine import TSimTask

if TYPE_CHECKING:
    from .runner import TSimTaskRunner

TSimTaskRunnerState = TypeVar("TSimTaskRunnerState", bound="SimTaskRunnerState")


class SimTaskRunnerState(ABC, Generic[TSimTaskRunner, TSimTaskRunnerState]):
    """
    The base State class declares methods that all Concrete State should
    implement and also provides a backreference to the SimTaskRunner object,
    associated with the State. This backreference can be used by States to
    transition the SimTaskRunner to another State.
    """

    _name: ClassVar[str]
    _next_state_cls: ClassVar[type[TSimTaskRunnerState]] | None = None

    @property
    def context(self) -> TSimTaskRunner:
        return self._context

    @context.setter
    def context(self, context: TSimTaskRunner) -> None:
        self._context = context

    @abstractmethod
    def _handle(self) -> None:
        """
        处理当前状态
        """
        ...

    @abstractmethod
    def handle(self) -> None:
        """
        当前状态下需要执行的操作
        """
        self._handle()
        if self._next_state_cls is not None:
            self.context.transition_to(self._next_state_cls())


class SimTaskRunnerStateName(str, Enum):
    """
    仿真任务运行状态名称
    """

    PREPARING_RUN = "preparing_run"
    RUNNING = "running"
    PROCESSING_RESULT = "processing_result"
    FINISHED = "finished"


TSimTaskPreparingRunState = TypeVar("TSimTaskPreparingRunState", bound="SimTaskPreparingRunState")
TSimTaskRunningState = TypeVar("TSimTaskRunningState", bound="SimTaskRunningState")
TSimTaskProcessingResultState = TypeVar(
    "TSimTaskProcessingResultState", bound="SimTaskProcessingResultState"
)
TSimTaskFinishedState = TypeVar("TSimTaskFinishedState", bound="SimTaskFinishedState")


class SimTaskPreparingRunState(SimTaskRunnerState):
    _name = SimTaskRunnerStateName.PREPARING_RUN
    _next_state_cls: ClassVar[type[TSimTaskRunningState]]


class SimTaskRunningState(SimTaskRunnerState):
    _name = SimTaskRunnerStateName.RUNNING
    _next_state_cls: ClassVar[type[TSimTaskProcessingResultState]]


class SimTaskProcessingResultState(SimTaskRunnerState):
    _name = SimTaskRunnerStateName.PROCESSING_RESULT
    _next_state_cls: ClassVar[type[TSimTaskFinishedState]]


class SimTaskFinishedState(SimTaskRunnerState):
    _name = SimTaskRunnerStateName.FINISHED

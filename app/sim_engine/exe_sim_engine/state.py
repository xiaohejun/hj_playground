"""
仿真任务运行状态模块
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from enum import Enum
from typing import ClassVar, final

from .typing import (
    SimTaskRunnerT,
    SimTaskPreparingRunStateT,
    SimTaskRunningStateT,
    SimTaskProcessingResultStateT,
    SimTaskFinishedStateT,
)


class SimTaskRunnerState[SimTaskRunnerT, SimTaskRunnerStateT](ABC):
    """
    The base State class declares methods that all Concrete State should
    implement and also provides a backreference to the SimTaskRunner object,
    associated with the State. This backreference can be used by States to
    transition the SimTaskRunner to another State.
    """

    _name: ClassVar[str]
    _next_state_cls: ClassVar[type[SimTaskRunnerStateT]] | None = None

    @property
    def name(self) -> str:
        """_summary_

        Returns:
            str: _description_
        """
        return self._name

    @property
    def context(self) -> SimTaskRunnerT:
        """_summary_

        Returns:
            SimTaskRunnerT: _description_
        """
        return self._context

    @context.setter
    def context(self, context: SimTaskRunnerT) -> None:
        """_summary_

        Args:
            context (SimTaskRunnerT): _description_
        """
        self._context = context

    @abstractmethod
    def _handle(self) -> None:
        """
        处理当前状态
        """

    @final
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

    INITIAL = "initial"
    PREPARING_RUN = "preparing_run"
    RUNNING = "running"
    PROCESSING_RESULT = "processing_result"
    FINISHED = "finished"


class SimTaskFinishedState(SimTaskRunnerState[SimTaskRunnerT, None]):
    """_summary_

    Args:
        SimTaskRunnerState (_type_): _description_
    """

    _name = SimTaskRunnerStateName.FINISHED


class SimTaskProcessingResultState(SimTaskRunnerState[SimTaskRunnerT, SimTaskFinishedStateT]):
    """_summary_

    Args:
        SimTaskRunnerState (_type_): _description_
    """

    _name = SimTaskRunnerStateName.PROCESSING_RESULT
    _next_state_cls: ClassVar[type[SimTaskFinishedStateT]]


class SimTaskRunningState(SimTaskRunnerState[SimTaskRunnerT, SimTaskProcessingResultStateT]):
    """_summary_

    Args:
        SimTaskRunnerState (_type_): _description_
    """

    _name = SimTaskRunnerStateName.RUNNING
    _next_state_cls: ClassVar[type[SimTaskProcessingResultStateT]]


class SimTaskPreparingRunState(SimTaskRunnerState[SimTaskRunnerT, SimTaskRunningStateT]):
    """_summary_

    Args:
        SimTaskRunnerState (_type_): _description_
    """

    _name = SimTaskRunnerStateName.PREPARING_RUN
    _next_state_cls: ClassVar[type[SimTaskRunningStateT]]


class SimTaskInitialState(SimTaskRunnerState[SimTaskRunnerT, SimTaskPreparingRunStateT]):
    """_summary_

    Args:
        SimTaskRunnerState (_type_): _description_
    """

    _name = SimTaskRunnerStateName.INITIAL
    _next_state_cls: ClassVar[type[SimTaskPreparingRunStateT]]

    @final
    def _handle(self) -> None:
        pass

"""
仿真任务运行模块
"""

from __future__ import annotations

import logging
from typing import final

from .state import SimTaskInitialState

logger = logging.getLogger(__name__)


class SimTaskRunner[ExeSimEngineT, SimTaskT, SimTaskRunnerStateT]:
    """
    仿真任务运行器
    """

    _first_state_cls: type[SimTaskRunnerStateT]

    def __init__(self, engine: ExeSimEngineT):
        self._engine: ExeSimEngineT = engine
        self._task: SimTaskT
        self._state = SimTaskInitialState()

    @final
    def run(self, task: SimTaskT):
        """
        运行仿真任务
        """
        self._task = task
        self.transition_to(self._first_state_cls())

    @property
    def engine(self) -> ExeSimEngineT:
        """
        获取仿真引擎

        Returns:
            ExeSimEngineT: 仿真引擎
        """
        return self._engine

    @property
    def task(self) -> SimTaskT:
        """
        获取仿真任务

        Returns:
            SimTaskT: 仿真任务
        """
        return self._task

    @property
    def state(self) -> SimTaskRunnerStateT:
        """_summary_

        Returns:
            SimTaskRunnerStateT: _description_
        """
        return self._state

    def transition_to(self, state: SimTaskRunnerStateT):
        """
        The Context allows changing the State object at runtime.
        """

        logger.info(
            "sim task state from %s transition to %s", self._state.name.value, state.name.value
        )
        self._state = state
        self._state.context = self
        self._state.handle()

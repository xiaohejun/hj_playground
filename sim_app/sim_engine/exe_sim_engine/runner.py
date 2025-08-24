from __future__ import annotations

from typing import TYPE_CHECKING, Generic, TypeVar

if TYPE_CHECKING:
    from . import TSimTask
    from .engine import TExeSimEngine
    from .state import TSimTaskRunnerState


class SimTaskRunner(Generic[TExeSimEngine, TSimTask, TSimTaskRunnerState]):
    """
    仿真任务运行器
    """

    ...

    def __init__(self, engine: TExeSimEngine, task: TSimTask):
        self._engine: TExeSimEngine = engine
        self._task: TSimTask = task
        self._state: TSimTaskRunnerState = first_state  # TODO: 自己创建

    @property
    def engine(self) -> TExeSimEngine:
        return self._engine

    @property
    def task(self) -> TSimTask:
        return self._task

    @property
    def state(self) -> TSimTaskRunnerState:
        return self._state

    def transition_to(self, state: TSimTaskRunnerState):
        """
        The Context allows changing the State object at runtime.
        """

        print(f"Context: Transition to {type(state).__name__}")
        self._state = state
        self._state.context = self
        self._state.handle()


TSimTaskRunner = TypeVar("TSimTaskRunner", bound="SimTaskRunner")

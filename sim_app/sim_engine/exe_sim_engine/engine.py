from __future__ import annotations

from typing import TYPE_CHECKING, Generic, TypeVar

if TYPE_CHECKING:
    from .runner import TSimTaskRunner
    from .settings import TExeSimEngineSettings


TExecSimEngine = TypeVar("TExecSimEngine", bound="ExecSimEngine")


class ExecSimEngine(Generic[TExeSimEngineSettings, TSimTaskRunner]):
    """
    可执行程序类型的仿真引擎
    """

    def __init__(self, settings: TExeSimEngineSettings, runner: TSimTaskRunner):
        self._settings: TExeSimEngineSettings = settings
        self._runner: TSimTaskRunner = runner

    @property
    def settings(self) -> TExeSimEngineSettings:
        return self._settings

    @settings.setter
    def settings(self, value: TExeSimEngineSettings):
        self._settings = value

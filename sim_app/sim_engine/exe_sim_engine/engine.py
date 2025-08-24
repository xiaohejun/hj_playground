"""
可执行程序类型的仿真引擎模块
"""

from __future__ import annotations

from typing import Generic
from sim_app.infrastructure.docker.pool import DockerConatainerPoolMgr, DockerContainerPool


from .typing import ExeSimEngineSettingsT, SimTaskRunnerT


class ExeSimEngine(Generic[ExeSimEngineSettingsT, SimTaskRunnerT]):
    """
    可执行程序类型的仿真引擎

    Args:
        ExeSimEngineSettingsT (_type_): _description_
        SimTaskRunnerT (_type_): _description_
    """

    _runner_cls: type[SimTaskRunnerT]

    def __init__(self, settings: ExeSimEngineSettingsT, pool_mgr: DockerConatainerPoolMgr):
        self._settings: ExeSimEngineSettingsT = settings
        self._container_pool = pool_mgr.register_pool(self._settings.image_spec)
        self._runner: SimTaskRunnerT = self._runner_cls(self)

    @property
    def container_pool(self) -> DockerContainerPool:
        """_summary_

        Returns:
            DockerConatainerPoolMgr: _description_
        """
        return self._container_pool

    @property
    def runner(self) -> SimTaskRunnerT:
        """_summary_

        Returns:
            SimTaskRunnerT: _description_
        """
        return self._runner

    @property
    def settings(self) -> ExeSimEngineSettingsT:
        """_summary_

        Returns:
            ExeSimEngineSettingsT: _description_
        """
        return self._settings

    @settings.setter
    def settings(self, value: ExeSimEngineSettingsT):
        self._settings = value

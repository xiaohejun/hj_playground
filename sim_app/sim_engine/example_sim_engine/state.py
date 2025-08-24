"""
Example仿真任务运行状态
"""

from __future__ import annotations

from typing import overload, TYPE_CHECKING
from sim_app.sim_engine.exe_sim_engine.state import (
    SimTaskPreparingRunState,
    SimTaskRunningState,
    SimTaskProcessingResultState,
    SimTaskFinishedState,
)
if TYPE_CHECKING:
    from .runner import ExampleSimTaskRunner

import logging
logger = logging.getLogger(__name__)

class ExampleSimTaskFinishedState(
    SimTaskFinishedState["ExampleSimTaskRunner"]
):
    def _handle(self) -> None:
        """
        TODO: 处理任务完成状态
        """
        pass


class ExampleSimTaskProcessingResultState(
    SimTaskProcessingResultState["ExampleSimTaskRunner", ExampleSimTaskFinishedState]
):
    _next_state_cls = ExampleSimTaskFinishedState

    def _handle(self) -> None:
        """
        TODO: 处理任务处理结果状态
        """
        pass


class ExampleSimTaskRunningState(
    SimTaskRunningState["ExampleSimTaskRunner", ExampleSimTaskProcessingResultState]
):
    _next_state_cls = ExampleSimTaskProcessingResultState
    
    def _handle(self) -> None:
        """
        TODO: 处理任务运行状态
        """
        with self.context.engine.container_pool.get_container() as container:
            for out, err in container.exec_command_stream(
                [
                    "python",
                    "-c",
                    "import time;\nfor i in range(3):\n    time.sleep(1)\n    print(i)",
                ]
            ):
                logger.info("stdout: %s", out)
                logger.error("stderr: %s", err)


class ExampleSimTaskPreparingRunState(
    SimTaskPreparingRunState["ExampleSimTaskRunner", ExampleSimTaskRunningState]
):
    _next_state_cls = ExampleSimTaskRunningState

    def _handle(self) -> None:
        """
        TODO: 处理任务准备运行状态
        """
        pass


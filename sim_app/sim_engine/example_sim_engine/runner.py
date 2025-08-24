"""
Example仿真任务运行器
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from sim_app.sim_engine.exe_sim_engine.runner import SimTaskRunner
from .task import ExampleSimTask
from .state import ExampleSimTaskPreparingRunState

if TYPE_CHECKING:
    from .engine import ExampleSimEngine


class ExampleSimTaskRunner(
    SimTaskRunner["ExampleSimEngine", ExampleSimTask, ExampleSimTaskPreparingRunState]
):
    """
    Example仿真任务运行器
    """
    _first_state_cls = ExampleSimTaskPreparingRunState


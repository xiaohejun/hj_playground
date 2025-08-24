"""
Example仿真引擎
"""

from __future__ import annotations

from sim_app.sim_engine.exe_sim_engine.engine import ExeSimEngine
from .settings import ExampleSimEngineSettings
from .runner import ExampleSimTaskRunner


class ExampleSimEngine(ExeSimEngine[ExampleSimEngineSettings, ExampleSimTaskRunner]):
    """
    Example仿真引擎
    """

    _runner_cls = ExampleSimTaskRunner

"""
Example仿真引擎配置
"""

from __future__ import annotations
from sim_app.sim_engine.exe_sim_engine.settings import ExeSimEngineSettings
from sim_app.infrastructure.docker.image import ImageSpec

class ExampleSimEngineSettings(ExeSimEngineSettings):
    """
    可执行程序类型的仿真引擎配置
    """

    name: str = "Example"
    image_spec: ImageSpec = ImageSpec(
        image="python:3.11-slim",
    )

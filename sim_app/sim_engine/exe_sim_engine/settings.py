"""
仿真引擎配置
"""

from __future__ import annotations


from pydantic import BaseSettings

from sim_app.infrastructure.docker.image import ImageSpec


class ExeSimEngineSettings(BaseSettings):
    """
    可执行程序类型的仿真引擎配置
    """

    name: str
    image_spec: ImageSpec

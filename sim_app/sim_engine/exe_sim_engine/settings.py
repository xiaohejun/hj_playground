"""
仿真引擎配置
"""

from __future__ import annotations

from typing import TypeVar

from pydantic import BaseSettings


class ExeSimEngineSettings(BaseSettings):
    """
    可执行程序类型的仿真引擎配置
    """

    name: str
    version: str
    image: str


TExeSimEngineSettings = TypeVar("TExeSimEngineSettings", bound=ExeSimEngineSettings)

from __future__ import annotations

from typing import TypeVar
from uuid import UUID

from pydantic import BaseModel

class ExampleSimTask(BaseModel):
    """
    Example仿真任务
    """
    id: UUID
    name: str = "Example仿真任务"

from pydantic import BaseModel
from typing import Literal

# Базовая схема задачи
class TaskBase(BaseModel):
    uuid: str
    title: str
    description: str | None = None
    status: Literal["создано", "в работе", "заверешено"]

# Схема для создания задачи
class TaskCreate(TaskBase):
    pass

# Схема для отображения задачи
class Task(TaskBase):
    class Config:
        orm_mode = True
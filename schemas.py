from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: str
    password_hash: str
    first_name: str
    created_at_dt: Any


class ReadUsers(BaseModel):
    email: str
    password_hash: str
    first_name: str
    created_at_dt: Any
    class Config:
        from_attributes = True


class Projects(BaseModel):
    user_id: int
    name: str
    color_hex: str
    created_at_dt: Any


class ReadProjects(BaseModel):
    user_id: int
    name: str
    color_hex: str
    created_at_dt: Any
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: int
    project_id: Optional[int]=None
    title: str
    due_date_dt: Optional[Any]=None
    priority: str
    is_completed: int
    created_at_dt: Any


class ReadTasks(BaseModel):
    user_id: int
    project_id: Optional[int]=None
    title: str
    due_date_dt: Optional[Any]=None
    priority: str
    is_completed: int
    created_at_dt: Any
    class Config:
        from_attributes = True


class Test(BaseModel):
    name: Optional[str]=None


class ReadTest(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    project_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTest(BaseModel):
    id: int = Field(...)
    name: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

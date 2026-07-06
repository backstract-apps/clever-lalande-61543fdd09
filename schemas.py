from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Categories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class EventReminders(BaseModel):
    event_id: Optional[Union[int, float]]=None
    offset_minutes: int


class ReadEventReminders(BaseModel):
    event_id: Optional[Union[int, float]]=None
    offset_minutes: int
    class Config:
        from_attributes = True


class Events(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    location: Optional[str]=None
    start_dt: Any
    end_dt: Any
    is_all_day: Optional[Union[int, float]]=None
    recurrence_rule: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadEvents(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    location: Optional[str]=None
    start_dt: Any
    end_dt: Any
    is_all_day: Optional[Union[int, float]]=None
    recurrence_rule: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    event_id: Optional[Union[int, float]]=None
    scheduled_dt: Any
    status: Optional[str]=None
    channel: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    event_id: Optional[Union[int, float]]=None
    scheduled_dt: Any
    status: Optional[str]=None
    channel: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    timezone: Optional[str]=None
    notification_preferences: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    timezone: Optional[str]=None
    notification_preferences: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    timezone: Optional[str]=None
    notification_preferences: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEvents(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    location: Optional[str]=None
    start_dt: str = Field(..., max_length=100)
    end_dt: str = Field(..., max_length=100)
    is_all_day: Optional[Union[int, float]]=None
    recurrence_rule: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    location: Optional[str]=None
    start_dt: str = Field(..., max_length=100)
    end_dt: str = Field(..., max_length=100)
    is_all_day: Optional[Union[int, float]]=None
    recurrence_rule: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    event_id: Optional[Union[int, float]]=None
    scheduled_dt: str = Field(..., max_length=100)
    status: Optional[str]=None
    channel: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    event_id: Optional[Union[int, float]]=None
    scheduled_dt: str = Field(..., max_length=100)
    status: Optional[str]=None
    channel: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEventReminders(BaseModel):
    event_id: Optional[Union[int, float]]=None
    offset_minutes: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutEventRemindersId(BaseModel):
    id: str = Field(..., max_length=100)
    event_id: Optional[Union[int, float]]=None
    offset_minutes: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    timezone: Optional[str]=None
    notification_preferences: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEventRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_event_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_event_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

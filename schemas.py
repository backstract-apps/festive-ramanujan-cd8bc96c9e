from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    linked_student_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    linked_student_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ClassSections(BaseModel):
    grade_level: Optional[int]=None
    section_name: Optional[str]=None
    primary_teacher_id: Optional[int]=None
    academic_year: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadClassSections(BaseModel):
    grade_level: Optional[int]=None
    section_name: Optional[str]=None
    primary_teacher_id: Optional[int]=None
    academic_year: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AttendanceRecords(BaseModel):
    student_id: Optional[int]=None
    class_section_id: Optional[int]=None
    attendance_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAttendanceRecords(BaseModel):
    student_id: Optional[int]=None
    class_section_id: Optional[int]=None
    attendance_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FeeTransactions(BaseModel):
    student_id: Optional[int]=None
    amount_due: Optional[float]=None
    amount_paid: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadFeeTransactions(BaseModel):
    student_id: Optional[int]=None
    amount_due: Optional[float]=None
    amount_paid: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Announcements(BaseModel):
    author_id: Optional[int]=None
    target_class_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAnnouncements(BaseModel):
    author_id: Optional[int]=None
    target_class_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAnnouncements(BaseModel):
    author_id: Optional[int]=None
    target_class_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttendanceRecords(BaseModel):
    student_id: Optional[int]=None
    class_section_id: Optional[int]=None
    attendance_date: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFeeTransactions(BaseModel):
    student_id: Optional[int]=None
    amount_due: Optional[Any]=None
    amount_paid: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutClassSectionsId(BaseModel):
    id: int = Field(...)
    grade_level: Optional[int]=None
    section_name: Optional[str]=None
    primary_teacher_id: Optional[int]=None
    academic_year: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostClassSections(BaseModel):
    grade_level: Optional[int]=None
    section_name: Optional[str]=None
    primary_teacher_id: Optional[int]=None
    academic_year: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFeeTransactionsId(BaseModel):
    id: int = Field(...)
    student_id: Optional[int]=None
    amount_due: Optional[Any]=None
    amount_paid: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    linked_student_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    linked_student_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAnnouncementsId(BaseModel):
    id: int = Field(...)
    author_id: Optional[int]=None
    target_class_id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceRecordsId(BaseModel):
    id: int = Field(...)
    student_id: Optional[int]=None
    class_section_id: Optional[int]=None
    attendance_date: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAnnouncementsIdQueryParams(BaseModel):
    """Query parameter validation for get_announcements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnnouncementsIdQueryParams(BaseModel):
    """Query parameter validation for delete_announcements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClassSectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_class_sections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetClassSectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_class_sections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFeeTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_fee_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFeeTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_fee_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True

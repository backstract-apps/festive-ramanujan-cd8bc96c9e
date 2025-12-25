from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    attendance_records_one = query.first()

    attendance_records_one = (
        (
            attendance_records_one.to_dict()
            if hasattr(attendance_records_one, "to_dict")
            else vars(attendance_records_one)
        )
        if attendance_records_one
        else attendance_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_one": attendance_records_one},
    }
    return res


async def get_announcements_id(db: Session, id: int):

    query = db.query(models.Announcements)
    query = query.filter(and_(models.Announcements.id == id))

    announcements_one = query.first()

    announcements_one = (
        (
            announcements_one.to_dict()
            if hasattr(announcements_one, "to_dict")
            else vars(announcements_one)
        )
        if announcements_one
        else announcements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_one": announcements_one},
    }
    return res


async def get_attendance_records(db: Session):

    query = db.query(models.AttendanceRecords)

    attendance_records_all = query.all()
    attendance_records_all = (
        [new_data.to_dict() for new_data in attendance_records_all]
        if attendance_records_all
        else attendance_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_all": attendance_records_all},
    }
    return res


async def delete_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_records_deleted = record_to_delete.to_dict()
    else:
        attendance_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_deleted": attendance_records_deleted},
    }
    return res


async def post_announcements(db: Session, raw_data: schemas.PostAnnouncements):
    author_id: int = raw_data.author_id
    target_class_id: int = raw_data.target_class_id
    title: str = raw_data.title
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "content": content,
        "author_id": author_id,
        "created_at_dt": created_at_dt,
        "target_class_id": target_class_id,
    }
    new_announcements = models.Announcements(**record_to_be_added)
    db.add(new_announcements)
    db.commit()
    # db.refresh(new_announcements)
    announcements_inserted_record = new_announcements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_inserted_record": announcements_inserted_record},
    }
    return res


async def delete_announcements_id(db: Session, id: int):

    query = db.query(models.Announcements)
    query = query.filter(and_(models.Announcements.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        announcements_deleted = record_to_delete.to_dict()
    else:
        announcements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_deleted": announcements_deleted},
    }
    return res


async def get_fee_transactions(db: Session):

    query = db.query(models.FeeTransactions)

    fee_transactions_all = query.all()
    fee_transactions_all = (
        [new_data.to_dict() for new_data in fee_transactions_all]
        if fee_transactions_all
        else fee_transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fee_transactions_all": fee_transactions_all},
    }
    return res


async def post_attendance_records(db: Session, raw_data: schemas.PostAttendanceRecords):
    student_id: int = raw_data.student_id
    class_section_id: int = raw_data.class_section_id
    attendance_date: datetime.date = convert_to_datetime(raw_data.attendance_date)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "student_id": student_id,
        "created_at_dt": created_at_dt,
        "attendance_date": attendance_date,
        "class_section_id": class_section_id,
    }
    new_attendance_records = models.AttendanceRecords(**record_to_be_added)
    db.add(new_attendance_records)
    db.commit()
    # db.refresh(new_attendance_records)
    attendance_records_inserted_record = new_attendance_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "attendance_records_inserted_record": attendance_records_inserted_record
        },
    }
    return res


async def post_fee_transactions(db: Session, raw_data: schemas.PostFeeTransactions):
    student_id: int = raw_data.student_id
    amount_due: float = raw_data.amount_due
    amount_paid: float = raw_data.amount_paid
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "amount_due": amount_due,
        "student_id": student_id,
        "amount_paid": amount_paid,
        "created_at_dt": created_at_dt,
    }
    new_fee_transactions = models.FeeTransactions(**record_to_be_added)
    db.add(new_fee_transactions)
    db.commit()
    # db.refresh(new_fee_transactions)
    fee_transactions_inserted_record = new_fee_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fee_transactions_inserted_record": fee_transactions_inserted_record},
    }
    return res


async def put_class_sections_id(db: Session, raw_data: schemas.PutClassSectionsId):
    id: int = raw_data.id
    grade_level: int = raw_data.grade_level
    section_name: str = raw_data.section_name
    primary_teacher_id: int = raw_data.primary_teacher_id
    academic_year: str = raw_data.academic_year
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ClassSections)
    query = query.filter(and_(models.ClassSections.id == id))
    class_sections_edited_record = query.first()

    if class_sections_edited_record:
        for key, value in {
            "id": id,
            "grade_level": grade_level,
            "section_name": section_name,
            "academic_year": academic_year,
            "created_at_dt": created_at_dt,
            "primary_teacher_id": primary_teacher_id,
        }.items():
            setattr(class_sections_edited_record, key, value)

        db.commit()

        # db.refresh(class_sections_edited_record)

        class_sections_edited_record = (
            class_sections_edited_record.to_dict()
            if hasattr(class_sections_edited_record, "to_dict")
            else vars(class_sections_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_edited_record": class_sections_edited_record},
    }
    return res


async def delete_class_sections_id(db: Session, id: int):

    query = db.query(models.ClassSections)
    query = query.filter(and_(models.ClassSections.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        class_sections_deleted = record_to_delete.to_dict()
    else:
        class_sections_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_deleted": class_sections_deleted},
    }
    return res


async def get_class_sections(db: Session):

    query = db.query(models.ClassSections)

    class_sections_all = query.all()
    class_sections_all = (
        [new_data.to_dict() for new_data in class_sections_all]
        if class_sections_all
        else class_sections_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_all": class_sections_all},
    }
    return res


async def get_class_sections_id(db: Session, id: int):

    query = db.query(models.ClassSections)
    query = query.filter(and_(models.ClassSections.id == id))

    class_sections_one = query.first()

    class_sections_one = (
        (
            class_sections_one.to_dict()
            if hasattr(class_sections_one, "to_dict")
            else vars(class_sections_one)
        )
        if class_sections_one
        else class_sections_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_one": class_sections_one},
    }
    return res


async def post_class_sections(db: Session, raw_data: schemas.PostClassSections):
    grade_level: int = raw_data.grade_level
    section_name: str = raw_data.section_name
    primary_teacher_id: int = raw_data.primary_teacher_id
    academic_year: str = raw_data.academic_year
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "grade_level": grade_level,
        "section_name": section_name,
        "academic_year": academic_year,
        "created_at_dt": created_at_dt,
        "primary_teacher_id": primary_teacher_id,
    }
    new_class_sections = models.ClassSections(**record_to_be_added)
    db.add(new_class_sections)
    db.commit()
    # db.refresh(new_class_sections)
    class_sections_inserted_record = new_class_sections.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"class_sections_inserted_record": class_sections_inserted_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_fee_transactions_id(db: Session, raw_data: schemas.PutFeeTransactionsId):
    id: int = raw_data.id
    student_id: int = raw_data.student_id
    amount_due: float = raw_data.amount_due
    amount_paid: float = raw_data.amount_paid
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.FeeTransactions)
    query = query.filter(and_(models.FeeTransactions.id == id))
    fee_transactions_edited_record = query.first()

    if fee_transactions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "amount_due": amount_due,
            "student_id": student_id,
            "amount_paid": amount_paid,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(fee_transactions_edited_record, key, value)

        db.commit()

        # db.refresh(fee_transactions_edited_record)

        fee_transactions_edited_record = (
            fee_transactions_edited_record.to_dict()
            if hasattr(fee_transactions_edited_record, "to_dict")
            else vars(fee_transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fee_transactions_edited_record": fee_transactions_edited_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    linked_student_id: int = raw_data.linked_student_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "linked_student_id": linked_student_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    linked_student_id: int = raw_data.linked_student_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "linked_student_id": linked_student_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_announcements(db: Session):

    query = db.query(models.Announcements)

    announcements_all = query.all()
    announcements_all = (
        [new_data.to_dict() for new_data in announcements_all]
        if announcements_all
        else announcements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_all": announcements_all},
    }
    return res


async def put_announcements_id(db: Session, raw_data: schemas.PutAnnouncementsId):
    id: int = raw_data.id
    author_id: int = raw_data.author_id
    target_class_id: int = raw_data.target_class_id
    title: str = raw_data.title
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Announcements)
    query = query.filter(and_(models.Announcements.id == id))
    announcements_edited_record = query.first()

    if announcements_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "content": content,
            "author_id": author_id,
            "created_at_dt": created_at_dt,
            "target_class_id": target_class_id,
        }.items():
            setattr(announcements_edited_record, key, value)

        db.commit()

        # db.refresh(announcements_edited_record)

        announcements_edited_record = (
            announcements_edited_record.to_dict()
            if hasattr(announcements_edited_record, "to_dict")
            else vars(announcements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_edited_record": announcements_edited_record},
    }
    return res


async def get_fee_transactions_id(db: Session, id: int):

    query = db.query(models.FeeTransactions)
    query = query.filter(and_(models.FeeTransactions.id == id))

    fee_transactions_one = query.first()

    fee_transactions_one = (
        (
            fee_transactions_one.to_dict()
            if hasattr(fee_transactions_one, "to_dict")
            else vars(fee_transactions_one)
        )
        if fee_transactions_one
        else fee_transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fee_transactions_one": fee_transactions_one},
    }
    return res


async def put_attendance_records_id(
    db: Session, raw_data: schemas.PutAttendanceRecordsId
):
    id: int = raw_data.id
    student_id: int = raw_data.student_id
    class_section_id: int = raw_data.class_section_id
    attendance_date: datetime.date = convert_to_datetime(raw_data.attendance_date)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))
    attendance_records_edited_record = query.first()

    if attendance_records_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "student_id": student_id,
            "created_at_dt": created_at_dt,
            "attendance_date": attendance_date,
            "class_section_id": class_section_id,
        }.items():
            setattr(attendance_records_edited_record, key, value)

        db.commit()

        # db.refresh(attendance_records_edited_record)

        attendance_records_edited_record = (
            attendance_records_edited_record.to_dict()
            if hasattr(attendance_records_edited_record, "to_dict")
            else vars(attendance_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_edited_record": attendance_records_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_fee_transactions_id(db: Session, id: int):

    query = db.query(models.FeeTransactions)
    query = query.filter(and_(models.FeeTransactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        fee_transactions_deleted = record_to_delete.to_dict()
    else:
        fee_transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fee_transactions_deleted": fee_transactions_deleted},
    }
    return res

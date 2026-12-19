"""Shared record persistence and validation; independent of master feature services."""
from contextlib import contextmanager
from datetime import date
from decimal import Decimal, InvalidOperation
from functools import lru_cache
import json
import re

from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy import ARRAY, Boolean, Date as SQLDate, Integer, MetaData, Numeric, SmallInteger, String, Table, select, text
from sqlalchemy.exc import IntegrityError

from app.master_module.catalog import ADMIN_MASTER, FIELD_CHOICES, MASTERS, SECRET_FIELDS


def public_record(name, row):
    return {field: value for field, value in row.items() if field not in SECRET_FIELDS.get(name, ())}



@lru_cache(maxsize=64)
def reflect_table(engine, name):
    return Table(name, MetaData(), schema="public", autoload_with=engine)



def get_master_table(db, name):
    if name not in MASTERS:
        raise HTTPException(404, "Master table was not found.")
    table = reflect_table(db.get_bind().engine, name)
    if name == ADMIN_MASTER and not {"state_lgd_code", "district_lgd_code", "updated_at"}.issubset(table.c.keys()):
        reflect_table.cache_clear()
        table = reflect_table(db.get_bind().engine, name)
        if not {"state_lgd_code", "district_lgd_code", "updated_at"}.issubset(table.c.keys()):
            raise HTTPException(503, "Apply the master-admin state-scope migration before managing accounts.")
    return MASTERS[name], table



def integer_max(column):
    return 32767 if isinstance(column.type, SmallInteger) else 2**31 - 1



def numeric_value(value, column):
    if not re.fullmatch(r"-?[0-9]{1,10}", value):
        raise HTTPException(422, f"Enter a whole number for {column.name.replace('_', ' ')}.")
    number = int(value)
    maximum = integer_max(column)
    if not -maximum - 1 <= number <= maximum:
        raise HTTPException(422, f"The value for {column.name.replace('_', ' ')} is out of range.")
    return number



def filter_value(column, value):
    if isinstance(column.type, Integer):
        return numeric_value(value, column)
    if isinstance(column.type, Boolean):
        if value not in ("true", "false"):
            raise HTTPException(422, f"{column.name.replace('_', ' ')} must be true or false.")
        return value == "true"
    return value



def new_value(column, value):
    label = column.name.replace("_", " ").capitalize()
    if value is None and column.nullable:
        return None
    if isinstance(column.type, Integer):
        minimum = 0 if column.name == "sort_order" else 1
        maximum = integer_max(column)
        if type(value) is not int or not minimum <= value <= maximum:
            raise HTTPException(422, f"{label} must be a whole number from {minimum} to {maximum}.")
        return value
    if isinstance(column.type, Boolean):
        if type(value) is not bool:
            raise HTTPException(422, f"{label} must be true or false.")
        return value
    if isinstance(column.type, SQLDate):
        try:
            return value if isinstance(value, date) else date.fromisoformat(value)
        except (TypeError, ValueError):
            raise HTTPException(422, f"Enter a valid date for {label.lower()}.") from None
    if isinstance(column.type, Numeric):
        try:
            number = Decimal(str(value))
        except (InvalidOperation, TypeError, ValueError):
            raise HTTPException(422, f"Enter a valid number for {label.lower()}.") from None
        if not number.is_finite():
            raise HTTPException(422, f"Enter a valid number for {label.lower()}.")
        return number
    if isinstance(column.type, ARRAY):
        if not isinstance(value, list) or not value or len(value) > 100:
            raise HTTPException(422, f"Choose at least one value for {label.lower()}.")
        limit = column.type.item_type.length
        if any(not isinstance(item, str) or not 1 <= len(item) <= limit or "\x00" in item for item in value):
            raise HTTPException(422, f"Choose valid values for {label.lower()}.")
        return list(dict.fromkeys(value))
    if not isinstance(column.type, String) or not isinstance(value, str) or "\x00" in value:
        raise HTTPException(422, f"Enter a valid value for {label.lower()}.")

    value = value.strip()
    if not value:
        if column.nullable:
            return None
        raise HTTPException(422, f"{label} is required.")
    if column.type.length and len(value) > column.type.length:
        raise HTTPException(422, f"{label} must be {column.type.length} characters or fewer.")
    if column.name == "accent_color" and not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise HTTPException(422, "Accent color must be a six-digit hex color.")
    if column.name in FIELD_CHOICES and value not in FIELD_CHOICES[column.name]:
        raise HTTPException(422, f"Choose a valid value for {label.lower()}.")
    return value



def fetch_record(db, table, spec, record_key, *, lock=False):
    key_column = table.c[spec.key]
    key = filter_value(key_column, record_key)
    where_key = key_column == key
    query = select(table).where(where_key)
    if lock:
        query = query.with_for_update()
    row = db.execute(query).mappings().one_or_none()
    if row is None:
        raise HTTPException(404, "Master record was not found.")
    return where_key, row



def check_version(row, expected_updated_at):
    if row["updated_at"] != expected_updated_at:
        raise HTTPException(409, "This record changed after you opened it. Cancel and reopen it to see the latest values.")



@contextmanager
def write_transaction(db, *, deleting=False):
    try:
        yield
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        state = getattr(exc.orig, "sqlstate", None)
        if state == "23505":
            raise HTTPException(409, "A record with this value already exists in this master or parent group.") from exc
        if state in {"23001", "23503"}:
            message = "This record is in use and cannot be deleted." if deleting else "This change conflicts with a linked record or a missing parent."
            raise HTTPException(409, message) from exc
        if state in {"23502", "23514"}:
            raise HTTPException(422, "The change violates this master's database rules.") from exc
        raise



def audit_record(db, name, key, operation, old, new, admin_id, updated_at=None):
    old = public_record(name, old)
    new = public_record(name, new)
    db.execute(text("""
        INSERT INTO public.master_data_audit
            (table_name, record_key, operation, old_values, new_values, updated_by, updated_at)
        VALUES (:table_name, :record_key, :operation, CAST(:old_values AS jsonb), CAST(:new_values AS jsonb),
                :updated_by, COALESCE(:updated_at, clock_timestamp()))
    """), {
        "table_name": name,
        "record_key": str(key),
        "operation": operation,
        "old_values": json.dumps(jsonable_encoder(old)),
        "new_values": json.dumps(jsonable_encoder(new)),
        "updated_by": admin_id,
        "updated_at": updated_at,
    })


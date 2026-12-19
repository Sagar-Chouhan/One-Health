"""Master administration use cases for COHV participants."""
import re
from fastapi import HTTPException
from pydantic import ValidationError
from sqlalchemy import func, insert, select, update
from app.core.security import hash_pin
from app.master_module.catalog import SUPERVISOR_MASTER, VOLUNTEER_MASTER
from app.master_module.record_store import (
    audit_record as _audit, check_version as _check_version, get_master_table as _master,
    new_value as _new_value, public_record as _public_record, fetch_record as _record,
    write_transaction as _write,
)
from app.cohv_module.volunteers.schemas import VolunteerRegistrationRequest
from app.cohv_module.volunteers.service import (
    get_institution_name, validate_department_selection, validate_mobile_and_email,
    validate_reference_ids,
)

def _volunteer_request(values):
    try:
        return VolunteerRegistrationRequest.model_validate(values)
    except ValidationError as exc:
        errors = [{key: error[key] for key in ("loc", "msg", "type")} for error in exc.errors()]
        raise HTTPException(422, errors) from None


def _active_department_name(db, department_id):
    if type(department_id) is not int or department_id < 1:
        raise HTTPException(422, "Select a department.")
    departments = _master(db, "department_master")[1]
    department_name = db.scalar(select(departments.c.department_name).where(
        departments.c.department_id == department_id,
        departments.c.is_active,
    ))
    if department_name is None:
        raise HTTPException(422, "Select an active department.")
    return department_name


def create_volunteer(db, data, admin_id):
    data = dict(data)
    data["department_name"] = _active_department_name(db, data.get("department_id"))
    request = _volunteer_request(data)
    validate_reference_ids(db, request)
    validate_mobile_and_email(db, request)
    institution_is_other = validate_department_selection(db, request)
    values = {
        "volunteer_name": request.volunteer_name,
        "gender": request.gender,
        "date_of_birth": request.date_of_birth,
        "mobile_no": request.mobile_no,
        "email": request.email,
        "department_name": request.department_name,
        "department_id": request.department_id,
        "institution_type_id": request.institution_type_id,
        "institution_name": get_institution_name(db, request.department_id, request.institution_type_id),
        "other_institution_name": request.other_institution_name if institution_is_other else None,
        "state_lgd_code": request.state_lgd_code,
        "district_lgd_code": request.district_lgd_code,
        "block_lgd_code": request.block_lgd_code,
        "gram_panchayat_lgd_code": request.gram_panchayat_lgd_code,
        "village_lgd_code": request.village_lgd_code,
        "date_of_joining": request.date_of_joining,
        "education_id": request.education_id,
        "profession_id": request.profession_id,
        "supervisor_id": request.supervisor_id,
        "pin_hash": hash_pin(request.pin),
    }
    spec, table = _master(db, VOLUNTEER_MASTER)
    with _write(db):
        created = dict(db.execute(insert(table).values(**values).returning(table)).mappings().one())
        _audit(db, VOLUNTEER_MASTER, created[spec.key], "CREATE", {}, created, admin_id, created["updated_at"])
    return _public_record(VOLUNTEER_MASTER, created)


def update_volunteer(db, record_key, expected_updated_at, changes, admin_id):
    spec, table = _master(db, VOLUNTEER_MASTER)
    unexpected = sorted(changes.keys() - set(spec.update_fields))
    if unexpected:
        raise HTTPException(422, f"These fields are read-only: {', '.join(unexpected)}.")

    where_key, row = _record(db, table, spec, record_key, lock=True)
    _check_version(row, expected_updated_at)
    candidate = dict(row)
    for field, value in changes.items():
        if field != "pin":
            candidate[field] = _new_value(table.c[field], value)
    candidate.update({
        "pin": "0000",
        "latitude": candidate.get("reg_latitude"),
        "longitude": candidate.get("reg_longitude"),
        "gps_accuracy_m": candidate.get("reg_gps_accuracy_m"),
        "gps_unavailable_reason": candidate.get("reg_gps_unavailable_reason"),
    })
    candidate["department_name"] = _active_department_name(db, candidate.get("department_id"))
    request = _volunteer_request(candidate)
    validate_reference_ids(db, request)
    institution_is_other = validate_department_selection(db, request)

    normalized = request.model_dump()
    values = {}
    for field in changes:
        if field == "pin":
            pin = changes[field]
            if pin is not None:
                if not isinstance(pin, str) or not re.fullmatch(r"[0-9]{4,6}", pin):
                    raise HTTPException(422, "PIN must be 4 to 6 digits.")
                values["pin_hash"] = hash_pin(pin)
        elif field in normalized:
            values[field] = normalized[field]
        else:
            values[field] = candidate[field]

    if {"department_id", "department_name", "institution_type_id", "other_institution_name"}.intersection(changes):
        values["department_name"] = request.department_name
        values["institution_name"] = get_institution_name(db, request.department_id, request.institution_type_id)
        values["other_institution_name"] = request.other_institution_name if institution_is_other else None

    new_values = {field: value for field, value in values.items() if row.get(field) != value}
    if not new_values:
        return _public_record(VOLUNTEER_MASTER, row)

    with _write(db):
        updated = dict(db.execute(
            update(table).where(where_key).values(**new_values, updated_at=func.now()).returning(table)
        ).mappings().one())
        old_values = {field: row.get(field) for field in new_values}
        _audit(db, VOLUNTEER_MASTER, row[spec.key], "UPDATE", old_values, new_values, admin_id, updated["updated_at"])
    return _public_record(VOLUNTEER_MASTER, updated)


def _supervisor_values(db, data, *, creating):
    spec, table = _master(db, SUPERVISOR_MASTER)
    allowed = (*spec.editable, *spec.create_fields) if creating else spec.update_fields
    unexpected = sorted(data.keys() - set(allowed))
    if unexpected:
        raise HTTPException(422, f"These fields are read-only: {', '.join(unexpected)}.")

    values = {}
    for field, value in data.items():
        if field == "password":
            if value is None and not creating:
                continue
            if not isinstance(value, str) or not 1 <= len(value) <= 128 or "\x00" in value:
                raise HTTPException(422, "Password must be between 1 and 128 characters.")
            values["password_hash"] = hash_pin(value)
        else:
            values[field] = _new_value(table.c[field], value)

    mobile = values.get("mobile_no")
    if mobile is not None and not re.fullmatch(r"[6-9][0-9]{9}", mobile):
        raise HTTPException(422, "Mobile number must be a valid 10-digit number.")
    email = values.get("email")
    if email is not None:
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            raise HTTPException(422, "E-mail is not a valid address.")
        values["email"] = email.lower()

    if creating:
        required = ("supervisor_name", "mobile_no", "email", "role_id", "department_id", "state_lgd_code", "password_hash")
        missing = [field.replace("_hash", "") for field in required if values.get(field) is None]
        if missing:
            raise HTTPException(422, f"Required fields: {', '.join(missing)}.")

    if "department_id" in values and values["department_id"] is None:
        raise HTTPException(422, "Select a department.")
    department_id = values.get("department_id")
    if department_id is not None and "department_name" in table.c:
        values["department_name"] = _active_department_name(db, department_id)
    return values


def create_supervisor(db, data, admin_id):
    spec, table = _master(db, SUPERVISOR_MASTER)
    values = _supervisor_values(db, data, creating=True)
    with _write(db):
        created = dict(db.execute(insert(table).values(**values).returning(table)).mappings().one())
        _audit(db, SUPERVISOR_MASTER, created[spec.key], "CREATE", {}, created, admin_id, created["updated_at"])
    return _public_record(SUPERVISOR_MASTER, created)


def update_supervisor(db, record_key, expected_updated_at, changes, admin_id):
    spec, table = _master(db, SUPERVISOR_MASTER)
    values = _supervisor_values(db, changes, creating=False)
    where_key, row = _record(db, table, spec, record_key, lock=True)
    _check_version(row, expected_updated_at)
    new_values = {field: value for field, value in values.items() if row.get(field) != value}
    if not new_values:
        return _public_record(SUPERVISOR_MASTER, row)
    with _write(db):
        updated = dict(db.execute(
            update(table).where(where_key).values(**new_values, updated_at=func.now()).returning(table)
        ).mappings().one())
        old_values = {field: row.get(field) for field in new_values}
        _audit(db, SUPERVISOR_MASTER, row[spec.key], "UPDATE", old_values, new_values, admin_id, updated["updated_at"])
    return _public_record(SUPERVISOR_MASTER, updated)

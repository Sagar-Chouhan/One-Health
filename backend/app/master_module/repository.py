import re

from fastapi import HTTPException
from sqlalchemy import ARRAY, Boolean, Date as SQLDate, Integer, Numeric, Text, cast, delete, func, insert, or_, select, text, update

from app.master_module.accounts_repository import label_search, present_accounts
from app.master_module.record_store import (
    public_record as _public_record,
    reflect_table as _table,
    get_master_table as _master,
    integer_max as _integer_max,
    filter_value as _filter_value,
    new_value as _new_value,
    fetch_record as _record,
    check_version as _check_version,
    write_transaction as _write,
    audit_record as _audit,
)
from app.master_module.catalog import ADMIN_MASTER, FIELD_CHOICES, GEOGRAPHY_PARENTS, MASTERS, SUPERVISOR_MASTER, VOLUNTEER_MASTER
from app.master_module.dependencies import SYSTEM_ROLES, SYSTEM_SECTORS, check_delete, check_update, lock_system_status_fields
VIRTUAL_FIELDS = {
    ADMIN_MASTER: {
        "password": {
            "name": "password", "type": "password", "required": False,
            "max_length": 256, "minimum": None, "maximum": None, "choices": [],
        },
    },
    SUPERVISOR_MASTER: {
        "password": {
            "name": "password", "type": "password", "required": False,
            "max_length": 128, "minimum": None, "maximum": None, "choices": [],
        },
    },
    VOLUNTEER_MASTER: {
        "pin": {
            "name": "pin", "type": "password", "required": False,
            "max_length": 6, "minimum": None, "maximum": None, "choices": [],
        },
    },
}

REFERENCE_FIELDS = {
    "state_lgd_code": ("state_master", "state_lgd_code", "state_name", (), "State"),
    "district_lgd_code": ("district_master", "district_lgd_code", "district_name", ("state_lgd_code",), "District"),
    "block_lgd_code": (
        "block_master", "block_lgd_code", "block_name",
        ("state_lgd_code", "district_lgd_code"), "Block",
    ),
    "gram_panchayat_lgd_code": (
        "gram_panchayat_master", "gram_panchayat_lgd_code", "gram_panchayat_name",
        ("state_lgd_code", "district_lgd_code", "block_lgd_code"), "Gram Panchayat",
    ),
    "village_lgd_code": (
        "village_master", "village_lgd_code", "village_name",
        ("state_lgd_code", "district_lgd_code", "block_lgd_code", "gram_panchayat_lgd_code"), "Village",
    ),
    "department_id": ("department_master", "department_id", "department_name", (), "Department Name"),
    "role_id": ("role_master", "role_id", "role_name", (), "Role"),
    "education_id": ("education_master", "education_id", "education_name", (), "Education"),
    "profession_id": ("profession_master", "profession_id", "profession_name", ("department_id",), "Profession"),
    "institution_type_id": (
        "cohv_institution_type_master", "institution_type_id", "option_name", ("department_id",), "Institution Type",
    ),
    "supervisor_id": (
        "cohv_supervisor", "supervisor_id", "supervisor_name",
        ("department_id", "state_lgd_code", "district_lgd_code"), "Reporting Supervisor",
    ),
    "sub_picker_id": ("event_subpicker_master", "sub_picker_id", "sub_picker_name", (), "Event Subpicker"),
    "population_type_id": (
        "population_type_master", "population_type_id", "population_type_name", (), "Population Type",
    ),
    "sector_code": ("sector_master", "sector_code", "sector_name", (), "Sector"),
}

FIELD_ORDER = {
    name: index for index, name in enumerate((
        "role_id", "department_id", "institution_type_id",
        "state_lgd_code", "district_lgd_code", "block_lgd_code",
        "gram_panchayat_lgd_code", "village_lgd_code",
        "education_id", "profession_id", "supervisor_id",
    ))
}


def _field(column):
    value_type = "text"
    if isinstance(column.type, Boolean):
        value_type = "boolean"
    elif isinstance(column.type, Integer):
        value_type = "integer"
    elif isinstance(column.type, ARRAY):
        value_type = "multiple"
    elif isinstance(column.type, SQLDate):
        value_type = "date"
    elif isinstance(column.type, Numeric):
        value_type = "decimal"
    return {
        "name": column.name,
        "type": value_type,
        "required": not column.nullable,
        "max_length": getattr(column.type, "length", None),
        "minimum": (0 if column.name == "sort_order" else 1) if value_type == "integer" else None,
        "maximum": _integer_max(column) if value_type == "integer" else None,
    }


def get_catalog(db, selected=None):
    catalog = []
    masters = MASTERS
    needed = None
    if selected is not None:
        spec = MASTERS[selected]
        masters = {selected: spec}
        needed = set((*spec.update_fields, *spec.create_fields, *spec.filters))
        if "applicable_sectors" in needed:
            needed.add("sector_code")
    reference_fields = _reference_fields(db, needed)
    for name, spec in masters.items():
        _, table = _master(db, name)
        visible = spec.columns or tuple(dict.fromkeys((spec.key, *spec.editable, *table.c.keys())))
        form_editable = tuple(
            field for field in spec.editable
            if not (name == VOLUNTEER_MASTER and field == "supervisor_id")
        )
        update_fields = _ordered_fields((*form_editable, *spec.edit_only_fields))
        create_fields = _ordered_fields((*form_editable, *spec.create_fields))
        catalog.append({
            "name": name,
            "label": spec.label,
            "key": spec.key,
            "columns": [key for key in visible if key not in {"created_at", "updated_at"}],
            "column_labels": dict(spec.column_labels),
            "fields": [
                _form_field_by_name(name, table, key, reference_fields)
                for key in update_fields
            ],
            "create_fields": [
                _form_field_by_name(name, table, key, reference_fields, creating=True)
                for key in create_fields
            ],
            "filters": [_form_field(table.c[key], reference_fields) for key in spec.filters],
        })
    return catalog


def _ordered_fields(fields):
    positions = {field: index for index, field in enumerate(fields)}
    return sorted(fields, key=lambda field: (FIELD_ORDER.get(field, len(FIELD_ORDER)), positions[field]))


def _reference_fields(db, needed=None):
    fields = {}
    for field, (table_name, key, label, parents, display_label) in REFERENCE_FIELDS.items():
        if needed is not None and field not in needed:
            continue
        table = _table(db.get_bind().engine, table_name)
        selected = [table.c[key], table.c[label], *(table.c[parent] for parent in parents)]
        if field == "role_id":
            selected.append(table.c.role_code)
        query = select(*selected)
        if "is_active" in table.c:
            query = query.where(table.c.is_active)
        if "sort_order" in table.c:
            query = query.order_by(table.c.sort_order, table.c[label])
        else:
            query = query.order_by(table.c[label], table.c[key])
        options = []
        for row in db.execute(query).mappings():
            text_label = row[label]
            if field == "supervisor_id" and row.get("supervisor_code"):
                text_label = f"{text_label} ({row['supervisor_code']})"
            option = {"value": row[key], "label": text_label}
            if field == "role_id":
                option["role_code"] = row["role_code"]
            if parents:
                option["parents"] = {parent: row[parent] for parent in parents}
            options.append(option)
        fields[field] = {
            "label": display_label,
            "choices": options,
            "depends_on": list(parents),
        }
    return fields


def _form_field_by_name(name, table, key, reference_fields, *, creating=False):
    virtual = VIRTUAL_FIELDS.get(name, {}).get(key)
    if virtual is not None:
        field = dict(virtual)
        field["required"] = creating
        return field
    field = _form_field(table.c[key], reference_fields, creating=creating)
    if name == ADMIN_MASTER:
        if key == "email":
            field["label"] = "Username / email"
        elif key == "role_id":
            field["choices"] = [choice for choice in field["choices"]
                                if choice["role_code"] != "SUPER_ADMIN"]
        elif key == "state_lgd_code":
            field["label"] = "Assigned state (State Admin)"
        elif key == "district_lgd_code":
            field["label"] = "Assigned district (District Admin)"
            states = {choice["value"]: choice["label"] for choice in reference_fields["state_lgd_code"]["choices"]}
            field["depends_on"] = []
            field["choices"] = [
                {**choice, "label": f"{choice['label']} ({states.get(choice['parents']['state_lgd_code'], choice['parents']['state_lgd_code'])})"}
                for choice in field["choices"]
            ]
    if key == "department_id" and name in {VOLUNTEER_MASTER, SUPERVISOR_MASTER}:
        field["required"] = True
    return field


def _form_field(column, reference_fields, *, creating=False):
    field = _field(column)
    if creating:
        field["required"] = field["required"] and column.server_default is None
    if column.name == "applicable_sectors":
        sectors = reference_fields["sector_code"]["choices"]
        field["choices"] = [{"value": "all", "label": "All sectors"}, *sectors]
    elif column.name in reference_fields and not column.primary_key:
        field.update(reference_fields[column.name])
    else:
        field["choices"] = FIELD_CHOICES.get(column.name, [])
    return field


def list_records(db, name, query, filters, page, page_size):
    spec, table = _master(db, name)
    conditions = []
    if query:
        columns = dict.fromkeys((spec.key, *spec.editable, *spec.filters, *spec.columns))
        searches = [cast(table.c[key], Text).icontains(query, autoescape=True) for key in columns]
        if name == ADMIN_MASTER:
            searches.append(label_search(db, table, query))
        conditions.append(or_(*searches))
    for field, value in filters.items():
        if field not in spec.filters:
            raise HTTPException(422, f"Unsupported filter: {field}.")
        conditions.append(table.c[field] == _filter_value(table.c[field], value))

    total = db.scalar(select(func.count()).select_from(table).where(*conditions))
    records = db.execute(
        select(table).where(*conditions).order_by(table.c[spec.key]).offset((page - 1) * page_size).limit(page_size)
    ).mappings()
    rows = [_public_record(name, row) for row in records]
    if name == ADMIN_MASTER:
        rows = present_accounts(db, rows)
    rows = lock_system_status_fields(db, name, rows)
    return {"records": rows, "total": total, "page": page, "page_size": page_size}


def _validate_fields(table, values, allowed):
    unexpected = sorted(values.keys() - set(allowed))
    if unexpected:
        raise HTTPException(422, f"These fields are read-only: {', '.join(unexpected)}.")
    return {key: _new_value(table.c[key], value) for key, value in values.items()}


def get_record(db, name, record_key):
    spec, table = _master(db, name)
    row = _public_record(name, _record(db, table, spec, record_key)[1])
    if name == ADMIN_MASTER:
        return present_accounts(db, [row])[0]
    return lock_system_status_fields(db, name, [row])[0]


def _apply_parent(db, name, values):
    if name not in GEOGRAPHY_PARENTS:
        return
    parent, key, ancestors = GEOGRAPHY_PARENTS[name]
    if key not in values:
        return
    _, table = _master(db, parent)
    row = db.execute(
        select(table).where(table.c[key] == values[key], table.c.is_active).with_for_update(read=True)
    ).mappings().one_or_none()
    if row is None:
        raise HTTPException(422, f"Select an active {key.replace('_lgd_code', '').replace('_', ' ')}.")
    values.update({ancestor: row[ancestor] for ancestor in ancestors})


def _check_codes(db, name, values):
    code = values.get("sector_code")
    if "role_code" in values:
        role_code = values["role_code"]
        if role_code in SYSTEM_ROLES or not re.fullmatch(r"[A-Z][A-Z0-9_]*", role_code):
            raise HTTPException(422, "Enter a custom role code using uppercase letters, numbers and underscores.")
    if name == "sector_master" and code is not None and (
        code in SYSTEM_SECTORS or code == "all" or not re.fullmatch(r"[a-z][a-z0-9_]*", code)
    ):
        raise HTTPException(422, "Enter a custom sector code using lowercase letters, numbers and underscores.")

    tags = set(values.get("applicable_sectors", ())) - {"all"}
    if tags:
        sectors = _master(db, "sector_master")[1].c.sector_code
        existing = db.scalars(select(sectors).where(sectors.in_(tags)).order_by(sectors).with_for_update(read=True, key_share=True))
        if tags != set(existing):
            raise HTTPException(422, "Choose an existing sector.")


def _check_institution_option(name, values):
    if name == "cohv_institution_type_master" and values.get("is_other") and values.get("option_name") != "Other":
        raise HTTPException(422, 'Use "Other" as the option name when Is other is set to Yes.')


def create_record(db, name, data, admin_id):
    spec, table = _master(db, name)
    allowed = (*spec.editable, *spec.create_fields)
    values = _validate_fields(table, data, allowed)
    missing = [key.replace("_", " ") for key in allowed if key not in values and not table.c[key].nullable and table.c[key].server_default is None]
    if missing:
        raise HTTPException(422, f"Required fields: {', '.join(missing)}.")
    _apply_parent(db, name, values)
    _check_codes(db, name, values)
    _check_institution_option(name, values)
    with _write(db):
        created = dict(db.execute(insert(table).values(**values).returning(table)).mappings().one())
        _audit(db, name, created[spec.key], "CREATE", {}, created, admin_id, created["updated_at"])
    return lock_system_status_fields(db, name, [created])[0]


def update_record(db, name, record_key, expected_updated_at, changes, admin_id):
    spec, table = _master(db, name)
    values = _validate_fields(table, changes, spec.update_fields)
    where_key, row = _record(db, table, spec, record_key, lock=True)
    _check_version(row, expected_updated_at)

    new_values = {field: value for field, value in values.items() if row[field] != value}
    if not new_values:
        return lock_system_status_fields(db, name, [dict(row)])[0]

    check_update(db, name, row[spec.key], row, new_values)
    _apply_parent(db, name, new_values)
    _check_codes(db, name, new_values)
    _check_institution_option(name, dict(row) | new_values)

    with _write(db):
        updated = db.execute(
            update(table).where(where_key).values(**new_values).returning(table)
        ).mappings().one()
        old_values = {field: row[field] for field in new_values}
        _audit(db, name, row[spec.key], "UPDATE", old_values, new_values, admin_id, updated["updated_at"])
    return lock_system_status_fields(db, name, [dict(updated)])[0]


def delete_record(db, name, record_key, expected_updated_at, admin_id):
    spec, table = _master(db, name)
    where_key, row = _record(db, table, spec, record_key, lock=True)
    _check_version(row, expected_updated_at)
    check_delete(db, name, row[spec.key], row)
    if name == ADMIN_MASTER and row[spec.key] == admin_id:
        raise HTTPException(409, "You cannot delete your own signed-in account.")
    with _write(db, deleting=True):
        db.execute(delete(table).where(where_key))
        _audit(db, name, row[spec.key], "DELETE", dict(row), {}, admin_id)

"""Account role choices follow the active Roles master, excluding Super Admin."""
from unittest.mock import Mock

import pytest
from fastapi import HTTPException
from sqlalchemy import Column, Integer, MetaData, Table, column, table

from app.master_module.accounts import _check_scope
from app.master_module.catalog import ADMIN_MASTER
from app.master_module.repository import _form_field_by_name


@pytest.mark.parametrize('creating', [True, False])
def test_account_choices_include_new_roles_and_exclude_super_admin(creating):
    account_table = Table(ADMIN_MASTER, MetaData(), Column('role_id', Integer, nullable=False))
    choices = [
        {'value': index, 'label': code, 'role_code': code}
        for index, code in enumerate(['COHV', 'SUPERVISOR', 'STATE_ADMIN', 'DISTRICT_ADMIN', 'NOHM_ADMIN', 'CUSTOM_ROLE', 'SUPER_ADMIN'], 1)
    ]
    reference_fields = {'role_id': {'choices': choices, 'label': 'Role', 'depends_on': []}}
    field = _form_field_by_name(ADMIN_MASTER, account_table, 'role_id', reference_fields, creating=creating)
    assert [choice['role_code'] for choice in field['choices']] == [choice['role_code'] for choice in choices[:-1]]
    assert reference_fields['role_id']['choices'] == choices


@pytest.fixture
def role_db(monkeypatch):
    roles = table('role_master', column('role_id'), column('role_code'), column('is_active'))
    monkeypatch.setattr('app.master_module.accounts.reflect_table', lambda *args: roles)
    return Mock()


@pytest.mark.parametrize('role_code', ['CUSTOM_ROLE', 'NEW_DEPARTMENT', 'COHV', 'SUPERVISOR', 'NOHM_ADMIN'])
def test_new_active_roles_can_be_assigned_without_geographic_mapping(role_db, role_code):
    role_db.scalar.return_value = role_code
    assert _check_scope(role_db, {'role_id': 21, 'email': 'custom-user'}) == role_code


def test_inactive_or_missing_role_is_rejected(role_db):
    role_db.scalar.return_value = None
    with pytest.raises(HTTPException) as error:
        _check_scope(role_db, {'role_id': 21, 'email': 'custom-user'})
    assert error.value.status_code == 422


def test_super_admin_cannot_be_assigned_but_existing_role_can_be_kept(role_db):
    role_db.scalar.return_value = 'SUPER_ADMIN'
    account = {'role_id': 5, 'email': 'admin@example.org'}
    with pytest.raises(HTTPException) as error:
        _check_scope(role_db, account)
    assert error.value.status_code == 422
    assert _check_scope(role_db, account, allow_super_admin=True) == 'SUPER_ADMIN'


@pytest.mark.parametrize('role_code, mapping', [
    ('STATE_ADMIN', {}), ('DISTRICT_ADMIN', {}),
    ('CUSTOM_ROLE', {'state_lgd_code': 10}), ('CUSTOM_ROLE', {'district_lgd_code': 100}),
])
def test_role_specific_geographic_rules_are_preserved(role_db, role_code, mapping):
    role_db.scalar.return_value = role_code
    with pytest.raises(HTTPException) as error:
        _check_scope(role_db, {'role_id': 21, 'email': 'custom-user', **mapping})
    assert error.value.status_code == 422

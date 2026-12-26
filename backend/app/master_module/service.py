"""Master use-case dispatch, independent from the HTTP router and storage helpers."""
from dataclasses import dataclass
from types import MappingProxyType
from typing import Any, Callable, Mapping

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.master_module import accounts, participants, repository
from app.master_module.catalog import ADMIN_MASTER, SUPERVISOR_MASTER, VOLUNTEER_MASTER


@dataclass(frozen=True)
class MasterHandler:
    create: Callable[..., dict[str, Any]]
    update: Callable[..., dict[str, Any]]


DEFAULT_HANDLERS = MappingProxyType({
    ADMIN_MASTER: MasterHandler(accounts.create_account, accounts.update_account),
    SUPERVISOR_MASTER: MasterHandler(participants.create_supervisor, participants.update_supervisor),
    VOLUNTEER_MASTER: MasterHandler(participants.create_volunteer, participants.update_volunteer),
})


class MasterService:
    def __init__(self, db: Session, *, store=repository, handlers: Mapping[str, MasterHandler] | None = None):
        self.db = db
        self.store = store
        self.handlers = DEFAULT_HANDLERS if handlers is None else handlers

    def catalog(self):
        return self.store.get_catalog(self.db)

    def describe(self, name):
        return self.store.get_catalog(self.db, selected=name)[0]

    def list(self, name, query, filters, page, page_size):
        return self.store.list_records(self.db, name, query, filters, page, page_size)

    def get(self, name, key):
        return self.store.get_record(self.db, name, key)

    def create(self, name, values, admin_id):
        handler = self.handlers.get(name)
        if handler:
            return handler.create(self.db, values, admin_id)
        return self.store.create_record(self.db, name, values, admin_id)

    def update(self, name, key, expected_updated_at, changes, admin_id):
        handler = self.handlers.get(name)
        if handler:
            return handler.update(self.db, key, expected_updated_at, changes, admin_id)
        return self.store.update_record(self.db, name, key, expected_updated_at, changes, admin_id)

    def delete(self, name, key, expected_updated_at, admin_id):
        return self.store.delete_record(self.db, name, key, expected_updated_at, admin_id)


def get_master_service(db: Session = Depends(get_db)) -> MasterService:
    return MasterService(db)

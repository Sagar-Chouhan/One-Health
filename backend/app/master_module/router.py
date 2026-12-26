from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute
from fastapi.security import HTTPAuthorizationCredentials
from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, JsonValue
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.master_module.service import MasterService, get_master_service
from app.master_module.auth import Admin, SESSION_SECONDS, admin_bearer, current_admin, sign_in, sign_out
from app.master_module.catalog import MASTERS
from app.master_module.labels import geography_labels

class MasterRoute(APIRoute):
    def get_route_handler(self):
        handler = super().get_route_handler()

        async def checked(request):
            try:
                return await handler(request)
            except RequestValidationError as exc:
                errors = [{key: error[key] for key in ("loc", "msg", "type")} for error in exc.errors()]
                raise HTTPException(422, errors) from None

        return checked


router = APIRouter(prefix="/api/masters", tags=["Master data"], route_class=MasterRoute)
labels_router = APIRouter()
Database = Annotated[Session, Depends(get_db)]
Actor = Annotated[Admin, Depends(current_admin)]
Service = Annotated[MasterService, Depends(get_master_service)]
AUTH_ERRORS = {401: {"description": "Sign-in required"}, 403: {"description": "Super Admin role required"}}


class Credentials(BaseModel):
    email: str = Field(min_length=1, max_length=254)
    password: str = Field(min_length=1, max_length=256, repr=False)


class AdminSession(BaseModel):
    email: str
    account_name: str
    role_id: int
    role_code: str
    role_name: str


class SignInResult(BaseModel):
    admin: AdminSession
    access_token: str
    expires_in: int


class FieldDescription(BaseModel):
    name: str
    label: str | None = None
    type: str
    required: bool
    max_length: int | None
    minimum: int | None = None
    maximum: int | None = None
    choices: list[str | dict[str, JsonValue]] = Field(default_factory=list)
    depends_on: list[str] = Field(default_factory=list)


class MasterDescription(BaseModel):
    name: str
    label: str
    key: str
    columns: list[str]
    column_labels: dict[str, str] = Field(default_factory=dict)
    fields: list[FieldDescription]
    create_fields: list[FieldDescription]
    filters: list[FieldDescription]


class MasterPage(BaseModel):
    records: list[dict[str, Any]]
    total: int
    page: int
    page_size: int


class MasterEdit(BaseModel):
    model_config = ConfigDict(extra="forbid")

    expected_updated_at: AwareDatetime
    changes: dict[str, JsonValue] = Field(min_length=1, max_length=30)


class MasterCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    values: dict[str, JsonValue] = Field(min_length=1, max_length=30)


@labels_router.get("/api/master-geography-labels", tags=["Locations"])
def boundary_labels(db: Database, response: Response):
    """Return public place labels used to match renamed locations to map boundaries."""
    response.headers["Cache-Control"] = "no-store"
    return geography_labels(db)


def _session(admin):
    return AdminSession(
        email=admin.email, account_name=admin.account_name,
        role_id=admin.role_id, role_code=admin.role_code, role_name=admin.role_name,
    )


@router.post("/session", response_model=SignInResult, responses=AUTH_ERRORS)
def login(body: Credentials, response: Response, db: Database):
    admin, token = sign_in(db, body.email, body.password)
    response.headers["Cache-Control"] = "no-store"
    return {"admin": _session(admin), "access_token": token, "expires_in": SESSION_SECONDS}


@router.get("/session", response_model=AdminSession, responses=AUTH_ERRORS)
def session(response: Response, admin: Actor):
    response.headers["Cache-Control"] = "no-store"
    return _session(admin)


@router.post("/session/logout", status_code=204, responses=AUTH_ERRORS)
def logout(admin: Actor, db: Database, credentials: Annotated[HTTPAuthorizationCredentials, Depends(admin_bearer)]):
    sign_out(db, credentials, admin)


@router.get("", response_model=list[MasterDescription], responses=AUTH_ERRORS)
def catalog(response: Response, service: Service, admin: Actor):
    response.headers["Cache-Control"] = "no-store"
    return service.catalog()


class MasterMenuItem(BaseModel):
    name: str
    label: str


class MasterWorkspace(BaseModel):
    admin: AdminSession
    catalog: list[MasterMenuItem]
    selected: MasterDescription


@router.get("/workspace", response_model=MasterWorkspace, responses=AUTH_ERRORS)
def workspace(response: Response, service: Service, admin: Actor, table: str = ""):
    response.headers["Cache-Control"] = "no-store"
    selected = table if table in MASTERS else next(iter(MASTERS))
    return {
        "admin": _session(admin),
        "catalog": [{"name": name, "label": spec.label} for name, spec in MASTERS.items()],
        "selected": service.describe(selected),
    }


@router.get("/{master}", response_model=MasterPage, responses=AUTH_ERRORS | {404: {"description": "Unknown master"}})
def records(
    master: str,
    response: Response,
    service: Service,
    admin: Actor,
    q: Annotated[str, Query(max_length=160)] = "",
    page: Annotated[int, Query(ge=1, le=1_000_000)] = 1,
    page_size: Annotated[int, Query(ge=1, le=100)] = 25,
    filters: Annotated[list[str] | None, Query(description="Repeat as filters=column:value for catalog filters.")] = None,
):
    values = {}
    for item in filters or []:
        field, separator, value = item.partition(":")
        value = value.strip()
        if not separator or not field or not value or field in values or len(value) > 160 or "\x00" in value:
            raise HTTPException(422, "Provide each filter once as column:value.")
        values[field] = value
    if "\x00" in q:
        raise HTTPException(422, "Enter valid search text.")
    response.headers["Cache-Control"] = "no-store"
    return service.list(master, q.strip(), values, page, page_size)


def _check_key(record_key):
    if len(record_key) > 160 or "\x00" in record_key:
        raise HTTPException(422, "Invalid master record key.")


@router.post("/{master}", status_code=201, response_model=dict[str, Any], responses=AUTH_ERRORS)
def create(master: str, body: MasterCreate, service: Service, admin: Actor):
    return service.create(master, body.values, admin.admin_id)


@router.get("/{master}/{record_key}", response_model=dict[str, Any], responses=AUTH_ERRORS)
def record(master: str, record_key: str, response: Response, service: Service, admin: Actor):
    _check_key(record_key)
    response.headers["Cache-Control"] = "no-store"
    return service.get(master, record_key)


@router.patch(
    "/{master}/{record_key}",
    response_model=dict[str, Any],
    responses=AUTH_ERRORS | {404: {"description": "Unknown master or record"}, 409: {"description": "Stale edit or constraint conflict"}},
)
def edit(master: str, record_key: str, body: MasterEdit, service: Service, admin: Actor):
    _check_key(record_key)
    return service.update(master, record_key, body.expected_updated_at, body.changes, admin.admin_id)


@router.delete("/{master}/{record_key}", status_code=204, responses=AUTH_ERRORS | {409: {"description": "Record changed, is in use or is protected"}})
def remove(master: str, record_key: str, expected_updated_at: AwareDatetime, service: Service, admin: Actor):
    _check_key(record_key)
    service.delete(master, record_key, expected_updated_at, admin.admin_id)

"""State authentication HTTP adapters; account scope is never supplied by clients."""
from fastapi import APIRouter, Depends, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator

from app.auth.state_service import StateAuthService, get_state_auth_service
from app.state_module.schemas import StateProfile

router = APIRouter(prefix='/api/auth/state', tags=['State Authentication'])
state_bearer = HTTPBearer(auto_error=False, scheme_name='StateNodalBearer')


class StateLoginRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')

    username: str = Field(min_length=1, max_length=254, validation_alias=AliasChoices('username', 'email'))
    password: str = Field(min_length=1, max_length=256, repr=False)

    @field_validator('username')
    @classmethod
    def normalize_username(cls, value):
        value = value.strip().lower()
        if not value:
            raise ValueError('Enter your account email.')
        return value


class StateLoginResponse(BaseModel):
    access_token: str
    token_type: str = 'bearer'
    expires_in: int
    state: StateProfile


def get_current_state(
    credentials: HTTPAuthorizationCredentials | None = Depends(state_bearer),
    service: StateAuthService = Depends(get_state_auth_service),
) -> StateProfile:
    return service.authenticate(credentials.credentials if credentials else None)


@router.post('/login', response_model=StateLoginResponse)
def login(data: StateLoginRequest, response: Response, service: StateAuthService = Depends(get_state_auth_service)):
    result = service.login(data.username, data.password)
    response.headers['Cache-Control'] = 'no-store'
    return result


@router.post('/logout', status_code=204)
def logout(
    state: StateProfile = Depends(get_current_state),
    credentials: HTTPAuthorizationCredentials = Depends(state_bearer),
    service: StateAuthService = Depends(get_state_auth_service),
):
    service.logout(state.admin_id, credentials.credentials)

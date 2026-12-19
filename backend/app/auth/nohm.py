from fastapi import APIRouter, Depends, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel

from app.auth.state import StateLoginRequest
from app.auth.nohm_service import NohmAuthService, get_nohm_auth_service
from app.nohm_module.schemas import NohmProfile

router = APIRouter(prefix='/api/auth/nohm', tags=['NOHM Authentication'])
nohm_bearer = HTTPBearer(auto_error=False, scheme_name='NohmBearer')


class NohmLoginResponse(BaseModel):
    access_token: str
    token_type: str = 'bearer'
    expires_in: int
    nohm: NohmProfile


def get_current_nohm(
    credentials: HTTPAuthorizationCredentials | None = Depends(nohm_bearer),
    service: NohmAuthService = Depends(get_nohm_auth_service),
) -> NohmProfile:
    return service.authenticate(credentials.credentials if credentials else None)


@router.post('/login', response_model=NohmLoginResponse)
def login(data: StateLoginRequest, response: Response, service: NohmAuthService = Depends(get_nohm_auth_service)):
    response.headers['Cache-Control'] = 'no-store'
    return service.login(data.username, data.password)


@router.post('/logout', status_code=204)
def logout(
    nohm: NohmProfile = Depends(get_current_nohm),
    credentials: HTTPAuthorizationCredentials = Depends(nohm_bearer),
    service: NohmAuthService = Depends(get_nohm_auth_service),
):
    service.logout(nohm.admin_id, credentials.credentials)

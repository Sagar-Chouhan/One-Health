"""District authentication HTTP adapters; credentials remain in master_admin_account."""
from fastapi import APIRouter, Depends, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator
from app.auth.district_service import DistrictAuthService, get_district_auth_service
from app.district_module.schemas import DistrictProfile

router = APIRouter(prefix='/api/auth/district', tags=['District Authentication'])
district_bearer = HTTPBearer(auto_error=False, scheme_name='DistrictNodalBearer')

class DistrictLoginRequest(BaseModel):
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


class DistrictLoginResponse(BaseModel):
    access_token: str
    token_type: str = 'bearer'
    expires_in: int
    district: DistrictProfile



def get_current_district(
    credentials: HTTPAuthorizationCredentials | None = Depends(district_bearer),
    service: DistrictAuthService = Depends(get_district_auth_service),
) -> DistrictProfile:
    return service.authenticate(credentials.credentials if credentials else None)


@router.post('/login', response_model=DistrictLoginResponse)
def login(data: DistrictLoginRequest, response: Response, service: DistrictAuthService = Depends(get_district_auth_service)):
    """Use the account email as username. Store passwords with app.core.security.hash_pin.

    The account must have the active DISTRICT_ADMIN role and a district_lgd_code.
    District scope is never accepted in the login request.
    """
    result = service.login(data.username, data.password)
    response.headers['Cache-Control'] = 'no-store'
    return result


@router.post('/logout', status_code=204)
def logout(
    district: DistrictProfile = Depends(get_current_district),
    credentials: HTTPAuthorizationCredentials = Depends(district_bearer),
    service: DistrictAuthService = Depends(get_district_auth_service),
):
    service.logout(district.admin_id, credentials.credentials)

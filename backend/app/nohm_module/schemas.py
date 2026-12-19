from typing import Literal

from pydantic import BaseModel, ConfigDict


class NohmProfile(BaseModel):
    model_config = ConfigDict(frozen=True)

    admin_id: int
    account_name: str
    email: str
    role_id: int
    role_code: Literal['NOHM_ADMIN'] = 'NOHM_ADMIN'
    state_lgd_code: int | None = None
    state_name: str = 'All states / UTs'
    district_lgd_code: int | None = None
    district_name: str | None = None

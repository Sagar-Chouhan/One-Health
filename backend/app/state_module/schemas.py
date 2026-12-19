from typing import Literal

from pydantic import BaseModel, ConfigDict


class StateProfile(BaseModel):
    model_config = ConfigDict(frozen=True)

    admin_id: int
    account_name: str
    email: str
    role_id: int
    role_code: Literal['STATE_ADMIN'] = 'STATE_ADMIN'
    state_lgd_code: int
    state_name: str

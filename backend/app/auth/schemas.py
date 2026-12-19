import re

from typing import Any
from pydantic import BaseModel, ConfigDict, Field, model_validator


class LoginRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")

    login: str = Field(
        default="",
        max_length=50,
        description="Volunteer ID (e.g. COHV-26-0001) or 10-digit mobile number.",
    )
    identifier: str | None = None
    pin: str = Field(description="The 4-6 digit PIN set at registration, or the Master Key when use_master_key is true.")
    password: str | None = None
    device_id: str | None = Field(default=None, max_length=50)
    use_master_key: bool = Field(default=False)

    @model_validator(mode="before")
    @classmethod
    def normalize_login_payload(cls, values):
        if isinstance(values, dict):
            cleaned = dict(values)
            if not cleaned.get("login"):
                for alt in ("identifier", "mobile_no", "mobile", "phone", "username", "volunteer_code"):
                    if cleaned.get(alt):
                        cleaned["login"] = str(cleaned[alt]).strip()
                        break
            if not cleaned.get("pin"):
                for alt_p in ("password", "passcode", "code"):
                    if cleaned.get(alt_p):
                        cleaned["pin"] = str(cleaned[alt_p]).strip()
                        break
            return cleaned
        return values

    @model_validator(mode="after")
    def validate_pin_format(self) -> "LoginRequest":
        # Skip digit-only enforcement when Master Key mode is active –
        # the master key is an arbitrary string, not a 4-6 digit PIN.
        if not self.use_master_key:
            if not re.fullmatch(r"[0-9]{4,6}", self.pin):
                raise ValueError("PIN must be 4 to 6 digits.")
        return self


class VolunteerProfile(BaseModel):
    """What the app needs after sign-in: the dashboard header and the
    volunteer's own scope."""

    model_config = ConfigDict(extra="allow")

    volunteer_id: int
    volunteer_code: str
    volunteer_name: str
    mobile_no: str
    email: str
    department_id: int | None = None
    department_name: str | None = None
    cohv_type: str | None = None
    status: str
    photo_path: str | None = None

    state_lgd_code: int | None = None
    state_name: str | None = None
    district_lgd_code: int | None = None
    district_name: str | None = None
    block_lgd_code: int | None = None
    block_name: str | None = None
    gram_panchayat_lgd_code: int | None = None
    gram_panchayat_name: str | None = None
    village_lgd_code: int | None = None
    village_name: str | None = None

    supervisor_id: int | None = None
    supervisor_name: str | None = None


class LoginResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    success: bool = True
    message: str = "Login successful"
    access_token: str
    token: str | None = None
    token_type: str = "bearer"
    expires_in: int = Field(description="Seconds until the token expires.")
    volunteer: VolunteerProfile | dict[str, Any]


class LogoutResponse(BaseModel):
    message: str


class SendOtpRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")

    email: str = Field(max_length=255, description="E-mail the OTP will be sent to.")
    purpose: str = Field(default="REGISTRATION", description="REGISTRATION or FORGOT_PIN.")

    @model_validator(mode="before")
    @classmethod
    def pick_email(cls, values):
        if isinstance(values, dict) and not values.get("email"):
            for alt in ("mail", "email_id", "emailId", "e_mail"):
                if values.get(alt):
                    values["email"] = values[alt]
                    break
        return values


class VerifyOtpRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")

    email: str = Field(max_length=255)
    otp: str = Field(max_length=12, description="The OTP sent by e-mail (or the master OTP).")
    purpose: str = Field(default="REGISTRATION")

    @model_validator(mode="before")
    @classmethod
    def pick_fields(cls, values):
        if isinstance(values, dict):
            if not values.get("email"):
                for alt in ("mail", "email_id", "emailId"):
                    if values.get(alt):
                        values["email"] = values[alt]
                        break
            if not values.get("otp"):
                for alt in ("code", "otp_code", "one_time_password"):
                    if values.get(alt):
                        values["otp"] = str(values[alt])
                        break
        return values


class ForgotPinRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")

    login: str = Field(default="", max_length=255,
                       description="E-mail, Volunteer ID (COHV-...) or mobile number.")

    @model_validator(mode="before")
    @classmethod
    def pick_login(cls, values):
        if isinstance(values, dict) and not values.get("login"):
            for alt in ("email", "identifier", "mobile_no", "mobile", "volunteer_code", "username"):
                if values.get(alt):
                    values["login"] = str(values[alt]).strip()
                    break
        return values


class ResetPinRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")

    email: str = Field(max_length=255)
    token: str = Field(max_length=200, description="Token from the e-mailed reset link.")
    new_pin: str = Field(description="The new 4-6 digit PIN.")
    confirm_pin: str | None = Field(default=None, description="Must match new_pin.")

    @model_validator(mode="before")
    @classmethod
    def pick_fields(cls, values):
        if isinstance(values, dict):
            aliases = {
                "new_pin": ("new_pin", "newPin", "new_password", "pin"),
                "confirm_pin": ("confirm_pin", "confirmPin", "confirm_password", "confirm"),
                "email": ("email", "mail", "email_id"),
                "token": ("token", "reset_token", "t"),
            }
            for target, keys in aliases.items():
                if not values.get(target):
                    for k in keys:
                        if values.get(k):
                            values[target] = str(values[k]).strip()
                            break
        return values

    @model_validator(mode="after")
    def validate_match(self):
        if self.confirm_pin is not None and self.new_pin != self.confirm_pin:
            raise ValueError("New PIN and confirm PIN do not match.")
        if not re.fullmatch(r"[0-9]{4,6}", self.new_pin or ""):
            raise ValueError("New PIN must be 4 to 6 digits.")
        return self


class SimpleMessageResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    success: bool = True
    message: str


class VerifyOtpResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    success: bool = True
    verified: bool = True
    message: str = "OTP verified."

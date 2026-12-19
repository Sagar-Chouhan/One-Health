from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.auth import otp, repository, service
from app.auth.dependencies import get_current_claims, get_current_volunteer_id
from app.auth.schemas import (
    ForgotPinRequest,
    LoginRequest,
    LoginResponse,
    LogoutResponse,
    ResetPinRequest,
    SendOtpRequest,
    SimpleMessageResponse,
    VerifyOtpRequest,
    VerifyOtpResponse,
    VolunteerProfile,
)

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"],
)


@router.post("/login", response_model=LoginResponse)
def login(
    data: LoginRequest,
    request: Request,
    db: Session = Depends(get_db),
):
    """Sign in with Volunteer ID or mobile number and PIN. Only approved
    (ACTIVE) volunteers receive a token; send it as
    `Authorization: Bearer <access_token>`."""
    return service.login(
        db,
        data,
        ip_address=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent"),
    )


@router.post("/logout", response_model=LogoutResponse)
def logout(
    claims: dict = Depends(get_current_claims),
    db: Session = Depends(get_db),
):
    """Sign out: the token used for this request is revoked and will no longer
    be accepted. Send it as `Authorization: Bearer <access_token>`."""
    return service.logout(db, claims)


@router.post("/send-otp", response_model=SimpleMessageResponse)
def send_otp(data: SendOtpRequest, db: Session = Depends(get_db)):
    """Send a 6-digit OTP to the given e-mail (valid for a few minutes). Used in
    the COHV registration flow. Works even before the volunteer exists."""
    return otp.send_otp(db, email=data.email, purpose=data.purpose)


@router.post("/verify-otp", response_model=VerifyOtpResponse)
def verify_otp(data: VerifyOtpRequest, db: Session = Depends(get_db)):
    """Verify an OTP previously e-mailed to the address. The configured
    MASTER_OTP always verifies (break-glass / testing)."""
    return otp.verify_otp(db, email=data.email, otp=data.otp, purpose=data.purpose)


@router.post("/forgot-pin", response_model=SimpleMessageResponse)
def forgot_pin(data: ForgotPinRequest, db: Session = Depends(get_db)):
    """Reset the volunteer's login PIN and e-mail the new PIN to the address on
    their profile. Accepts e-mail, Volunteer ID or mobile number."""
    return otp.forgot_pin(db, login=data.login)


@router.post("/request-pin-reset", response_model=SimpleMessageResponse)
def request_pin_reset(data: ForgotPinRequest, db: Session = Depends(get_db)):
    """'Forgot password': e-mail a reset LINK (to the frontend reset page) to the
    volunteer. Accepts e-mail, Volunteer ID or mobile number."""
    return otp.request_pin_reset(db, login=data.login)


@router.post("/reset-pin", response_model=SimpleMessageResponse)
def reset_pin(data: ResetPinRequest, db: Session = Depends(get_db)):
    """Finish the reset from the e-mailed link: verifies the link token, then
    sets the new PIN. The old PIN is not required."""
    return otp.reset_pin(db, email=data.email, token=data.token, new_pin=data.new_pin)


@router.get("/me", response_model=VolunteerProfile)
def me(
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """The signed-in volunteer's profile. Also a quick way to check a token."""
    return repository.get_profile(db, volunteer_id)

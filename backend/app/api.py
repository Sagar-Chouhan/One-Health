"""Composition root for feature HTTP routers; features do not import the application."""
from app.master_module.router import labels_router, router as master_router
from app.master_module.shared import router as shared_master_router
from app.cohv_module.referrals.router import router as referrals_router
from app.auth.router import router as auth_router
from app.auth.district import router as district_auth_router
from app.auth.state import router as state_auth_router
from app.auth.nohm import router as nohm_auth_router
from app.auth.unified import router as unified_auth_router
from app.nohm_module.router import router as nohm_router
from app.district_module.router import router as district_router
from app.state_module.router import router as state_router
from app.cohv_module.awareness.router import router as awareness_router
from app.cohv_module.events.router import router as events_router
from app.cohv_module.supervisors.router import router as supervisors_router
from app.cohv_module.sample_support.router import router as sample_support_router
from app.cohv_module.success_stories.router import router as success_stories_router
from app.cohv_module.volunteers.router import router as volunteers_router, singular_router as singular_volunteers_router
from app.cohv_module.capacity_building.router import router as capacity_building_router
from app.common.attachment_routes import router as attachments_router


def include_api_routers(app):
    app.include_router(auth_router)
    app.include_router(unified_auth_router)
    app.include_router(district_auth_router)
    app.include_router(district_router)
    app.include_router(state_auth_router)
    app.include_router(state_router)
    app.include_router(nohm_auth_router)
    app.include_router(nohm_router)
    app.include_router(master_router)
    app.include_router(labels_router)
    app.include_router(shared_master_router)
    app.include_router(supervisors_router)
    app.include_router(volunteers_router)
    app.include_router(singular_volunteers_router)
    app.include_router(events_router)
    app.include_router(referrals_router)
    app.include_router(awareness_router)
    app.include_router(sample_support_router)
    app.include_router(success_stories_router)
    app.include_router(capacity_building_router)
    app.include_router(attachments_router)

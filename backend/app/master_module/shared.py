"""Shared master-data router registered once by the application."""
from fastapi import APIRouter
from app.master_module.departments.router import router as departments_router
from app.master_module.locations.router import router as locations_router
from app.master_module.lookups.router import router as lookups_router

router = APIRouter()
router.include_router(departments_router)
router.include_router(locations_router)
router.include_router(lookups_router)

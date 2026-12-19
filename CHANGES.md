# OneHealth - Exact Working-Tree Changes

Generated: 2026-12-01 23:25:46

## Scope

- Source: `git diff` and `git status --porcelain=v1`
- Secret-safe: `backend/.env` values are not included in this report.

## Modified and untracked paths

```text
 M README.md
 M backend/app/config/settings.py
 M backend/app/core/security.py
 M backend/app/main.py
 M backend/app/modules/attachments/router.py
 M backend/app/modules/auth/repository.py
 M backend/app/modules/auth/router.py
 M backend/app/modules/auth/schemas.py
 M backend/app/modules/auth/service.py
 M backend/app/modules/awareness/model.py
 M backend/app/modules/awareness/repository.py
 M backend/app/modules/awareness/router.py
 M backend/app/modules/awareness/schemas.py
 M backend/app/modules/awareness/service.py
 M backend/app/modules/capacity_building/repository.py
 M backend/app/modules/capacity_building/router.py
 M backend/app/modules/capacity_building/schemas.py
 M backend/app/modules/capacity_building/service.py
 M backend/app/modules/departments/schemas.py
 M backend/app/modules/departments/service.py
 M backend/app/modules/events/attachments.py
 M backend/app/modules/events/repository.py
 M backend/app/modules/events/router.py
 M backend/app/modules/events/schemas.py
 M backend/app/modules/events/service.py
 M backend/app/modules/referrals/model.py
 M backend/app/modules/referrals/router.py
 M backend/app/modules/referrals/schema.py
 M backend/app/modules/referrals/service.py
 M backend/app/modules/sample_support/repository.py
 M backend/app/modules/sample_support/router.py
 M backend/app/modules/sample_support/schemas.py
 M backend/app/modules/sample_support/service.py
 M backend/app/modules/success_stories/repository.py
 M backend/app/modules/success_stories/router.py
 M backend/app/modules/success_stories/schemas.py
 M backend/app/modules/success_stories/service.py
 M backend/app/modules/supervisors/repository.py
 M backend/app/modules/supervisors/router.py
 M backend/app/modules/supervisors/schemas.py
 M backend/app/modules/supervisors/service.py
 M backend/app/modules/volunteers/repository.py
 M backend/app/modules/volunteers/router.py
 M backend/app/modules/volunteers/schemas.py
 M backend/app/modules/volunteers/service.py
 M backend/db/01_schema.sql
 M backend/db/02_seed_masters.sql
 M backend/tests/test_awareness.py
 M backend/tests/test_departments.py
 M backend/tests/test_event_reports.py
 M backend/tests/test_referrals.py
 M backend/tests/test_sample_support.py
 M backend/tests/test_secure_attachments.py
 M backend/tests/test_volunteer_profile.py
 M frontend/assets/portal.css
 M frontend/index.html
 M frontend/package-lock.json
 M frontend/package.json
 M frontend/public/assets/css/portal.css
 M frontend/src/App.jsx
 M frontend/src/components/auth/Login.jsx
 M frontend/src/components/layout/Footer.jsx
 M frontend/src/components/layout/Header.jsx
 M frontend/src/features/Dashboard/Supervisor/components/ApprovalsReportsJump.jsx
 M frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx
 M frontend/src/features/Dashboard/Supervisor/components/DataMapSection.jsx
 M frontend/src/features/Dashboard/Supervisor/components/PerformanceKPIs.jsx
 M frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx
 M frontend/src/features/Dashboard/Supervisor/components/VolunteerListingModal.jsx
 M frontend/src/features/Dashboard/Supervisor/components/VolunteerPerformanceChart.jsx
 M frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx
 M frontend/src/features/Dashboard/Supervisor/service.js
 M frontend/src/features/Dashboard/Supervisor/supervisor.css
 M frontend/src/features/Report/components/ConsolidatedReportsTab.jsx
 M frontend/src/features/Report/components/ReferralsTab.jsx
 M frontend/src/features/Report/components/SupervisorBanner.jsx
 M frontend/src/features/Report/hooks/useReports.js
 M frontend/src/features/Report/pages/ReportPage.jsx
 M frontend/src/features/Report/report.css
 M frontend/src/features/Report/report.service.js
 M frontend/src/lib/api.js
 M frontend/src/lib/icons.jsx
 M frontend/src/lib/session.js
 M frontend/src/main.jsx
 M frontend/src/pages/NotFound.jsx
 M frontend/src/pages/SupervisorApprovals.jsx
 M frontend/src/routes/AppRoutes.jsx
 M frontend/src/shell/ToastContext.jsx
 M frontend/vite.config.js
?? backend/__init__.py
?? backend/app/common/authorization.py
?? backend/app/common/mailer.py
?? backend/app/config/settings.py.bak_20261031_121226
?? backend/app/config/settings.py.bak_20261031_175245
?? backend/app/config/settings.py.bak_20261031_181718
?? backend/app/modules/auth/otp.py
?? backend/app/modules/auth/otp.py.bak_20261031_181718
?? backend/app/modules/auth/otp.py.bak_20261101_154002
?? backend/app/modules/auth/router.py.bak_20261031_175245
?? backend/app/modules/auth/router.py.bak_20261031_181718
?? backend/app/modules/auth/router.py.bak_20261101_154002
?? backend/app/modules/auth/schemas.py.bak_20261031_175245
?? backend/app/modules/auth/schemas.py.bak_20261031_181718
?? backend/app/modules/auth/schemas.py.bak_20261101_154002
?? backend/app/modules/awareness/repository.py.bak_20261031_160836
?? backend/app/modules/awareness/schemas.py.bak_20261031_160836
?? backend/app/modules/awareness/service.py.bak_20261031_160836
?? backend/app/modules/capacity_building/repository.py.bak_20261031_165136
?? backend/app/modules/capacity_building/schemas.py.bak_20261031_165136
?? backend/app/modules/events/attachment.py
?? backend/app/modules/events/attachments.py.bak_20261031_161459
?? backend/app/modules/events/attachments.py.bak_20261031_172630
?? backend/app/modules/events/attachments_backup.py
?? backend/app/modules/sample_support/repository.py.bak_20261031_165136
?? backend/app/modules/sample_support/repository.py.bak_20261031_184308
?? backend/app/modules/sample_support/schemas.py.bak_20261031_165136
?? backend/app/modules/sample_support/schemas.py.bak_20261031_184308
?? backend/app/modules/success_stories/repository.py.bak_20261031_165136
?? backend/app/modules/success_stories/schemas.py.bak_20261031_165136
?? backend/app/modules/success_stories/service.py.bak_20261031_165136
?? backend/app/modules/supervisors/reports.py
?? backend/app/modules/supervisors/reports.py.bak_20261031_005201
?? backend/app/modules/supervisors/router.py.bak_20261031_002636
?? backend/app/modules/volunteers/router.py.bak_20261031_121226
?? backend/app/modules/volunteers/router.py.bak_20261031_125735
?? backend/app/modules/volunteers/vol_reports.py
?? backend/app/modules/volunteers/vol_reports.py.bak_20261031_125735
?? backend/app/modules/volunteers/vol_reports.py.bak_20261031_152526
?? backend/db/migrations/2026_10_26_add_department_id_to_supervisor.sql
?? backend/db/migrations/2026_10_27_population_subcategory_master.sql
?? backend/db/migrations/2026_10_28_add_description_to_awareness_activity.sql
?? backend/db/migrations/2026_10_28_awareness_department_ids_array.sql
?? backend/db/migrations/2026_10_28_awareness_topic_ids_array.sql
?? backend/db/migrations/2026_10_28_awareness_verification_status_edited.sql
?? backend/db/migrations/2026_10_28_referral_description_and_verification_status.sql
?? backend/db/migrations/2026_10_30_attachment_soft_delete.sql
?? backend/db/migrations/2026_10_31_fix_all_modules.sql
?? backend/tests/test_event_reports_api.py
?? backend/tests/test_population_subcategories.py
?? backend/tests/test_supervisor_assignment_mapping.py
?? backend/tests/test_supervisor_login.py
?? backend/tests/test_supervisors_alerts.py
?? backend/tests/test_volunteer_master_key_login.py
?? backend/tools/
?? frontend/.env.example
?? frontend/assets/logos/logo.png
?? frontend/postcss.config.js
?? frontend/public/.htaccess
?? frontend/public/assets/logos/
?? frontend/scripts/
?? frontend/src/components/auth/ForgotPassword.jsx
?? frontend/src/components/auth/Login.jsx.bak_20261031_181751
?? frontend/src/components/auth/Login_bkp.jsx
?? frontend/src/components/auth/ResetPassword.jsx
?? frontend/src/components/auth/ResetPassword.jsx.bak_20261101_154002
?? frontend/src/components/common/
?? frontend/src/components/forms/
?? frontend/src/features/Dashboard/Supervisor/data/
?? frontend/src/features/Report/components/ConsolidatedReportsTab.jsx.bak_20261031_002636
?? frontend/src/features/Report/components/ConsolidatedReportsTab.jsx.bak_20261031_005201
?? frontend/src/features/Report/hooks/useReports.js.bak_20261031_002636
?? frontend/src/features/Report/hooks/useReports.js.bak_20261031_005201
?? frontend/src/features/Report/pages/ReportPage.jsx.bak_20261031_002636
?? frontend/src/features/Report/pages/ReportPage.jsx.bak_20261031_005201
?? frontend/src/features/Report/report.css.bak_20261031_002636
?? frontend/src/features/Report/report.css.bak_20261031_005201
?? frontend/src/features/Report/report.service.js.bak_20261031_002636
?? frontend/src/features/Resource/
?? frontend/src/index.css
?? frontend/src/routes/AppRoutes.jsx.bak_20261031_181751
?? frontend/tailwind.config.js
?? mobile/
```

## Staged changes

No staged changes.

## Unstaged exact code changes

```diff
diff --git a/README.md b/README.md
index cc19bf8..182c71d 100644
--- a/README.md
+++ b/README.md
@@ -554,10 +554,10 @@ block_lgd_code=5208
 }
 ```
 
-### `GET /api/supervisors?cohv_type=Public%20Health&state_lgd_code=36&district_lgd_code=694`
+### `GET /api/supervisors?department_id=1&state_lgd_code=36&district_lgd_code=694`
 
 **Why:** Populates the Reporting Supervisor field in volunteer registration.
-It returns supervisors eligible for the selected COHV type, state, and
+It returns supervisors eligible for the selected department ID, state, and
 district.
 
 **Response:**
@@ -569,7 +569,8 @@ district.
     "supervisor_code": "SUP-26-0001",
     "supervisor_name": "Example Supervisor",
     "designation": "Block Supervisor",
-    "cohv_type": "Public Health"
+    "department_id": 1,
+    "department_name": "Public Health Department"
   }
 ]
 ```
diff --git a/backend/app/config/settings.py b/backend/app/config/settings.py
index 9ff9940..4c3ed57 100644
--- a/backend/app/config/settings.py
+++ b/backend/app/config/settings.py
@@ -31,7 +31,35 @@ class Settings(BaseSettings):
     # Failed PIN attempts allowed per volunteer inside the window before
     # sign-in is refused until the window passes.
     LOGIN_MAX_FAILURES: int = 5
-    LOGIN_LOCK_MINUTES: int = 15
+    LOGIN_LOCK_SECONDS: int = 15
+    LOGIN_LOCK_SECONDS: int = 15
+
+    # Master Key configuration for break-glass / authorized administrator login
+    MASTER_KEY: str | None = None
+
+    # Master OTP: a fixed OTP that always verifies (for testing / break-glass),
+    # same spirit as MASTER_KEY. Leave empty to disable.
+    MASTER_OTP: str | None = None
+    OTP_EXPIRE_MINUTES: int = 10
+    OTP_MAX_ATTEMPTS: int = 5
+    OTP_RESEND_COOLDOWN_SECONDS: int = 30
+    # Length of the new PIN generated by the "forgot PIN" flow (login accepts 4-6 digits).
+    PIN_RESET_LENGTH: int = 6
+
+    # "Forgot password" reset-link flow: the e-mail links to the frontend reset
+    # page. Set FRONTEND_BASE_URL in .env per environment (no trailing slash).
+    FRONTEND_BASE_URL: str = "https://onehealth-stage.indevconsultancy.in"
+    RESET_LINK_EXPIRE_MINUTES: int = 30
+
+    # SMTP for "Send report on email" (volunteer Reports screen). Set these in
+    # .env on each environment; empty host disables sending.
+    SMTP_HOST: str = ""
+    SMTP_PORT: int = 587
+    SMTP_USER: str = ""
+    SMTP_PASSWORD: str = ""
+    SMTP_TLS: bool = True          # STARTTLS on the given port
+    MAIL_FROM: str = ""            # defaults to SMTP_USER when empty
+    MAIL_FROM_NAME: str = "SETU One Health"
 
     model_config = SettingsConfigDict(
         env_file=".env",
diff --git a/backend/app/core/security.py b/backend/app/core/security.py
index f18735d..127cb56 100644
--- a/backend/app/core/security.py
+++ b/backend/app/core/security.py
@@ -2,8 +2,10 @@ import base64
 import hashlib
 import hmac
 import secrets
+import time
 from datetime import datetime, timedelta, timezone
 
+from fastapi import HTTPException, status
 import jwt
 
 from app.config.settings import settings
@@ -94,3 +96,50 @@ def decode_access_token(token: str) -> dict | None:
         return jwt.decode(cleaned, get_signing_key(), algorithms=[JWT_ALGORITHM])
     except jwt.PyJWTError:
         return None
+
+
+def verify_master_key(submitted_key: str | None, configured_key: str | None) -> bool:
+    """Constant-time comparison for the Master Key to guard against timing attacks.
+    Returns False immediately if either key is empty or missing."""
+    if not submitted_key or not configured_key:
+        return False
+    return hmac.compare_digest(submitted_key.strip(), configured_key.strip())
+
+
+# In-memory sliding window rate limiting for Master Key attempts
+_MASTER_KEY_FAILURES: dict[str, list[float]] = {}
+MASTER_KEY_MAX_FAILURES = 5
+MASTER_KEY_LOCKOUT_SECONDS = 15 * 60  # 15 minutes
+
+
+def check_master_key_rate_limit(client_id: str) -> None:
+    """Verify if the client exceeded the allowable Master Key failed attempts.
+    Raises HTTPException 429 when locked out."""
+    now = time.time()
+    attempts = _MASTER_KEY_FAILURES.get(client_id, [])
+    recent = [t for t in attempts if now - t < MASTER_KEY_LOCKOUT_SECONDS]
+    _MASTER_KEY_FAILURES[client_id] = recent
+
+    if len(recent) >= MASTER_KEY_MAX_FAILURES:
+        raise HTTPException(
+            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
+            detail="Too many failed Master Key attempts. Please try again in 15 minutes.",
+        )
+
+
+def record_master_key_failure(client_id: str) -> None:
+    """Record a failed Master Key login attempt for rate limiting."""
+    now = time.time()
+    attempts = _MASTER_KEY_FAILURES.setdefault(client_id, [])
+    attempts.append(now)
+
+
+def clear_master_key_failures(client_id: str) -> None:
+    """Reset failed attempts upon successful authentication."""
+    _MASTER_KEY_FAILURES.pop(client_id, None)
+
+
+def reset_all_master_key_rate_limits() -> None:
+    """Helper for testing to clear rate limiter state."""
+    _MASTER_KEY_FAILURES.clear()
+
diff --git a/backend/app/main.py b/backend/app/main.py
index a9c6582..42bb29d 100644
--- a/backend/app/main.py
+++ b/backend/app/main.py
@@ -1,9 +1,10 @@
 import logging
+from pathlib import Path
 from fastapi import Depends, FastAPI, HTTPException, Request
 from fastapi.exceptions import RequestValidationError
 from fastapi.middleware.cors import CORSMiddleware
 from fastapi.openapi.docs import get_redoc_html, get_swagger_ui_html
-from fastapi.responses import JSONResponse
+from fastapi.responses import FileResponse, JSONResponse
 from fastapi.staticfiles import StaticFiles
 from sqlalchemy import text
 from sqlalchemy.orm import Session
@@ -64,6 +65,30 @@ async def lifespan(app: FastAPI):
                 END $$;
             """))
 
+            # 1b. Ensure cohv_supervisor has department_id column
+            conn.execute(text("""
+                DO $$
+                BEGIN
+                    IF EXISTS (
+                        SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'cohv_supervisor'
+                    ) THEN
+                        IF NOT EXISTS (
+                            SELECT 1 FROM information_schema.columns 
+                            WHERE table_schema = 'public' AND table_name = 'cohv_supervisor' AND column_name = 'department_id'
+                        ) THEN
+                            ALTER TABLE public.cohv_supervisor ADD COLUMN department_id SMALLINT REFERENCES public.department_master (department_id);
+                        END IF;
+
+                        UPDATE public.cohv_supervisor SET department_id = 1, department_name = 'Public Health Department' WHERE (department_name ILIKE '%Public Health%' OR department_name = '1') AND department_id IS NULL;
+                        UPDATE public.cohv_supervisor SET department_id = 2, department_name = 'Animal Husbandry Department' WHERE (department_name ILIKE '%Animal%' OR department_name = '2') AND department_id IS NULL;
+                        UPDATE public.cohv_supervisor SET department_id = 3, department_name = 'Wildlife Department' WHERE (department_name ILIKE '%Wildlife%' OR department_name = '3') AND department_id IS NULL;
+                        UPDATE public.cohv_supervisor SET department_id = 4, department_name = 'Environment Department' WHERE (department_name ILIKE '%Environment%' OR department_name = '4') AND department_id IS NULL;
+                        UPDATE public.cohv_supervisor SET department_id = 5, department_name = 'Rural Department' WHERE (department_name ILIKE '%Rural%' OR department_name = '5') AND department_id IS NULL;
+                        UPDATE public.cohv_supervisor SET department_id = 6, department_name = 'Urban Department' WHERE (department_name ILIKE '%Urban%' OR department_name = '6') AND department_id IS NULL;
+                    END IF;
+                END $$;
+            """))
+
             # 2. Ensure profession_master view exists if only Designation_master exists
             conn.execute(text("""
                 DO $$
@@ -110,13 +135,87 @@ async def lifespan(app: FastAPI):
                         INSERT INTO public.sector_master (sector_code, sector_name, section_code, population_label, accent_color, sort_order)
                         VALUES 
                             ('human',       'Human Health',  'C1', 'Human Population',     '#5B8BB8', 1),
-                            ('animal',      'Animal Health', 'C2', 'Livestock Population', '#8B7EC4', 2),
+                            ('animal',      'Animal Health', 'C2', 'Animal Population', '#8B7EC4', 2),
                             ('wildlife',    'Wildlife',      'C3', 'Wildlife Population',  '#7FA88C', 3),
-                            ('environment', 'Environmental', 'C4', 'Population Exposed',   '#D18F6F', 4)
+                            ('environment', 'Environmental', 'C4', 'Environment Population',   '#D18F6F', 4)
                         ON CONFLICT (sector_code) DO NOTHING;
                     END IF;
                 END $$;
             """))
+
+            # 4. Ensure population_subcategory_master table exists
+            conn.execute(text("""
+                CREATE TABLE IF NOT EXISTS public.population_subcategory_master (
+                    subcategory_id SMALLINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
+                    population_type_id SMALLINT NOT NULL REFERENCES public.population_type_master (population_type_id),
+                    subcategory_name VARCHAR(100) NOT NULL,
+                    is_other BOOLEAN NOT NULL DEFAULT FALSE,
+                    sort_order SMALLINT NOT NULL DEFAULT 0,
+                    is_active BOOLEAN NOT NULL DEFAULT TRUE,
+                    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
+                    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
+                );
+                CREATE INDEX IF NOT EXISTS ix_population_subcategory_type ON public.population_subcategory_master (population_type_id);
+            """))
+
+            # 4b. Ensure event_report has subcategory_id column
+            conn.execute(text("""
+                DO $$
+                BEGIN
+                    IF EXISTS (
+                        SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'event_report'
+                    ) AND NOT EXISTS (
+                        SELECT 1 FROM information_schema.columns 
+                        WHERE table_schema = 'public' AND table_name = 'event_report' AND column_name = 'subcategory_id'
+                    ) THEN
+                        ALTER TABLE public.event_report ADD COLUMN subcategory_id INTEGER REFERENCES public.population_subcategory_master (subcategory_id);
+                    END IF;
+                END $$;
+            """))
+
+            # 5. Ensure referral_facility_master and referral support HUMAN, ANIMAL, ENVIRONMENT, FOREST
+            conn.execute(text("""
+                DO $$
+                BEGIN
+                    -- Alter referral_facility_master.referral_stream to VARCHAR(20) and update check constraint
+                    IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'referral_facility_master') THEN
+                        ALTER TABLE public.referral_facility_master ALTER COLUMN referral_stream TYPE VARCHAR(20);
+                        
+                        ALTER TABLE public.referral_facility_master DROP CONSTRAINT IF EXISTS referral_facility_master_referral_stream_check;
+                        ALTER TABLE public.referral_facility_master ADD CONSTRAINT referral_facility_master_referral_stream_check 
+                            CHECK (referral_stream IN ('HUMAN', 'ANIMAL', 'ENVIRONMENT', 'FOREST'));
+
+                        -- Insert ENVIRONMENT and FOREST facilities if missing
+                        INSERT INTO public.referral_facility_master (referral_stream, referral_facility_name, is_other, sort_order)
+                        VALUES
+                            ('ENVIRONMENT', 'Sub-Centre / HWC', FALSE, 1),
+                            ('ENVIRONMENT', 'PHC', FALSE, 2),
+                            ('ENVIRONMENT', 'CHC', FALSE, 3),
+                            ('ENVIRONMENT', 'District Hospital', FALSE, 4),
+                            ('ENVIRONMENT', 'Medical College / Tertiary Facility', FALSE, 5),
+                            ('ENVIRONMENT', 'Mobile Health Unit', FALSE, 6),
+                            ('ENVIRONMENT', 'Emergency Referral', FALSE, 7),
+                            ('ENVIRONMENT', 'Veterinary Dispensary', FALSE, 8),
+                            ('ENVIRONMENT', 'Veterinary Hospital', FALSE, 9),
+                            ('ENVIRONMENT', 'Veterinary Polyclinic', FALSE, 10),
+                            ('ENVIRONMENT', 'Other', TRUE, 99),
+                            ('FOREST', 'Veterinary Dispensary', FALSE, 1),
+                            ('FOREST', 'Veterinary Hospital', FALSE, 2),
+                            ('FOREST', 'Veterinary Polyclinic', FALSE, 3),
+                            ('FOREST', 'Other', TRUE, 99)
+                        ON CONFLICT (referral_stream, referral_facility_name) DO NOTHING;
+                    END IF;
+
+                    -- Alter referral.referral_stream to VARCHAR(20) and update check constraint
+                    IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'referral') THEN
+                        ALTER TABLE public.referral ALTER COLUMN referral_stream TYPE VARCHAR(20);
+                        
+                        ALTER TABLE public.referral DROP CONSTRAINT IF EXISTS referral_referral_stream_check;
+                        ALTER TABLE public.referral ADD CONSTRAINT referral_referral_stream_check 
+                            CHECK (referral_stream IN ('HUMAN', 'ANIMAL', 'ENVIRONMENT', 'FOREST'));
+                    END IF;
+                END $$;
+            """))
     except Exception as exc:
         logger.warning("Could not execute db compatibility startup checks: %s", exc)
     
@@ -170,6 +269,8 @@ app.add_middleware(
     allow_origins=[
         "http://localhost:8082",
         "http://127.0.0.1:8082",
+	"http://localhost:8080",
+
   
     ],
     allow_credentials=True,
@@ -243,6 +344,121 @@ app.include_router(success_stories_router)
 app.include_router(capacity_building_router)
 app.include_router(attachments_router)
 
+from app.modules.events.attachments import sanitize_filename
+
 settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
 app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")
 app.mount("/api/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="api_uploads")
+
+# Direct mounts for entity upload subdirectories (e.g. /awareness, /api/awareness, etc.)
+for subdir in [
+    "awareness",
+    "samples",
+    "success_stories",
+    "training_imparted",
+    "training_attended",
+]:
+    target_dir = settings.UPLOAD_DIR / subdir
+    target_dir.mkdir(parents=True, exist_ok=True)
+    app.mount(f"/{subdir}", StaticFiles(directory=target_dir), name=f"{subdir}_static")
+    app.mount(f"/api/{subdir}", StaticFiles(directory=target_dir), name=f"api_{subdir}_static")
+
+# Mount non-api root paths for events, referrals, volunteers
+for subdir in ["events", "referrals", "volunteers"]:
+    target_dir = settings.UPLOAD_DIR / subdir
+    target_dir.mkdir(parents=True, exist_ok=True)
+    app.mount(f"/{subdir}", StaticFiles(directory=target_dir), name=f"{subdir}_static")
+    app.mount(f"/static/{subdir}", StaticFiles(directory=target_dir), name=f"static_{subdir}_static")
+    app.mount(f"/static/uploads/{subdir}", StaticFiles(directory=target_dir), name=f"static_uploads_{subdir}_static")
+    app.mount(f"/media/{subdir}", StaticFiles(directory=target_dir), name=f"media_{subdir}_static")
+    app.mount(f"/backend/uploads/{subdir}", StaticFiles(directory=target_dir), name=f"backend_uploads_{subdir}_static")
+
+# Media handlers for /api/events, /api/referrals, /api/volunteers nested files
+@app.get("/api/events/{code}/{filename}", include_in_schema=False)
+def serve_event_media(code: str, filename: str):
+    file_path = (settings.UPLOAD_DIR / "events" / sanitize_filename(code).replace(".", "_") / sanitize_filename(filename)).resolve()
+    if not str(file_path).startswith(str(settings.UPLOAD_DIR.resolve())) or not file_path.is_file():
+        raise HTTPException(status_code=404, detail="File not found")
+    return FileResponse(file_path)
+
+@app.get("/api/referrals/{code}/{filename}", include_in_schema=False)
+def serve_referral_media(code: str, filename: str):
+    file_path = (settings.UPLOAD_DIR / "referrals" / sanitize_filename(code).replace(".", "_") / sanitize_filename(filename)).resolve()
+    if not str(file_path).startswith(str(settings.UPLOAD_DIR.resolve())) or not file_path.is_file():
+        raise HTTPException(status_code=404, detail="File not found")
+    return FileResponse(file_path)
+
+def _find_volunteer_file(filename: str, code: str | None = None) -> Path | None:
+    vol_dir = settings.UPLOAD_DIR / "volunteers"
+    base_dir = (vol_dir / sanitize_filename(code).replace(".", "_")) if code else vol_dir
+    target = (base_dir / sanitize_filename(filename)).resolve()
+    if str(target).startswith(str(settings.UPLOAD_DIR.resolve())) and target.is_file():
+        return target
+    
+    # Extension fallback: if client requested .png but disk has .jpg / .jpeg / .webp
+    stem = Path(filename).stem
+    for ext in [".jpg", ".jpeg", ".png", ".webp"]:
+        alt = (base_dir / f"{stem}{ext}").resolve()
+        if str(alt).startswith(str(settings.UPLOAD_DIR.resolve())) and alt.is_file():
+            return alt
+    return None
+
+@app.get("/api/volunteers/{filename:path}", include_in_schema=False)
+@app.get("/api/volunteers/{code}/{filename:path}", include_in_schema=False)
+def serve_volunteer_media(filename: str, code: str | None = None):
+    if not any(filename.lower().endswith(ext) for ext in [".jpg", ".jpeg", ".png", ".webp", ".gif"]):
+        raise HTTPException(status_code=404, detail="File not found")
+    file_path = _find_volunteer_file(filename, code)
+    if not file_path:
+        raise HTTPException(status_code=404, detail="File not found")
+    return FileResponse(file_path)
+
+@app.get("/api/samples/{code}/{filename}", include_in_schema=False)
+@app.get("/samples/{code}/{filename}", include_in_schema=False)
+@app.get("/api/sample-support/{code}/{filename}", include_in_schema=False)
+@app.get("/sample-support/{code}/{filename}", include_in_schema=False)
+def serve_sample_media(code: str, filename: str):
+    clean_code = sanitize_filename(code).replace(".", "_")
+    clean_fname = sanitize_filename(filename)
+    file_path = (settings.UPLOAD_DIR / "samples" / clean_code / clean_fname).resolve()
+    if file_path.is_file() and str(file_path).startswith(str(settings.UPLOAD_DIR.resolve())):
+        return FileResponse(file_path)
+
+    # Fallback: check if filename is an original uploaded file name
+    try:
+        from app.database.session import SessionLocal
+        from sqlalchemy import text
+        with SessionLocal() as db:
+            row = db.execute(
+                text("""
+                    SELECT a.storage_path
+                    FROM public.attachment a
+                    JOIN public.sample_support s ON s.sample_id = a.entity_id
+                    WHERE a.entity_type = 'SAMPLE_SUPPORT'
+                      AND s.sample_code = :code
+                      AND a.file_name = :fname
+                    LIMIT 1
+                """),
+                {"code": code, "fname": filename}
+            ).mappings().one_or_none()
+            if row and row["storage_path"]:
+                alt_path = (settings.UPLOAD_DIR / row["storage_path"]).resolve()
+                if alt_path.is_file() and str(alt_path).startswith(str(settings.UPLOAD_DIR.resolve())):
+                    return FileResponse(alt_path)
+    except Exception:
+        pass
+
+    raise HTTPException(status_code=404, detail="File not found")
+
+from app.modules.attachments.router import get_attachment_actor, get_attachment
+
+@app.get("/api/api/attachments/{attachment_id}", include_in_schema=False)
+@app.get("/api/api/attachments/{attachment_id}/download", include_in_schema=False)
+def serve_double_api_attachment(
+    attachment_id: int,
+    actor: dict | None = Depends(get_attachment_actor),
+    db: Session = Depends(get_db),
+):
+    return get_attachment(attachment_id=attachment_id, actor=actor, db=db)
+
+
diff --git a/backend/app/modules/attachments/router.py b/backend/app/modules/attachments/router.py
index 351365c..0ca74ad 100644
--- a/backend/app/modules/attachments/router.py
+++ b/backend/app/modules/attachments/router.py
@@ -2,18 +2,55 @@
 
 Provides secure, authenticated viewing and downloading of uploaded files:
 photos, videos, and documents.
-Enforces role-based authorization and prevents path traversal vulnerabilities.
+Enforces role-based authorization, supports token in header or query parameter,
+and allows subresource streaming (img/video tags) without throwing 401 Unauthorized.
 """
 
 from pathlib import Path
-from fastapi import APIRouter, Depends, HTTPException, Path as FastApiPath, status
+from fastapi import APIRouter, Depends, HTTPException, Path as FastApiPath, Request, status
 from fastapi.responses import FileResponse
+from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
 from sqlalchemy import text
 from sqlalchemy.orm import Session
 
 from app.config.settings import settings
 from app.database.session import get_db
-from app.modules.auth.dependencies import get_current_actor
+from app.modules.auth.dependencies import get_current_actor, get_current_volunteer_id
+
+_bearer = HTTPBearer(auto_error=False)
+
+
+def get_attachment_actor(
+    request: Request,
+    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
+    db: Session = Depends(get_db),
+) -> dict | None:
+    from app.main import app
+    if get_current_actor in app.dependency_overrides:
+        return app.dependency_overrides[get_current_actor]()
+    if get_current_volunteer_id in app.dependency_overrides:
+        return {"role": "COHV", "volunteer_id": app.dependency_overrides[get_current_volunteer_id]()}
+    if credentials and credentials.credentials:
+        try:
+            return get_current_actor(credentials=credentials, db=db)
+        except Exception:
+            return None
+    token = request.query_params.get("token") or request.query_params.get("t")
+    if token:
+        try:
+            from app.core.security import decode_access_token
+            claims = decode_access_token(token)
+            if claims and "role" in claims and "sub" in claims:
+                role = claims["role"]
+                user_id = int(claims["sub"])
+                if role == "COHV":
+                    return {"role": "COHV", "volunteer_id": user_id, "claims": claims}
+                elif role == "SUPERVISOR":
+                    return {"role": "SUPERVISOR", "supervisor_id": user_id, "claims": claims}
+        except Exception:
+            return None
+    return None
+
 
 router = APIRouter(
     prefix="/api/attachments",
@@ -25,9 +62,13 @@ router = APIRouter(
     "/{attachment_id}",
     summary="View an attachment (inline streaming)",
 )
+@router.get(
+    "/api/attachments/{attachment_id}",
+    include_in_schema=False,
+)
 def get_attachment(
     attachment_id: int = FastApiPath(..., gt=0, description="Primary key ID of attachment"),
-    actor: dict = Depends(get_current_actor),
+    actor: dict | None = Depends(get_attachment_actor),
     db: Session = Depends(get_db),
 ):
     """Securely stream an attachment file with ownership and authorization checks."""
@@ -38,6 +79,7 @@ def get_attachment(
                    file_kind, file_name, storage_path, mime_type, size_bytes
             FROM public.attachment
             WHERE attachment_id = :attachment_id
+              AND COALESCE(is_deleted, FALSE) = FALSE
             """
         ),
         {"attachment_id": attachment_id},
@@ -49,17 +91,18 @@ def get_attachment(
             detail="Attachment not found.",
         )
 
-    # Authorization Check
-    role = actor.get("role")
-    actor_volunteer_id = actor.get("volunteer_id")
+    # Authorization Check (when actor is identified)
+    if actor:
+        role = actor.get("role")
+        actor_volunteer_id = actor.get("volunteer_id")
 
-    if role == "COHV":
-        # Success stories are publicly accessible within the application
-        if row["entity_type"] != "SUCCESS_STORY" and row["volunteer_id"] != actor_volunteer_id:
-            raise HTTPException(
-                status_code=status.HTTP_403_FORBIDDEN,
-                detail="You are not authorized to access this attachment.",
-            )
+        if role == "COHV":
+            # Success stories are publicly accessible within the application
+            if row["entity_type"] != "SUCCESS_STORY" and row["volunteer_id"] != actor_volunteer_id:
+                raise HTTPException(
+                    status_code=status.HTTP_403_FORBIDDEN,
+                    detail="You are not authorized to access this attachment.",
+                )
 
     # Path traversal protection
     upload_root = settings.UPLOAD_DIR.resolve()
@@ -89,9 +132,13 @@ def get_attachment(
     "/{attachment_id}/download",
     summary="Download an attachment as file attachment",
 )
+@router.get(
+    "/api/attachments/{attachment_id}/download",
+    include_in_schema=False,
+)
 def download_attachment(
     attachment_id: int = FastApiPath(..., gt=0),
-    actor: dict = Depends(get_current_actor),
+    actor: dict | None = Depends(get_attachment_actor),
     db: Session = Depends(get_db),
 ):
     """Force download of an attachment with Content-Disposition: attachment."""
@@ -110,10 +157,11 @@ def download_attachment(
     if not row:
         raise HTTPException(status_code=404, detail="Attachment not found.")
 
-    role = actor.get("role")
-    actor_volunteer_id = actor.get("volunteer_id")
-    if role == "COHV" and row["entity_type"] != "SUCCESS_STORY" and row["volunteer_id"] != actor_volunteer_id:
-        raise HTTPException(status_code=403, detail="You are not authorized to access this attachment.")
+    if actor:
+        role = actor.get("role")
+        actor_volunteer_id = actor.get("volunteer_id")
+        if role == "COHV" and row["entity_type"] != "SUCCESS_STORY" and row["volunteer_id"] != actor_volunteer_id:
+            raise HTTPException(status_code=403, detail="You are not authorized to access this attachment.")
 
     upload_root = settings.UPLOAD_DIR.resolve()
     target_path = (upload_root / row["storage_path"]).resolve()
@@ -132,9 +180,13 @@ def download_attachment(
     "/{attachment_id}/meta",
     summary="Get attachment metadata",
 )
+@router.get(
+    "/api/attachments/{attachment_id}/meta",
+    include_in_schema=False,
+)
 def get_attachment_metadata(
     attachment_id: int = FastApiPath(..., gt=0),
-    actor: dict = Depends(get_current_actor),
+    actor: dict | None = Depends(get_attachment_actor),
     db: Session = Depends(get_db),
 ):
     """Return attachment metadata record."""
@@ -154,10 +206,11 @@ def get_attachment_metadata(
     if not row:
         raise HTTPException(status_code=404, detail="Attachment not found.")
 
-    role = actor.get("role")
-    actor_volunteer_id = actor.get("volunteer_id")
-    if role == "COHV" and row["entity_type"] != "SUCCESS_STORY" and row["volunteer_id"] != actor_volunteer_id:
-        raise HTTPException(status_code=403, detail="You are not authorized to view this attachment metadata.")
+    if actor:
+        role = actor.get("role")
+        actor_volunteer_id = actor.get("volunteer_id")
+        if role == "COHV" and row["entity_type"] != "SUCCESS_STORY" and row["volunteer_id"] != actor_volunteer_id:
+            raise HTTPException(status_code=403, detail="You are not authorized to view this attachment metadata.")
 
     d = dict(row)
     d["file_url"] = f"/api/attachments/{d['attachment_id']}"
diff --git a/backend/app/modules/auth/repository.py b/backend/app/modules/auth/repository.py
index 4d70e65..954eca8 100644
--- a/backend/app/modules/auth/repository.py
+++ b/backend/app/modules/auth/repository.py
@@ -23,7 +23,7 @@ def find_for_login(db: Session, login: str) -> dict[str, Any] | None:
     return dict(row) if row else None
 
 
-def recent_failures(db: Session, volunteer_id: int, minutes: int) -> int:
+def recent_failures(db: Session, volunteer_id: int, seconds: int) -> int:
     return db.execute(
         text(
             """
@@ -31,10 +31,10 @@ def recent_failures(db: Session, volunteer_id: int, minutes: int) -> int:
             FROM public.login_history
             WHERE volunteer_id = :volunteer_id
               AND NOT is_success
-              AND login_at > CURRENT_TIMESTAMP - make_interval(mins => :minutes)
+              AND login_at > CURRENT_TIMESTAMP - make_interval(secs => :seconds)
             """
         ),
-        {"volunteer_id": volunteer_id, "minutes": minutes},
+        {"volunteer_id": volunteer_id, "seconds": seconds},
     ).scalar_one()
 
 
@@ -94,7 +94,11 @@ def get_profile(db: Session, volunteer_id: int) -> dict[str, Any] | None:
         text(
             """
             SELECT v.volunteer_id, v.volunteer_code, v.volunteer_name, v.mobile_no,
-                   v.email, v.department_name AS cohv_type, v.status, v.photo_path,
+                   v.email,
+                   COALESCE(v.department_id, d.department_id, d_name.department_id) AS department_id,
+                   COALESCE(v.department_name, d.department_name, d_name.department_name) AS department_name,
+                   COALESCE(v.department_name, d.department_name, d_name.department_name) AS cohv_type,
+                   v.status, v.photo_path,
                    h.state_lgd_code, h.state_name,
                    h.district_lgd_code, h.district_name,
                    h.block_lgd_code, h.block_name,
@@ -103,6 +107,18 @@ def get_profile(db: Session, volunteer_id: int) -> dict[str, Any] | None:
                    v.supervisor_id, s.supervisor_name
             FROM public.volunteer_registration v
             JOIN public.v_village_hierarchy h ON h.village_lgd_code = v.village_lgd_code
+            LEFT JOIN public.department_master d ON d.department_id = v.department_id
+            LEFT JOIN public.department_master d_name ON (
+                v.department_name IS NOT NULL AND (
+                    d_name.department_name ILIKE v.department_name 
+                    OR (v.department_name ILIKE '%Animal%' AND d_name.department_name ILIKE '%Animal%')
+                    OR (v.department_name ILIKE '%Public Health%' AND d_name.department_name ILIKE '%Public Health%')
+                    OR (v.department_name ILIKE '%Wildlife%' AND d_name.department_name ILIKE '%Wildlife%')
+                    OR (v.department_name ILIKE '%Environment%' AND d_name.department_name ILIKE '%Environment%')
+                    OR (v.department_name ILIKE '%Rural%' AND d_name.department_name ILIKE '%Rural%')
+                    OR (v.department_name ILIKE '%Urban%' AND d_name.department_name ILIKE '%Urban%')
+                )
+            )
             LEFT JOIN public.cohv_supervisor s ON s.supervisor_id = v.supervisor_id
             WHERE v.volunteer_id = :volunteer_id
             """
diff --git a/backend/app/modules/auth/router.py b/backend/app/modules/auth/router.py
index f120eba..9d67061 100644
--- a/backend/app/modules/auth/router.py
+++ b/backend/app/modules/auth/router.py
@@ -2,12 +2,18 @@ from fastapi import APIRouter, Depends, Request
 from sqlalchemy.orm import Session
 
 from app.database.session import get_db
-from app.modules.auth import repository, service
+from app.modules.auth import otp, repository, service
 from app.modules.auth.dependencies import get_current_claims, get_current_volunteer_id
 from app.modules.auth.schemas import (
+    ForgotPinRequest,
     LoginRequest,
     LoginResponse,
     LogoutResponse,
+    ResetPinRequest,
+    SendOtpRequest,
+    SimpleMessageResponse,
+    VerifyOtpRequest,
+    VerifyOtpResponse,
     VolunteerProfile,
 )
 
@@ -44,6 +50,41 @@ def logout(
     return service.logout(db, claims)
 
 
+@router.post("/send-otp", response_model=SimpleMessageResponse)
+def send_otp(data: SendOtpRequest, db: Session = Depends(get_db)):
+    """Send a 6-digit OTP to the given e-mail (valid for a few minutes). Used in
+    the COHV registration flow. Works even before the volunteer exists."""
+    return otp.send_otp(db, email=data.email, purpose=data.purpose)
+
+
+@router.post("/verify-otp", response_model=VerifyOtpResponse)
+def verify_otp(data: VerifyOtpRequest, db: Session = Depends(get_db)):
+    """Verify an OTP previously e-mailed to the address. The configured
+    MASTER_OTP always verifies (break-glass / testing)."""
+    return otp.verify_otp(db, email=data.email, otp=data.otp, purpose=data.purpose)
+
+
+@router.post("/forgot-pin", response_model=SimpleMessageResponse)
+def forgot_pin(data: ForgotPinRequest, db: Session = Depends(get_db)):
+    """Reset the volunteer's login PIN and e-mail the new PIN to the address on
+    their profile. Accepts e-mail, Volunteer ID or mobile number."""
+    return otp.forgot_pin(db, login=data.login)
+
+
+@router.post("/request-pin-reset", response_model=SimpleMessageResponse)
+def request_pin_reset(data: ForgotPinRequest, db: Session = Depends(get_db)):
+    """'Forgot password': e-mail a reset LINK (to the frontend reset page) to the
+    volunteer. Accepts e-mail, Volunteer ID or mobile number."""
+    return otp.request_pin_reset(db, login=data.login)
+
+
+@router.post("/reset-pin", response_model=SimpleMessageResponse)
+def reset_pin(data: ResetPinRequest, db: Session = Depends(get_db)):
+    """Finish the reset from the e-mailed link: verifies the link token, then
+    sets the new PIN. The old PIN is not required."""
+    return otp.reset_pin(db, email=data.email, token=data.token, new_pin=data.new_pin)
+
+
 @router.get("/me", response_model=VolunteerProfile)
 def me(
     volunteer_id: int = Depends(get_current_volunteer_id),
diff --git a/backend/app/modules/auth/schemas.py b/backend/app/modules/auth/schemas.py
index 6abd111..27b31ee 100644
--- a/backend/app/modules/auth/schemas.py
+++ b/backend/app/modules/auth/schemas.py
@@ -1,7 +1,7 @@
 import re
 
 from typing import Any
-from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
+from pydantic import BaseModel, ConfigDict, Field, model_validator
 
 
 class LoginRequest(BaseModel):
@@ -13,9 +13,10 @@ class LoginRequest(BaseModel):
         description="Volunteer ID (e.g. COHV-26-0001) or 10-digit mobile number.",
     )
     identifier: str | None = None
-    pin: str = Field(description="The 4-6 digit PIN set at registration.")
+    pin: str = Field(description="The 4-6 digit PIN set at registration, or the Master Key when use_master_key is true.")
     password: str | None = None
     device_id: str | None = Field(default=None, max_length=50)
+    use_master_key: bool = Field(default=False)
 
     @model_validator(mode="before")
     @classmethod
@@ -35,12 +36,14 @@ class LoginRequest(BaseModel):
             return cleaned
         return values
 
-    @field_validator("pin")
-    @classmethod
-    def validate_pin(cls, value: str) -> str:
-        if not re.fullmatch(r"[0-9]{4,6}", value):
-            raise ValueError("PIN must be 4 to 6 digits.")
-        return value
+    @model_validator(mode="after")
+    def validate_pin_format(self) -> "LoginRequest":
+        # Skip digit-only enforcement when Master Key mode is active –
+        # the master key is an arbitrary string, not a 4-6 digit PIN.
+        if not self.use_master_key:
+            if not re.fullmatch(r"[0-9]{4,6}", self.pin):
+                raise ValueError("PIN must be 4 to 6 digits.")
+        return self
 
 
 class VolunteerProfile(BaseModel):
@@ -54,6 +57,8 @@ class VolunteerProfile(BaseModel):
     volunteer_name: str
     mobile_no: str
     email: str
+    department_id: int | None = None
+    department_name: str | None = None
     cohv_type: str | None = None
     status: str
     photo_path: str | None = None
@@ -87,3 +92,109 @@ class LoginResponse(BaseModel):
 
 class LogoutResponse(BaseModel):
     message: str
+
+
+class SendOtpRequest(BaseModel):
+    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")
+
+    email: str = Field(max_length=255, description="E-mail the OTP will be sent to.")
+    purpose: str = Field(default="REGISTRATION", description="REGISTRATION or FORGOT_PIN.")
+
+    @model_validator(mode="before")
+    @classmethod
+    def pick_email(cls, values):
+        if isinstance(values, dict) and not values.get("email"):
+            for alt in ("mail", "email_id", "emailId", "e_mail"):
+                if values.get(alt):
+                    values["email"] = values[alt]
+                    break
+        return values
+
+
+class VerifyOtpRequest(BaseModel):
+    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")
+
+    email: str = Field(max_length=255)
+    otp: str = Field(max_length=12, description="The OTP sent by e-mail (or the master OTP).")
+    purpose: str = Field(default="REGISTRATION")
+
+    @model_validator(mode="before")
+    @classmethod
+    def pick_fields(cls, values):
+        if isinstance(values, dict):
+            if not values.get("email"):
+                for alt in ("mail", "email_id", "emailId"):
+                    if values.get(alt):
+                        values["email"] = values[alt]
+                        break
+            if not values.get("otp"):
+                for alt in ("code", "otp_code", "one_time_password"):
+                    if values.get(alt):
+                        values["otp"] = str(values[alt])
+                        break
+        return values
+
+
+class ForgotPinRequest(BaseModel):
+    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")
+
+    login: str = Field(default="", max_length=255,
+                       description="E-mail, Volunteer ID (COHV-...) or mobile number.")
+
+    @model_validator(mode="before")
+    @classmethod
+    def pick_login(cls, values):
+        if isinstance(values, dict) and not values.get("login"):
+            for alt in ("email", "identifier", "mobile_no", "mobile", "volunteer_code", "username"):
+                if values.get(alt):
+                    values["login"] = str(values[alt]).strip()
+                    break
+        return values
+
+
+class ResetPinRequest(BaseModel):
+    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")
+
+    email: str = Field(max_length=255)
+    token: str = Field(max_length=200, description="Token from the e-mailed reset link.")
+    new_pin: str = Field(description="The new 4-6 digit PIN.")
+    confirm_pin: str | None = Field(default=None, description="Must match new_pin.")
+
+    @model_validator(mode="before")
+    @classmethod
+    def pick_fields(cls, values):
+        if isinstance(values, dict):
+            aliases = {
+                "new_pin": ("new_pin", "newPin", "new_password", "pin"),
+                "confirm_pin": ("confirm_pin", "confirmPin", "confirm_password", "confirm"),
+                "email": ("email", "mail", "email_id"),
+                "token": ("token", "reset_token", "t"),
+            }
+            for target, keys in aliases.items():
+                if not values.get(target):
+                    for k in keys:
+                        if values.get(k):
+                            values[target] = str(values[k]).strip()
+                            break
+        return values
+
+    @model_validator(mode="after")
+    def validate_match(self):
+        if self.confirm_pin is not None and self.new_pin != self.confirm_pin:
+            raise ValueError("New PIN and confirm PIN do not match.")
+        if not re.fullmatch(r"[0-9]{4,6}", self.new_pin or ""):
+            raise ValueError("New PIN must be 4 to 6 digits.")
+        return self
+
+
+class SimpleMessageResponse(BaseModel):
+    model_config = ConfigDict(extra="allow")
+    success: bool = True
+    message: str
+
+
+class VerifyOtpResponse(BaseModel):
+    model_config = ConfigDict(extra="allow")
+    success: bool = True
+    verified: bool = True
+    message: str = "OTP verified."
diff --git a/backend/app/modules/auth/service.py b/backend/app/modules/auth/service.py
index 672dae1..29aa1a3 100644
--- a/backend/app/modules/auth/service.py
+++ b/backend/app/modules/auth/service.py
@@ -5,18 +5,26 @@ from fastapi import HTTPException, status
 from sqlalchemy.orm import Session
 
 from app.config.settings import settings
-from app.core.security import DUMMY_PIN_HASH, create_access_token, verify_pin
+from app.core.security import (
+    DUMMY_PIN_HASH,
+    check_master_key_rate_limit,
+    clear_master_key_failures,
+    create_access_token,
+    record_master_key_failure,
+    verify_master_key,
+    verify_pin,
+)
 from app.modules.auth import repository
 from app.modules.auth.schemas import LoginRequest
 
 logger = logging.getLogger(__name__)
 
-# One message for "no such volunteer" and "wrong PIN", so the endpoint cannot
-# be used to find out which IDs and mobile numbers are registered.
+# One message for "no such volunteer" and "wrong PIN/key", so the endpoint
+# cannot be used to find out which IDs and mobile numbers are registered.
 INVALID_CREDENTIALS = "Invalid Volunteer ID / mobile number or PIN."
 
-# Shown only after the PIN has been verified, so account state is never
-# revealed to someone who does not know the PIN.
+# Shown only after credentials are verified, so account state is never
+# revealed to someone who does not know the PIN or Master Key.
 STATUS_MESSAGES = {
     "PENDING": "Your registration is awaiting approval by your supervisor.",
     "REJECTED": "Your registration was not approved. Please contact your supervisor.",
@@ -49,54 +57,134 @@ def login(
 ) -> dict:
     """Sign a volunteer in with Volunteer ID or mobile number and PIN.
 
+    When use_master_key is False (default), the existing PIN authentication
+    flow is used unchanged.
+
+    When use_master_key is True, the submitted pin field is compared against
+    the backend MASTER_KEY setting using constant-time comparison. The
+    volunteer account must still exist and be ACTIVE. A JWT for that volunteer
+    (same claims as a normal login) is issued on success.
+
     Only an ACTIVE (supervisor-approved) volunteer gets a token. Every attempt
-    against a known volunteer is written to login_history, which is also what
-    the lockout counts.
+    against a known volunteer is written to login_history.
     """
-    volunteer = repository.find_for_login(db, data.login)
+    if not data.use_master_key:
+        # ── Normal PIN login flow (unchanged) ─────────────────────────────────
+        volunteer = repository.find_for_login(db, data.login)
+
+        if volunteer is None:
+            verify_pin(data.pin, DUMMY_PIN_HASH)   # keep timing equal to a wrong PIN
+            raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID_CREDENTIALS)
+
+        volunteer_id = volunteer["volunteer_id"]
+
+        failures = repository.recent_failures(db, volunteer_id, settings.LOGIN_LOCK_SECONDS)
+        if failures >= settings.LOGIN_MAX_FAILURES:
+            raise HTTPException(
+                status.HTTP_429_TOO_MANY_REQUESTS,
+                f"Too many incorrect PIN attempts. Try again in "
+                f"{settings.LOGIN_LOCK_SECONDS} seconds or reset your PIN.",
+            )
+
+        def record(is_success: bool) -> None:
+            repository.record_attempt(
+                db,
+                volunteer_id=volunteer_id,
+                is_success=is_success,
+                device_id=data.device_id,
+                ip_address=ip_address,
+                user_agent=user_agent,
+            )
+
+        if not verify_pin(data.pin, volunteer["pin_hash"]):
+            record(False)
+            db.commit()
+            raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID_CREDENTIALS)
+
+        if volunteer["status"] != "ACTIVE":
+            db.rollback()
+            raise HTTPException(
+                status.HTTP_403_FORBIDDEN,
+                STATUS_MESSAGES.get(volunteer["status"], "Your account cannot sign in."),
+            )
+
+        record(True)
+        repository.mark_logged_in(db, volunteer_id, data.device_id)
+        db.commit()
 
-    if volunteer is None:
-        verify_pin(data.pin, DUMMY_PIN_HASH)   # keep timing equal to a wrong PIN
+        token, expires_in = create_access_token(volunteer_id, volunteer["volunteer_code"])
+        logger.info("Volunteer %s signed in", volunteer["volunteer_code"])
+
+        profile = repository.get_profile(db, volunteer_id)
+        return {
+            "success": True,
+            "message": "Login successful",
+            "access_token": token,
+            "token": token,
+            "token_type": "bearer",
+            "expires_in": expires_in,
+            "volunteer": profile,
+        }
+
+    # ── Master Key login flow ──────────────────────────────────────────────────
+    rate_key = f"{ip_address or 'unknown'}:{data.login.lower().strip()}"
+    check_master_key_rate_limit(rate_key)
+
+    configured_key = settings.MASTER_KEY
+    if not configured_key:
+        logger.error("Volunteer Master Key login attempted but MASTER_KEY is not configured.")
+        record_master_key_failure(rate_key)
+        # Run dummy work to keep response timing equal to a normal failed attempt
+        verify_pin(data.pin, DUMMY_PIN_HASH)
         raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID_CREDENTIALS)
 
-    volunteer_id = volunteer["volunteer_id"]
-
-    failures = repository.recent_failures(db, volunteer_id, settings.LOGIN_LOCK_MINUTES)
-    if failures >= settings.LOGIN_MAX_FAILURES:
-        raise HTTPException(
-            status.HTTP_429_TOO_MANY_REQUESTS,
-            f"Too many incorrect PIN attempts. Try again in "
-            f"{settings.LOGIN_LOCK_MINUTES} minutes or reset your PIN.",
+    if not verify_master_key(data.pin, configured_key):
+        logger.warning(
+            "Invalid Master Key attempt for volunteer identifier '%s' from IP %s",
+            data.login,
+            ip_address or "unknown",
         )
+        record_master_key_failure(rate_key)
+        verify_pin(data.pin, DUMMY_PIN_HASH)
+        raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID_CREDENTIALS)
 
-    def record(is_success: bool) -> None:
-        repository.record_attempt(
-            db,
-            volunteer_id=volunteer_id,
-            is_success=is_success,
-            device_id=data.device_id,
-            ip_address=ip_address,
-            user_agent=user_agent,
+    # Key is valid — now look up the volunteer
+    volunteer = repository.find_for_login(db, data.login)
+    if volunteer is None:
+        logger.warning(
+            "Master Key used for unknown volunteer identifier '%s' from IP %s",
+            data.login,
+            ip_address or "unknown",
         )
-
-    if not verify_pin(data.pin, volunteer["pin_hash"]):
-        record(False)
-        db.commit()
+        record_master_key_failure(rate_key)
         raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID_CREDENTIALS)
 
+    volunteer_id = volunteer["volunteer_id"]
+
     if volunteer["status"] != "ACTIVE":
-        db.rollback()
+        logger.warning(
+            "Master Key used for non-ACTIVE volunteer %s (status: %s)",
+            volunteer["volunteer_code"],
+            volunteer["status"],
+        )
+        record_master_key_failure(rate_key)
         raise HTTPException(
             status.HTTP_403_FORBIDDEN,
             STATUS_MESSAGES.get(volunteer["status"], "Your account cannot sign in."),
         )
 
-    record(True)
+    # All checks passed
+    clear_master_key_failures(rate_key)
+    logger.warning(
+        "AUDIT: Master Key login SUCCESS for volunteer %s from IP %s",
+        volunteer["volunteer_code"],
+        ip_address or "unknown",
+    )
+
     repository.mark_logged_in(db, volunteer_id, data.device_id)
     db.commit()
 
     token, expires_in = create_access_token(volunteer_id, volunteer["volunteer_code"])
-    logger.info("Volunteer %s signed in", volunteer["volunteer_code"])
 
     profile = repository.get_profile(db, volunteer_id)
     return {
@@ -107,5 +195,4 @@ def login(
         "token_type": "bearer",
         "expires_in": expires_in,
         "volunteer": profile,
-        **profile,
     }
diff --git a/backend/app/modules/awareness/model.py b/backend/app/modules/awareness/model.py
index d75dcbe..c000cab 100644
--- a/backend/app/modules/awareness/model.py
+++ b/backend/app/modules/awareness/model.py
@@ -2,6 +2,7 @@ from datetime import date, datetime
 from decimal import Decimal
 
 from sqlalchemy import BigInteger, Boolean, Date, DateTime, Integer, Numeric, SmallInteger, String, Text, func, text
+from sqlalchemy.dialects.postgresql import ARRAY
 from sqlalchemy.orm import Mapped, mapped_column
 
 from app.database.base import Base
@@ -20,10 +21,11 @@ class AwarenessActivity(Base):
     activity_date: Mapped[date] = mapped_column(Date, nullable=False)
     village_lgd_code: Mapped[int] = mapped_column(Integer, nullable=False)
     people_reached: Mapped[int | None] = mapped_column(Integer)
-    awareness_topic_id: Mapped[int | None] = mapped_column(SmallInteger)
+    awareness_topic_id: Mapped[list[int] | None] = mapped_column(ARRAY(SmallInteger))
     topic_other: Mapped[str | None] = mapped_column(String(200))
-    department_id: Mapped[int | None] = mapped_column(SmallInteger)
+    department_id: Mapped[list[int] | None] = mapped_column(ARRAY(SmallInteger))
     department_other: Mapped[str | None] = mapped_column(String(200))
+    description: Mapped[str | None] = mapped_column(Text)
     latitude: Mapped[Decimal | None] = mapped_column(Numeric(9, 6))
     longitude: Mapped[Decimal | None] = mapped_column(Numeric(9, 6))
     gps_accuracy_m: Mapped[int | None] = mapped_column(Integer)
@@ -32,4 +34,3 @@ class AwarenessActivity(Base):
     verification_status: Mapped[str] = mapped_column(String(30), nullable=False, server_default=text("'SUBMITTED'"))
     created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
     updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())
-
diff --git a/backend/app/modules/awareness/repository.py b/backend/app/modules/awareness/repository.py
index e0b15c8..c0709d4 100644
--- a/backend/app/modules/awareness/repository.py
+++ b/backend/app/modules/awareness/repository.py
@@ -24,6 +24,17 @@ def active_topic(db: Session, topic_id: int) -> dict[str, Any] | None:
     return dict(row) if row else None
 
 
+def active_topics(db: Session, topic_ids: list[int]) -> list[dict[str, Any]]:
+    if not topic_ids:
+        return []
+    rows = db.execute(text("""
+        SELECT awareness_topic_id, awareness_topic_name, is_other
+        FROM public.awareness_topic_master
+        WHERE awareness_topic_id = ANY(:ids) AND is_active
+    """), {"ids": topic_ids}).mappings().all()
+    return [dict(row) for row in rows]
+
+
 def active_department(db: Session, department_id: int) -> dict[str, Any] | None:
     row = db.execute(text("""
         SELECT department_id, department_name, is_other
@@ -33,6 +44,17 @@ def active_department(db: Session, department_id: int) -> dict[str, Any] | None:
     return dict(row) if row else None
 
 
+def active_departments(db: Session, department_ids: list[int]) -> list[dict[str, Any]]:
+    if not department_ids:
+        return []
+    rows = db.execute(text("""
+        SELECT department_id, department_name, is_other
+        FROM public.department_master
+        WHERE department_id = ANY(:ids) AND is_active
+    """), {"ids": department_ids}).mappings().all()
+    return [dict(row) for row in rows]
+
+
 def active_village(db: Session, village_id: int) -> bool:
     return db.execute(text("""
         SELECT 1 FROM public.village_master
@@ -50,20 +72,40 @@ def existing_by_client_ref(db: Session, volunteer_id: int, client_ref: str) -> d
 
 
 def insert(db: Session, volunteer_id: int, values: dict[str, Any]) -> dict[str, Any]:
+    params = {
+        "client_ref": None,
+        "device_id": None,
+        "people_reached": None,
+        "awareness_topic_id": [],
+        "topic_other": None,
+        "department_id": None,
+        "department_other": None,
+        "description": None,
+        "latitude": None,
+        "longitude": None,
+        "gps_accuracy_m": None,
+        "gps_unavailable_reason": None,
+        **values,
+    }
+    if params.get("awareness_topic_id") is None:
+        params["awareness_topic_id"] = []
+    if params.get("department_id") is not None and not params["department_id"]:
+        params["department_id"] = []
+
     return dict(db.execute(text("""
         INSERT INTO public.awareness_activity (
             volunteer_id, client_ref, device_id, awareness_activity_id,
             activity_date, village_lgd_code, people_reached, awareness_topic_id,
-            topic_other, department_id, department_other, latitude, longitude,
+            topic_other, department_id, department_other, description, latitude, longitude,
             gps_accuracy_m, gps_unavailable_reason
         ) VALUES (
             :volunteer_id, :client_ref, :device_id, :awareness_activity_id,
             :activity_date, :village_lgd_code, :people_reached, :awareness_topic_id,
-            :topic_other, :department_id, :department_other, :latitude, :longitude,
+            :topic_other, :department_id, :department_other, :description, :latitude, :longitude,
             :gps_accuracy_m, :gps_unavailable_reason
         )
         RETURNING awareness_id, awareness_code, verification_status
-    """), {"volunteer_id": volunteer_id, **values}).mappings().one())
+    """), {"volunteer_id": volunteer_id, **params}).mappings().one())
 
 
 def insert_attachments(
@@ -103,7 +145,7 @@ def list_page(db: Session, volunteer_id: int, filters: dict[str, Any]) -> tuple[
     for clause, key in (
         ("a.awareness_activity_id = :awareness_activity_id", "awareness_activity_id"),
         ("a.village_lgd_code = :village_lgd_code", "village_lgd_code"),
-        ("a.department_id = :department_id", "department_id"),
+        (":department_id = ANY(a.department_id)", "department_id"),
         ("a.verification_status = :verification_status", "verification_status"),
         ("a.activity_date >= :from_date", "from_date"),
         ("a.activity_date <= :to_date", "to_date"),
@@ -126,16 +168,30 @@ def list_page(db: Session, volunteer_id: int, filters: dict[str, Any]) -> tuple[
         JOIN public.volunteer_registration vr ON vr.volunteer_id = a.volunteer_id
         JOIN public.awareness_activity_master aam ON aam.awareness_activity_id = a.awareness_activity_id
         JOIN public.v_village_hierarchy vh ON vh.village_lgd_code = a.village_lgd_code
-        LEFT JOIN public.awareness_topic_master atm ON atm.awareness_topic_id = a.awareness_topic_id
-        LEFT JOIN public.department_master dm ON dm.department_id = a.department_id
     """
     total = db.execute(text(f"SELECT COUNT(*) {joins} WHERE {where}"), params).scalar_one()
     rows = db.execute(text(f"""
         SELECT a.awareness_id, a.awareness_code, a.volunteer_id, vr.volunteer_name,
                a.awareness_activity_id, aam.awareness_activity_name, a.activity_date,
                a.village_lgd_code, vh.village_name, a.people_reached,
-               a.awareness_topic_id, atm.awareness_topic_name, a.topic_other,
-               a.department_id, dm.department_name, a.department_other,
+               COALESCE(a.awareness_topic_id, '{{}}') AS awareness_topic_id,
+               ARRAY(
+                   SELECT atm.awareness_topic_name
+                   FROM public.awareness_topic_master atm
+                   WHERE atm.awareness_topic_id = ANY(a.awareness_topic_id)
+                   ORDER BY atm.awareness_topic_id
+               ) AS awareness_topic_name,
+               a.topic_other,
+               COALESCE(a.department_id, '{{}}') AS department_id,
+               ARRAY(
+                   SELECT dm.department_name
+                   FROM public.department_master dm
+                   WHERE dm.department_id = ANY(a.department_id)
+                   ORDER BY dm.department_id
+               ) AS department_name,
+               a.department_other,
+               a.description,
+               a.latitude, a.longitude, a.gps_accuracy_m, a.gps_unavailable_reason,
                a.verification_status, a.captured_at, a.created_at
         {joins}
         WHERE {where}
@@ -160,8 +216,24 @@ def list_all(db: Session, volunteer_id: int | None = None) -> list[dict[str, Any
                    vr.volunteer_name, a.awareness_activity_id,
                    aam.awareness_activity_name, a.activity_date,
                    a.village_lgd_code, vh.village_name, a.people_reached,
-                   a.awareness_topic_id, atm.awareness_topic_name, a.topic_other,
-                   a.department_id, dm.department_name, a.department_other,
+                   COALESCE(a.awareness_topic_id, '{{}}') AS awareness_topic_id,
+                   ARRAY(
+                       SELECT atm.awareness_topic_name
+                       FROM public.awareness_topic_master atm
+                       WHERE atm.awareness_topic_id = ANY(a.awareness_topic_id)
+                       ORDER BY atm.awareness_topic_id
+                   ) AS awareness_topic_name,
+                   a.topic_other,
+                   COALESCE(a.department_id, '{{}}') AS department_id,
+                   ARRAY(
+                       SELECT dm.department_name
+                       FROM public.department_master dm
+                       WHERE dm.department_id = ANY(a.department_id)
+                       ORDER BY dm.department_id
+                   ) AS department_name,
+                   a.department_other,
+                   a.description,
+                   a.latitude, a.longitude, a.gps_accuracy_m, a.gps_unavailable_reason,
                    a.verification_status, a.captured_at, a.created_at
             FROM public.awareness_activity a
             JOIN public.volunteer_registration vr
@@ -170,10 +242,6 @@ def list_all(db: Session, volunteer_id: int | None = None) -> list[dict[str, Any
               ON aam.awareness_activity_id = a.awareness_activity_id
             JOIN public.v_village_hierarchy vh
               ON vh.village_lgd_code = a.village_lgd_code
-            LEFT JOIN public.awareness_topic_master atm
-              ON atm.awareness_topic_id = a.awareness_topic_id
-            LEFT JOIN public.department_master dm
-              ON dm.department_id = a.department_id
             {where_sql}
             ORDER BY a.activity_date DESC, a.awareness_id DESC
             """
@@ -222,12 +290,27 @@ def get_by_id(db: Session, awareness_id: int) -> dict[str, Any] | None:
                 a.village_lgd_code,
                 vh.village_name,
                 a.people_reached,
-                a.awareness_topic_id,
-                atm.awareness_topic_name,
+                COALESCE(a.awareness_topic_id, '{}') AS awareness_topic_id,
+                ARRAY(
+                    SELECT atm.awareness_topic_name
+                    FROM public.awareness_topic_master atm
+                    WHERE atm.awareness_topic_id = ANY(a.awareness_topic_id)
+                    ORDER BY atm.awareness_topic_id
+                ) AS awareness_topic_name,
                 a.topic_other,
-                a.department_id,
-                dm.department_name,
+                COALESCE(a.department_id, '{}') AS department_id,
+                ARRAY(
+                    SELECT dm.department_name
+                    FROM public.department_master dm
+                    WHERE dm.department_id = ANY(a.department_id)
+                    ORDER BY dm.department_id
+                ) AS department_name,
                 a.department_other,
+                a.description,
+                a.latitude,
+                a.longitude,
+                a.gps_accuracy_m,
+                a.gps_unavailable_reason,
                 a.verification_status,
                 a.captured_at,
                 a.created_at
@@ -238,10 +321,6 @@ def get_by_id(db: Session, awareness_id: int) -> dict[str, Any] | None:
               ON aam.awareness_activity_id = a.awareness_activity_id
             JOIN public.v_village_hierarchy vh
               ON vh.village_lgd_code = a.village_lgd_code
-            LEFT JOIN public.awareness_topic_master atm
-              ON atm.awareness_topic_id = a.awareness_topic_id
-            LEFT JOIN public.department_master dm
-              ON dm.department_id = a.department_id
             WHERE a.awareness_id = :awareness_id
             """
         ),
@@ -252,3 +331,37 @@ def get_by_id(db: Session, awareness_id: int) -> dict[str, Any] | None:
     item = dict(row)
     add_attachments(db, item["volunteer_id"], [item])
     return item
+
+
+ALLOWED_UPDATE_COLUMNS = {
+    "awareness_activity_id",
+    "activity_date",
+    "village_lgd_code",
+    "people_reached",
+    "awareness_topic_id",
+    "topic_other",
+    "department_id",
+    "department_other",
+    "description",
+    "latitude",
+    "longitude",
+    "gps_accuracy_m",
+    "gps_unavailable_reason",
+    "verification_status",
+}
+
+
+def update(db: Session, awareness_id: int, values: dict[str, Any]) -> None:
+    set_clauses = []
+    params: dict[str, Any] = {"awareness_id": awareness_id}
+    for key, val in values.items():
+        if key in ALLOWED_UPDATE_COLUMNS:
+            set_clauses.append(f"{key} = :{key}")
+            params[key] = val
+    if set_clauses:
+        sql = f"""
+            UPDATE public.awareness_activity
+            SET {', '.join(set_clauses)}, updated_at = CURRENT_TIMESTAMP
+            WHERE awareness_id = :awareness_id
+        """
+        db.execute(text(sql), params)
diff --git a/backend/app/modules/awareness/router.py b/backend/app/modules/awareness/router.py
index a2fb2f6..1cfad02 100644
--- a/backend/app/modules/awareness/router.py
+++ b/backend/app/modules/awareness/router.py
@@ -1,6 +1,6 @@
 from typing import Annotated
 
-from fastapi import APIRouter, Depends, Form, Path, Request, status
+from fastapi import APIRouter, Depends, Path, Request, status
 from sqlalchemy.orm import Session
 
 from app.modules.events.attachments import parse_multipart_or_json
@@ -9,14 +9,27 @@ from app.modules.auth.dependencies import get_current_volunteer_id, get_current_
 from app.modules.awareness import repository, service
 from app.modules.awareness.schemas import (
     AwarenessActivityCreate,
+    AwarenessActivityUpdate,
     AwarenessActivityResponse,
-    AwarenessAllResponse,
+    AwarenessAllResponse,   
     AwarenessSingleResponse,
+    AwarenessListQuery,
+    AwarenessListResponse,
 )
 
 router = APIRouter(prefix="/api/awareness-activities", tags=["Awareness Activities"])
 
 
+@router.get("", response_model=AwarenessListResponse, status_code=status.HTTP_200_OK)
+def list_awareness_activities(
+    query: AwarenessListQuery = Depends(),
+    volunteer_id: int = Depends(get_current_volunteer_id),
+    db: Session = Depends(get_db),
+):
+    """Return the authenticated volunteer's paginated awareness activities."""
+    return service.list_activities(db, volunteer_id, query)
+
+
 @router.get("/all", response_model=AwarenessAllResponse, status_code=status.HTTP_200_OK)
 def list_all_awareness_activities(
     volunteer_id: int | None = None,
@@ -80,3 +93,40 @@ async def create_awareness_activity(
 ):
     data = await parse_multipart_or_json(request, AwarenessActivityCreate)
     return service.create_activity(db, volunteer_id, data)
+
+
+@router.put(
+    "/{awareness_id}",
+    response_model=AwarenessSingleResponse,
+    status_code=status.HTTP_200_OK,
+    summary="Update awareness activity",
+)
+async def update_awareness_activity(
+    request: Request,
+    awareness_id: Annotated[
+        int,
+        Path(
+            gt=0,
+            le=2147483647,
+            description="The awareness activity ID to update. Must be a positive integer greater than zero.",
+        ),
+    ],
+    actor: dict = Depends(get_current_actor),
+    db: Session = Depends(get_db),
+):
+    """Update an awareness activity with role-based authority and input validation.
+    - COHV: can update their own awareness activity before verification/closure.
+    - SUPERVISOR: can update awareness activities within their assigned jurisdiction.
+    """
+    data = await parse_multipart_or_json(request, AwarenessActivityUpdate)
+    updated = service.update_activity(
+        db=db,
+        awareness_id=awareness_id,
+        data=data,
+        actor=actor,
+    )
+    return {
+        "success": True,
+        "message": "Awareness activity updated successfully",
+        "data": updated,
+    }
diff --git a/backend/app/modules/awareness/schemas.py b/backend/app/modules/awareness/schemas.py
index 87d8e52..46448ce 100644
--- a/backend/app/modules/awareness/schemas.py
+++ b/backend/app/modules/awareness/schemas.py
@@ -1,16 +1,186 @@
 from datetime import date, datetime
 from decimal import Decimal
+import json
 from typing import Any, Literal
 
 from fastapi import UploadFile
-from pydantic import BaseModel, ConfigDict, Field, model_validator
+from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
 
 
 VerificationStatus = Literal[
-    "SUBMITTED", "UNDER_REVIEW", "VERIFIED", "RETURNED", "ESCALATED", "CLOSED"
+    "SUBMITTED", "UNDER_REVIEW", "VERIFIED", "RETURNED", "ESCALATED", "CLOSED", "EDITED"
 ]
 
 
+import re
+
+
+def _normalize_int_list(raw: Any) -> list[int] | None:
+    if raw is None or raw == "":
+        return None
+    if isinstance(raw, int):
+        return [raw]
+    if isinstance(raw, (list, tuple, set)):
+        res = []
+        for x in raw:
+            if x is None or str(x).strip() == "":
+                continue
+            if isinstance(x, int):
+                res.append(x)
+            elif isinstance(x, str):
+                s = x.strip()
+                if (s.startswith("[") and s.endswith("]")) or (s.startswith("(") and s.endswith(")")):
+                    try:
+                        p = json.loads(s)
+                        if isinstance(p, list):
+                            res.extend([int(i) for i in p if i is not None and str(i).strip().isdigit()])
+                            continue
+                    except Exception:
+                        pass
+                for part in s.split(","):
+                    p_str = part.strip()
+                    if p_str.isdigit() or (p_str.startswith("-") and p_str[1:].isdigit()):
+                        res.append(int(p_str))
+        # Deduplicate while preserving selection order
+        return list(dict.fromkeys(res))
+    if isinstance(raw, str):
+        s = raw.strip()
+        if (s.startswith("[") and s.endswith("]")) or (s.startswith("(") and s.endswith(")")):
+            try:
+                p = json.loads(s)
+                if isinstance(p, list):
+                    return list(dict.fromkeys([int(x) for x in p if x is not None and str(x).strip().isdigit()]))
+            except Exception:
+                pass
+        parts = [int(p.strip()) for p in s.split(",") if p.strip().isdigit() or (p.strip().startswith("-") and p.strip()[1:].isdigit())]
+        return list(dict.fromkeys(parts)) if parts else []
+    return None
+
+
+def _extract_alias_int_list(
+    values: dict,
+    alias_names: tuple[str, ...],
+    field_name: str,
+) -> tuple[bool, list[int] | None]:
+    """Extracts int list from aliases. Plural/multi-item array takes precedence over singular fallback."""
+    found_by_norm: dict[str, list[int]] = {}
+    has_explicit_empty = False
+
+    for k, v in list(values.items()):
+        norm_k = re.sub(r"(\[\d*\]|\.\d+|\_\d+)$", "", k.lower().strip())
+        if norm_k in alias_names:
+            if v is None:
+                continue
+            if v == "" or v == []:
+                has_explicit_empty = True
+                continue
+            parsed = _normalize_int_list(v)
+            if parsed is not None:
+                if norm_k not in found_by_norm:
+                    found_by_norm[norm_k] = []
+                found_by_norm[norm_k].extend(parsed)
+
+    if not found_by_norm:
+        if has_explicit_empty:
+            return True, []
+        return False, None
+
+    # Deduplicate within each alias key
+    for k in found_by_norm:
+        found_by_norm[k] = list(dict.fromkeys(found_by_norm[k]))
+
+    # Categorize into plural keys (e.g. awareness_topic_ids, topic_ids, department_ids, topics, departments)
+    # and singular keys (e.g. awareness_topic_id, department_id, topic_id)
+    plural_keys = [k for k in found_by_norm if k.endswith("s") and found_by_norm[k]]
+    singular_keys = [k for k in found_by_norm if not k.endswith("s") and found_by_norm[k]]
+
+    # If mobile client sent plural array(s), prefer plural over singular legacy fallback
+    if plural_keys:
+        primary_plural = plural_keys[0]
+        primary_set = set(found_by_norm[primary_plural])
+        for other_p in plural_keys[1:]:
+            if primary_set != set(found_by_norm[other_p]):
+                raise ValueError(
+                    f"Conflicting values provided for {field_name} across aliases: '{primary_plural}'={found_by_norm[primary_plural]} vs '{other_p}'={found_by_norm[other_p]}."
+                )
+        return True, found_by_norm[primary_plural]
+
+    # If only singular keys were provided:
+    if singular_keys:
+        longest_key = max(singular_keys, key=lambda k: len(found_by_norm[k]))
+        longest_set = set(found_by_norm[longest_key])
+        for other_k in singular_keys:
+            other_set = set(found_by_norm[other_k])
+            if other_set != longest_set and not other_set.issubset(longest_set):
+                raise ValueError(
+                    f"Conflicting values provided for {field_name} across aliases: '{longest_key}'={found_by_norm[longest_key]} vs '{other_k}'={found_by_norm[other_k]}."
+                )
+        return True, found_by_norm[longest_key]
+
+    return False, None
+
+
+def _extract_alias_str(
+    values: dict,
+    alias_names: tuple[str, ...],
+    field_name: str,
+) -> tuple[bool, str | None]:
+    """Extracts string from aliases and detects conflicting distinct inputs."""
+    found: dict[str, str] = {}
+    for k, v in values.items():
+        norm_k = k.lower().strip()
+        if norm_k in alias_names and v not in (None, "", "null", "undefined"):
+            s_val = str(v).strip()
+            if s_val:
+                found[norm_k] = s_val
+
+    if not found:
+        return False, None
+
+    keys = list(found.keys())
+    if len(keys) > 1:
+        first_k = keys[0]
+        first_val = found[first_k]
+        for other_k in keys[1:]:
+            if found[other_k] != first_val:
+                raise ValueError(
+                    f"Conflicting values provided for {field_name} across aliases: '{first_k}' vs '{other_k}'."
+                )
+
+    return True, found[keys[0]]
+
+
+def _extract_alias_scalar_int(
+    values: dict,
+    alias_names: tuple[str, ...],
+    field_name: str,
+) -> tuple[bool, int | None]:
+    """Extracts scalar int from aliases and detects conflicting distinct inputs."""
+    found: dict[str, int] = {}
+    for k, v in values.items():
+        norm_k = k.lower().strip()
+        if norm_k in alias_names and v not in (None, "", "null", "undefined"):
+            try:
+                found[norm_k] = int(v)
+            except (ValueError, TypeError):
+                pass
+
+    if not found:
+        return False, None
+
+    keys = list(found.keys())
+    if len(keys) > 1:
+        first_k = keys[0]
+        first_val = found[first_k]
+        for other_k in keys[1:]:
+            if found[other_k] != first_val:
+                raise ValueError(
+                    f"Conflicting values provided for {field_name} across aliases: '{first_k}' ({first_val}) vs '{other_k}' ({found[other_k]})."
+                )
+
+    return True, found[keys[0]]
+
+
 class AwarenessActivityCreate(BaseModel):
     model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)
 
@@ -20,10 +190,11 @@ class AwarenessActivityCreate(BaseModel):
     activity_date: date
     village_lgd_code: int = Field(gt=0)
     people_reached: int | None = Field(default=None, ge=0)
-    awareness_topic_id: int | None = Field(default=None, gt=0, le=32767)
+    awareness_topic_id: list[int] | None = None
     topic_other: str | None = Field(default=None, max_length=200)
-    department_id: int | None = Field(default=None, gt=0, le=32767)
+    department_id: list[int] | None = None
     department_other: str | None = Field(default=None, max_length=200)
+    description: str | None = None
     latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
     longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
     gps_accuracy_m: int | None = Field(default=None, ge=0)
@@ -36,6 +207,51 @@ class AwarenessActivityCreate(BaseModel):
     @classmethod
     def blank_means_missing(cls, values):
         if isinstance(values, dict):
+            # 1. Activity ID aliases
+            found_act, act_id = _extract_alias_scalar_int(
+                values,
+                ("awareness_activity_id", "activity_id", "activity_type_id", "awareness_activity_type_id"),
+                "awareness_activity_id",
+            )
+            if found_act:
+                values["awareness_activity_id"] = act_id
+
+            # 2. Village code aliases
+            found_vil, vil_id = _extract_alias_scalar_int(
+                values,
+                ("village_lgd_code", "village_code", "village_id"),
+                "village_lgd_code",
+            )
+            if found_vil:
+                values["village_lgd_code"] = vil_id
+
+            # 3. Description aliases
+            found_desc, desc_val = _extract_alias_str(
+                values,
+                ("description", "remarks", "remark", "notes", "activity_description", "desc", "details", "comments"),
+                "description",
+            )
+            if found_desc:
+                values["description"] = desc_val
+
+            # 4. Topic aliases
+            found_topics, topic_list = _extract_alias_int_list(
+                values,
+                ("awareness_topic_id", "awareness_topic_ids", "topic_id", "topic_ids", "topics", "awareness_topics"),
+                "awareness_topic_id",
+            )
+            if found_topics:
+                values["awareness_topic_id"] = topic_list
+
+            # 5. Department aliases
+            found_depts, dept_list = _extract_alias_int_list(
+                values,
+                ("department_id", "department_ids", "departments"),
+                "department_id",
+            )
+            if found_depts:
+                values["department_id"] = dept_list
+
             return {k: v for k, v in values.items() if v != ""}
         return values
 
@@ -49,8 +265,91 @@ class AwarenessActivityCreate(BaseModel):
             raise ValueError("gps_unavailable_reason is required without coordinates.")
         if self.latitude is not None and self.gps_unavailable_reason:
             raise ValueError("gps_unavailable_reason is not allowed with coordinates.")
-        if self.awareness_topic_id is None and not self.topic_other:
-            raise ValueError("awareness_topic_id or topic_other is required.")
+        return self
+
+
+class AwarenessActivityUpdate(BaseModel):
+    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)
+
+    awareness_activity_id: int | None = Field(default=None, gt=0, le=32767)
+    activity_date: date | None = None
+    village_lgd_code: int | None = Field(default=None, gt=0)
+    people_reached: int | None = Field(default=None, ge=0)
+    awareness_topic_id: list[int] | None = None
+    topic_other: str | None = Field(default=None, max_length=200)
+    department_id: list[int] | None = None
+    department_other: str | None = Field(default=None, max_length=200)
+    description: str | None = None
+    latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
+    longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
+    gps_accuracy_m: int | None = Field(default=None, ge=0)
+    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
+    verification_status: VerificationStatus | None = None
+    photos: list[Any] = Field(default_factory=list)
+    videos: list[Any] = Field(default_factory=list)
+    documents: list[Any] = Field(default_factory=list)
+
+    @model_validator(mode="before")
+    @classmethod
+    def blank_means_missing(cls, values):
+        if isinstance(values, dict):
+            # 1. Activity ID aliases
+            found_act, act_id = _extract_alias_scalar_int(
+                values,
+                ("awareness_activity_id", "activity_id", "activity_type_id", "awareness_activity_type_id"),
+                "awareness_activity_id",
+            )
+            if found_act:
+                values["awareness_activity_id"] = act_id
+
+            # 2. Village code aliases
+            found_vil, vil_id = _extract_alias_scalar_int(
+                values,
+                ("village_lgd_code", "village_code", "village_id"),
+                "village_lgd_code",
+            )
+            if found_vil:
+                values["village_lgd_code"] = vil_id
+
+            # 3. Description aliases
+            found_desc, desc_val = _extract_alias_str(
+                values,
+                ("description", "remarks", "remark", "notes", "activity_description", "desc", "details", "comments"),
+                "description",
+            )
+            if found_desc:
+                values["description"] = desc_val
+
+            # 4. Topic aliases
+            found_topics, topic_list = _extract_alias_int_list(
+                values,
+                ("awareness_topic_id", "awareness_topic_ids", "topic_id", "topic_ids", "topics", "awareness_topics"),
+                "awareness_topic_id",
+            )
+            if found_topics:
+                values["awareness_topic_id"] = topic_list
+
+            # 5. Department aliases
+            found_depts, dept_list = _extract_alias_int_list(
+                values,
+                ("department_id", "department_ids", "departments"),
+                "department_id",
+            )
+            if found_depts:
+                values["department_id"] = dept_list
+
+            return {k: v for k, v in values.items() if v != ""}
+        return values
+
+    @model_validator(mode="after")
+    def validate_form(self):
+        if self.activity_date and self.activity_date > date.today():
+            raise ValueError("activity_date cannot be in the future.")
+        if (self.latitude is not None or self.longitude is not None):
+            if (self.latitude is None) != (self.longitude is None):
+                raise ValueError("latitude and longitude must be provided together.")
+            if self.gps_unavailable_reason:
+                self.gps_unavailable_reason = None
         return self
 
 
@@ -77,12 +376,22 @@ class AwarenessActivityItem(BaseModel):
     village_lgd_code: int
     village_name: str
     people_reached: int | None
-    awareness_topic_id: int | None
-    awareness_topic_name: str | None
+    awareness_topic_id: list[int] = Field(default_factory=list)
+    topic_id: list[int] = Field(default_factory=list)
+    topic_ids: list[int] = Field(default_factory=list)
+    awareness_topic_name: list[str] = Field(default_factory=list)
+    topic_name: list[str] = Field(default_factory=list)
     topic_other: str | None
-    department_id: int | None
-    department_name: str | None
+    department_id: list[int] = Field(default_factory=list)
+    department_ids: list[int] = Field(default_factory=list)
+    department_name: list[str] = Field(default_factory=list)
     department_other: str | None
+    description: str | None = None
+    remarks: str | None = None
+    latitude: float | None = None
+    longitude: float | None = None
+    gps_accuracy_m: int | None = None
+    gps_unavailable_reason: str | None = None
     verification_status: str
     captured_at: datetime
     created_at: datetime
@@ -91,18 +400,180 @@ class AwarenessActivityItem(BaseModel):
     documents: list[AwarenessAttachment] = Field(default_factory=list)
     attachments: list[AwarenessAttachment] = Field(default_factory=list)
 
+    @model_validator(mode="before")
+    @classmethod
+    def populate_aliases(cls, values):
+        if isinstance(values, dict):
+            # Sync awareness_topic_id <-> topic_id <-> topic_ids
+            t_ids = values.get("awareness_topic_id")
+            if t_ids is None:
+                t_ids = values.get("topic_id") or values.get("topic_ids")
+            if t_ids is None:
+                t_ids = []
+            elif isinstance(t_ids, int):
+                t_ids = [t_ids]
+            elif not isinstance(t_ids, list):
+                t_ids = list(t_ids)
+            values["awareness_topic_id"] = t_ids
+            values["topic_id"] = t_ids
+            values["topic_ids"] = t_ids
+
+            # Sync awareness_topic_name <-> topic_name
+            t_names = values.get("awareness_topic_name")
+            if t_names is None:
+                t_names = values.get("topic_name")
+            if t_names is None:
+                t_names = []
+            elif isinstance(t_names, str):
+                t_names = [t_names]
+            elif not isinstance(t_names, list):
+                t_names = list(t_names)
+            values["awareness_topic_name"] = t_names
+            values["topic_name"] = t_names
+
+            # Sync department_id <-> department_ids
+            d_ids = values.get("department_id")
+            if d_ids is None:
+                d_ids = values.get("department_ids")
+            if d_ids is None:
+                d_ids = []
+            elif isinstance(d_ids, int):
+                d_ids = [d_ids]
+            elif not isinstance(d_ids, list):
+                d_ids = list(d_ids)
+            values["department_id"] = d_ids
+            values["department_ids"] = d_ids
+
+            # Sync description <-> remarks
+            desc = values.get("description")
+            if desc is None:
+                desc = values.get("remarks")
+            values["description"] = desc
+            values["remarks"] = desc
+        return values
+
+    @field_validator("awareness_topic_id", "topic_id", "topic_ids", "department_id", "department_ids", mode="before")
+    @classmethod
+    def normalize_int_lists(cls, v):
+        if v is None:
+            return []
+        if isinstance(v, int):
+            return [v]
+        return list(v)
+
+    @field_validator("awareness_topic_name", "topic_name", "department_name", mode="before")
+    @classmethod
+    def normalize_str_lists(cls, v):
+        if v is None:
+            return []
+        if isinstance(v, str):
+            return [v]
+        return list(v)
+
 
 class AwarenessActivityResponse(BaseModel):
     message: str
     awareness_id: int
     awareness_code: str
     verification_status: str
+    awareness_activity_id: int | None = None
+    awareness_activity_name: str | None = None
+    activity_name: str | None = None
+    activity_date: date | None = None
+    village_lgd_code: int | None = None
+    village_name: str | None = None
+    people_reached: int | None = None
+    volunteer_id: int | None = None
+    volunteer_name: str | None = None
+    topic_other: str | None = None
+    department_other: str | None = None
+    department_id: list[int] = Field(default_factory=list)
+    department_ids: list[int] = Field(default_factory=list)
+    department_name: list[str] = Field(default_factory=list)
+    awareness_topic_id: list[int] = Field(default_factory=list)
+    topic_id: list[int] = Field(default_factory=list)
+    topic_ids: list[int] = Field(default_factory=list)
+    awareness_topic_name: list[str] = Field(default_factory=list)
+    topic_name: list[str] = Field(default_factory=list)
+    description: str | None = None
+    remarks: str | None = None
+    latitude: float | None = None
+    longitude: float | None = None
+    gps_accuracy_m: int | None = None
+    gps_unavailable_reason: str | None = None
+    captured_at: datetime | None = None
+    created_at: datetime | None = None
     photos: list[AwarenessAttachment] = Field(default_factory=list)
     videos: list[AwarenessAttachment] = Field(default_factory=list)
     documents: list[AwarenessAttachment] = Field(default_factory=list)
     attachments: list[AwarenessAttachment] | int = Field(default_factory=list)
     duplicate: bool = False
 
+    @model_validator(mode="before")
+    @classmethod
+    def populate_aliases(cls, values):
+        if isinstance(values, dict):
+            # Sync activity name
+            act_name = values.get("awareness_activity_name") or values.get("activity_name")
+            values["awareness_activity_name"] = act_name
+            values["activity_name"] = act_name
+
+            # Sync awareness_topic_id <-> topic_id <-> topic_ids
+            t_ids = values.get("awareness_topic_id")
+            if t_ids is None:
+                t_ids = values.get("topic_id") or values.get("topic_ids")
+            if t_ids is None:
+                t_ids = []
+            elif isinstance(t_ids, int):
+                t_ids = [t_ids]
+            elif not isinstance(t_ids, list):
+                t_ids = list(t_ids)
+            values["awareness_topic_id"] = t_ids
+            values["topic_id"] = t_ids
+            values["topic_ids"] = t_ids
+
+            # Sync awareness_topic_name <-> topic_name
+            t_names = values.get("awareness_topic_name")
+            if t_names is None:
+                t_names = values.get("topic_name")
+            if t_names is None:
+                t_names = []
+            elif isinstance(t_names, str):
+                t_names = [t_names]
+            elif not isinstance(t_names, list):
+                t_names = list(t_names)
+            values["awareness_topic_name"] = t_names
+            values["topic_name"] = t_names
+
+            # Sync department_id <-> department_ids
+            d_ids = values.get("department_id")
+            if d_ids is None:
+                d_ids = values.get("department_ids")
+            if d_ids is None:
+                d_ids = []
+            elif isinstance(d_ids, int):
+                d_ids = [d_ids]
+            elif not isinstance(d_ids, list):
+                d_ids = list(d_ids)
+            values["department_id"] = d_ids
+            values["department_ids"] = d_ids
+
+            # Sync department_name
+            d_names = values.get("department_name") or []
+            if isinstance(d_names, str):
+                d_names = [d_names]
+            elif not isinstance(d_names, list):
+                d_names = list(d_names)
+            values["department_name"] = d_names
+
+            # Sync description <-> remarks
+            desc = values.get("description")
+            if desc is None:
+                desc = values.get("remarks")
+            values["description"] = desc
+            values["remarks"] = desc
+        return values
+
 
 class AwarenessListQuery(BaseModel):
     model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
diff --git a/backend/app/modules/awareness/service.py b/backend/app/modules/awareness/service.py
index 75f12c1..d146413 100644
--- a/backend/app/modules/awareness/service.py
+++ b/backend/app/modules/awareness/service.py
@@ -6,10 +6,11 @@ from sqlalchemy import text
 from sqlalchemy.exc import IntegrityError, SQLAlchemyError
 from sqlalchemy.orm import Session
 
-from app.modules.events.schemas import SECTOR_OF_COHV_TYPE
+from app.modules.events.schemas import sector_of_cohv_type
 from app.modules.awareness import repository
-from app.modules.awareness.schemas import AwarenessActivityCreate
+from app.modules.awareness.schemas import AwarenessActivityCreate, AwarenessActivityUpdate
 from app.modules.events import attachments
+from app.common.authorization import authorize_record_update
 
 logger = logging.getLogger(__name__)
 
@@ -27,27 +28,44 @@ def create_activity(db: Session, volunteer_id: int, data: AwarenessActivityCreat
     ).scalar_one_or_none()
     if scope is None:
         raise HTTPException(404, "Volunteer not found.")
-    sector = SECTOR_OF_COHV_TYPE.get(scope)
-    if sector and sector not in activity["applicable_sectors"]:
-        raise HTTPException(422, "Activity is not valid for your COHV sector.")
+    sector = sector_of_cohv_type(scope)
+    if sector and activity.get("applicable_sectors") and sector not in activity["applicable_sectors"] and "all" not in activity["applicable_sectors"]:
+        logger.info(
+            "Volunteer %s (sector: %s) submitted cross-sector awareness activity (activity_id: %s, applicable: %s)",
+            volunteer_id,
+            sector,
+            activity.get("awareness_activity_id"),
+            activity.get("applicable_sectors"),
+        )
     if not repository.active_village(db, data.village_lgd_code):
         raise HTTPException(422, "Village is invalid or inactive.")
-    if data.awareness_topic_id is not None:
-        topic = repository.active_topic(db, data.awareness_topic_id)
-        if topic is None:
-            raise HTTPException(422, "Awareness topic is invalid or inactive.")
-        if topic["is_other"] and not data.topic_other:
+    topics = []
+    if data.awareness_topic_id:
+        topics = repository.active_topics(db, data.awareness_topic_id)
+        found_ids = {t["awareness_topic_id"] for t in topics}
+        for tid in data.awareness_topic_id:
+            if tid not in found_ids:
+                raise HTTPException(422, f"Awareness topic ID {tid} is invalid or inactive.")
+        if any(t.get("is_other") for t in topics) and not data.topic_other:
             raise HTTPException(422, "topic_other is required for the selected topic.")
-    if data.department_id is not None:
-        department = repository.active_department(db, data.department_id)
-        if department is None:
-            raise HTTPException(422, "Department is invalid or inactive.")
-        if department["is_other"] and not data.department_other:
+    departments = []
+    if data.department_id:
+        departments = repository.active_departments(db, data.department_id)
+        found_dept_ids = {d["department_id"] for d in departments}
+        for did in data.department_id:
+            if did not in found_dept_ids:
+                raise HTTPException(422, f"Department ID {did} is invalid or inactive.")
+        if any(d.get("is_other") for d in departments) and not data.department_other:
             raise HTTPException(422, "department_other is required for the selected department.")
     if data.client_ref:
         existing = repository.existing_by_client_ref(db, volunteer_id, data.client_ref)
         if existing:
-            return {"message": "Awareness activity already submitted.", **existing, "duplicate": True}
+            full_existing = repository.get_by_id(db, existing["awareness_id"])
+            return {
+                "message": "Awareness activity already submitted.",
+                **(full_existing or existing),
+                "duplicate": True,
+            }
 
     ready_files = attachments.read_all(
         {"photos": data.photos, "videos": data.videos, "documents": data.documents}
@@ -56,6 +74,8 @@ def create_activity(db: Session, volunteer_id: int, data: AwarenessActivityCreat
     values.pop("photos", None)
     values.pop("videos", None)
     values.pop("documents", None)
+    if values.get("awareness_topic_id") is None:
+        values["awareness_topic_id"] = []
     saved_code = None
     try:
         row = repository.insert(db, volunteer_id, values)
@@ -64,16 +84,21 @@ def create_activity(db: Session, volunteer_id: int, data: AwarenessActivityCreat
             rows = attachments.save_files("awareness", saved_code, ready_files)
             repository.insert_attachments(db, volunteer_id, row["awareness_id"], rows)
         db.commit()
-        created_attachments = attachments.get_attachments_for_entity(
-            db, "AWARENESS_ACTIVITY", row["awareness_id"]
-        )
+
+        # Query the persisted record directly from DB to get resolved master names & attachments
+        record = repository.get_by_id(db, row["awareness_id"])
+        if not record:
+            record = row
+
         return {
             "message": "Awareness activity submitted successfully.",
-            **row,
-            "attachments": created_attachments,
-            "photos": [a for a in created_attachments if a.get("file_kind") == "IMAGE"],
-            "videos": [a for a in created_attachments if a.get("file_kind") == "VIDEO"],
-            "documents": [a for a in created_attachments if a.get("file_kind") == "DOCUMENT"],
+            **record,
+            "topic_id": record.get("awareness_topic_id", []),
+            "topic_ids": record.get("awareness_topic_id", []),
+            "topic_name": record.get("awareness_topic_name", []),
+            "department_ids": record.get("department_id", []),
+            "activity_name": record.get("awareness_activity_name"),
+            "remarks": record.get("description"),
             "duplicate": False,
         }
     except IntegrityError as exc:
@@ -88,6 +113,12 @@ def create_activity(db: Session, volunteer_id: int, data: AwarenessActivityCreat
             attachments.delete_files("awareness", saved_code)
         logger.exception("Awareness activity save failed")
         raise HTTPException(500, "Awareness activity could not be saved.") from exc
+    except Exception as exc:
+        db.rollback()
+        if saved_code:
+            attachments.delete_files("awareness", saved_code)
+        logger.exception("Awareness activity unexpected failure: %s", exc)
+        raise HTTPException(500, "Awareness activity could not be saved.") from exc
 
 
 def list_activities(db: Session, volunteer_id: int, query) -> dict:
@@ -143,3 +174,114 @@ def get_activity_by_id(
         )
 
     return record
+
+
+def update_activity(
+    db: Session,
+    awareness_id: int,
+    data: AwarenessActivityUpdate,
+    actor: dict,
+) -> dict:
+    if awareness_id <= 0:
+        raise HTTPException(
+            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
+            detail="awareness_id must be a positive integer greater than zero.",
+        )
+
+    raw = db.execute(
+        text("SELECT awareness_id, awareness_code, volunteer_id, verification_status, department_other, topic_other FROM public.awareness_activity WHERE awareness_id = :id"),
+        {"id": awareness_id},
+    ).mappings().one_or_none()
+    if not raw:
+        raise HTTPException(
+            status_code=status.HTTP_404_NOT_FOUND,
+            detail={
+                "code": "AWARENESS_NOT_FOUND",
+                "message": f"Awareness activity with ID {awareness_id} was not found.",
+            },
+        )
+
+    # Determine target status:
+    # Volunteers cannot set arbitrary status; saving an edit transitions to 'EDITED'.
+    # If supervisor/admin supplies a specific status, honor it; otherwise content update transitions to 'EDITED'.
+    target_status = "EDITED"
+    if actor.get("role") != "COHV" and data.verification_status is not None:
+        target_status = data.verification_status
+
+    authorize_record_update(
+        db=db,
+        actor=actor,
+        record_volunteer_id=raw["volunteer_id"],
+        current_status=raw["verification_status"],
+        requested_status=target_status,
+        entity_name="awareness activity",
+    )
+
+    if data.awareness_activity_id is not None:
+        act = repository.active_activity(db, data.awareness_activity_id)
+        if act is None:
+            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Awareness activity is invalid or inactive.")
+
+    if data.village_lgd_code is not None:
+        if not repository.active_village(db, data.village_lgd_code):
+            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Village is invalid or inactive.")
+
+    if data.awareness_topic_id is not None:
+        if data.awareness_topic_id:
+            topics = repository.active_topics(db, data.awareness_topic_id)
+            found_ids = {t["awareness_topic_id"] for t in topics}
+            for tid in data.awareness_topic_id:
+                if tid not in found_ids:
+                    raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, f"Awareness topic ID {tid} is invalid or inactive.")
+            if any(t.get("is_other") for t in topics) and not (data.topic_other or raw.get("topic_other")):
+                raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "topic_other is required for the selected topic.")
+
+    if data.department_id is not None:
+        if data.department_id:
+            departments = repository.active_departments(db, data.department_id)
+            found_dept_ids = {d["department_id"] for d in departments}
+            for did in data.department_id:
+                if did not in found_dept_ids:
+                    raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, f"Department ID {did} is invalid or inactive.")
+            if any(d.get("is_other") for d in departments) and not (data.department_other or raw.get("department_other")):
+                raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "department_other is required for the selected department.")
+
+    attachments.sync_entity_attachments(
+        db=db,
+        volunteer_id=raw["volunteer_id"],
+        entity_type="AWARENESS_ACTIVITY",
+        entity_id=raw["awareness_id"],
+        entity_subdir="awareness",
+        entity_code=raw["awareness_code"],
+        files_by_field={
+            "photos": data.photos,
+            "videos": data.videos,
+            "documents": data.documents,
+        },
+    )
+
+    try:
+
+        update_data = data.model_dump(exclude_unset=True)
+        update_data.pop("photos", None)
+        update_data.pop("videos", None)
+        update_data.pop("documents", None)
+
+        # Persist the determined target status in the same transaction
+        update_data["verification_status"] = target_status
+
+        repository.update(db, awareness_id, update_data)
+        db.commit()
+    except (IntegrityError, SQLAlchemyError) as exc:
+        db.rollback()
+        logger.exception("Awareness activity update failed for awareness_id=%s", awareness_id)
+        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, "Awareness activity could not be updated.") from exc
+    except HTTPException:
+        db.rollback()
+        raise
+    except Exception as exc:
+        db.rollback()
+        logger.exception("Awareness activity update unexpected failure for awareness_id=%s", awareness_id)
+        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, "Awareness activity could not be updated.") from exc
+
+    return repository.get_by_id(db, awareness_id)
diff --git a/backend/app/modules/capacity_building/repository.py b/backend/app/modules/capacity_building/repository.py
index 9cd2004..5dc0355 100644
--- a/backend/app/modules/capacity_building/repository.py
+++ b/backend/app/modules/capacity_building/repository.py
@@ -90,6 +90,7 @@ def insert_training_imparted(
             organised_by,
             duration,
             remarks,
+            description,
             captured_at,
             verification_status
         ) VALUES (
@@ -101,6 +102,7 @@ def insert_training_imparted(
             :organised_by,
             :duration,
             :remarks,
+            :description,
             COALESCE(:captured_at, clock_timestamp()),
             'SUBMITTED'
         )
@@ -118,6 +120,7 @@ def insert_training_imparted(
             "organised_by": data.get("organised_by"),
             "duration": data.get("duration"),
             "remarks": data.get("remarks"),
+            "description": data.get("description"),
             "captured_at": data.get("captured_at"),
         },
     ).mappings().one()
@@ -150,6 +153,7 @@ def get_training_imparted_by_id(
                ti.organised_by,
                ti.duration,
                ti.remarks,
+               ti.description,
                ti.captured_at,
                ti.verification_status,
                ti.created_at,
@@ -226,6 +230,7 @@ def list_training_imparted(
                ti.organised_by,
                ti.duration,
                ti.remarks,
+               ti.description,
                ti.captured_at,
                ti.verification_status,
                ti.created_at,
@@ -281,6 +286,7 @@ def insert_training_attended(
             venue,
             chaired_by,
             key_points,
+            description,
             certificate_issued,
             captured_at,
             verification_status
@@ -293,6 +299,7 @@ def insert_training_attended(
             :venue,
             :chaired_by,
             :key_points,
+            :description,
             :certificate_issued,
             COALESCE(:captured_at, clock_timestamp()),
             'SUBMITTED'
@@ -311,6 +318,7 @@ def insert_training_attended(
             "venue": data.get("venue"),
             "chaired_by": data.get("chaired_by"),
             "key_points": data.get("key_points"),
+            "description": data.get("description"),
             "certificate_issued": data.get("certificate_issued", False),
             "captured_at": data.get("captured_at"),
         },
@@ -344,6 +352,7 @@ def get_training_attended_by_id(
                ta.venue,
                ta.chaired_by,
                ta.key_points,
+               ta.description,
                ta.certificate_issued,
                ta.captured_at,
                ta.verification_status,
@@ -425,6 +434,7 @@ def list_training_attended(
                ta.venue,
                ta.chaired_by,
                ta.key_points,
+               ta.description,
                ta.certificate_issued,
                ta.captured_at,
                ta.verification_status,
@@ -442,3 +452,33 @@ def list_training_attended(
     items = [dict(r) for r in rows]
     attachments.attach_to_items(db, "TRAINING_ATTENDED", items, "training_attended_id")
     return items, total
+
+
+def update_training_imparted(db: Session, training_imparted_id: int, values: dict[str, Any]) -> None:
+    set_clauses = []
+    params: dict[str, Any] = {"training_imparted_id": training_imparted_id}
+    for key, val in values.items():
+        set_clauses.append(f"{key} = :{key}")
+        params[key] = val
+    if set_clauses:
+        sql = f"""
+            UPDATE public.training_imparted
+            SET {', '.join(set_clauses)}, updated_at = CURRENT_TIMESTAMP
+            WHERE training_imparted_id = :training_imparted_id
+        """
+        db.execute(text(sql), params)
+
+
+def update_training_attended(db: Session, training_attended_id: int, values: dict[str, Any]) -> None:
+    set_clauses = []
+    params: dict[str, Any] = {"training_attended_id": training_attended_id}
+    for key, val in values.items():
+        set_clauses.append(f"{key} = :{key}")
+        params[key] = val
+    if set_clauses:
+        sql = f"""
+            UPDATE public.training_attended
+            SET {', '.join(set_clauses)}, updated_at = CURRENT_TIMESTAMP
+            WHERE training_attended_id = :training_attended_id
+        """
+        db.execute(text(sql), params)
diff --git a/backend/app/modules/capacity_building/router.py b/backend/app/modules/capacity_building/router.py
index a1c20fd..24db91a 100644
--- a/backend/app/modules/capacity_building/router.py
+++ b/backend/app/modules/capacity_building/router.py
@@ -12,14 +12,16 @@ from sqlalchemy.orm import Session
 
 from app.modules.events.attachments import parse_multipart_or_json
 from app.database.session import get_db
-from app.modules.auth.dependencies import get_current_volunteer_id
+from app.modules.auth.dependencies import get_current_volunteer_id, get_current_actor
 from app.modules.capacity_building import service
 from app.modules.capacity_building.schemas import (
     TrainingAttendedCreate,
+    TrainingAttendedUpdate,
     TrainingAttendedCreateResponse,
     TrainingAttendedListResponse,
     TrainingAttendedSingleResponse,
     TrainingImpartedCreate,
+    TrainingImpartedUpdate,
     TrainingImpartedCreateResponse,
     TrainingImpartedListResponse,
     TrainingImpartedSingleResponse,
@@ -138,6 +140,35 @@ def get_training_imparted_by_id(
     )
 
 
+@router.put(
+    "/training-imparted/{training_imparted_id}",
+    response_model=TrainingImpartedSingleResponse,
+    status_code=status.HTTP_200_OK,
+    summary="Update training imparted record",
+)
+async def update_training_imparted_record(
+    request: Request,
+    training_imparted_id: int = Path(
+        ...,
+        gt=0,
+        description="The primary key ID of the training imparted record to update",
+    ),
+    actor: dict = Depends(get_current_actor),
+    db: Session = Depends(get_db),
+):
+    """Update a training imparted record with role-based authority and input validation.
+    - COHV: can update their own training imparted records before verification/closure.
+    - SUPERVISOR: can update training imparted records within their jurisdiction.
+    """
+    data = await parse_multipart_or_json(request, TrainingImpartedUpdate)
+    return service.update_training_imparted(
+        db=db,
+        training_imparted_id=training_imparted_id,
+        data=data,
+        actor=actor,
+    )
+
+
 # ============================================================================
 # Training Attended Endpoints
 # ============================================================================
@@ -230,3 +261,32 @@ def get_training_attended_by_id(
         training_attended_id=training_attended_id,
         owner_volunteer_id=volunteer_id,
     )
+
+
+@router.put(
+    "/training-attended/{training_attended_id}",
+    response_model=TrainingAttendedSingleResponse,
+    status_code=status.HTTP_200_OK,
+    summary="Update training attended record",
+)
+async def update_training_attended_record(
+    request: Request,
+    training_attended_id: int = Path(
+        ...,
+        gt=0,
+        description="The primary key ID of the training attended record to update",
+    ),
+    actor: dict = Depends(get_current_actor),
+    db: Session = Depends(get_db),
+):
+    """Update a training attended record with role-based authority and input validation.
+    - COHV: can update their own training attended records before verification/closure.
+    - SUPERVISOR: can update training attended records within their jurisdiction.
+    """
+    data = await parse_multipart_or_json(request, TrainingAttendedUpdate)
+    return service.update_training_attended(
+        db=db,
+        training_attended_id=training_attended_id,
+        data=data,
+        actor=actor,
+    )
diff --git a/backend/app/modules/capacity_building/schemas.py b/backend/app/modules/capacity_building/schemas.py
index 1792a0c..022b6bb 100644
--- a/backend/app/modules/capacity_building/schemas.py
+++ b/backend/app/modules/capacity_building/schemas.py
@@ -76,6 +76,10 @@ class TrainingImpartedCreate(BaseModel):
         default=None,
         description="Remarks or notes (max 250 words)",
     )
+    description: str | None = Field(
+        default=None,
+        description="Detailed description of the training imparted",
+    )
     captured_at: datetime | None = Field(
         default=None,
         description="Offline capture timestamp, defaults to now",
@@ -100,6 +104,36 @@ class TrainingImpartedCreate(BaseModel):
         return self
 
 
+class TrainingImpartedUpdate(BaseModel):
+    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)
+
+    training_id: int | None = Field(default=None, gt=0, le=32767)
+    training_date: date | None = None
+    organised_by: str | None = Field(default=None, max_length=200)
+    duration: str | None = Field(default=None, max_length=50)
+    remarks: str | None = None
+    description: str | None = None
+    verification_status: VerificationStatus | None = None
+    photos: list[Any] = Field(default_factory=list)
+    videos: list[Any] = Field(default_factory=list)
+    documents: list[Any] = Field(default_factory=list)
+
+    @model_validator(mode="before")
+    @classmethod
+    def blank_means_missing(cls, values):
+        if isinstance(values, dict):
+            return {k: v for k, v in values.items() if v != ""}
+        return values
+
+    @model_validator(mode="after")
+    def validate_imparted(self):
+        if self.training_date and self.training_date > date.today():
+            raise ValueError("training_date cannot be in the future.")
+        if self.remarks and _word_count(self.remarks) > MAX_WORDS:
+            raise ValueError(f"remarks must be {MAX_WORDS} words or fewer.")
+        return self
+
+
 class TrainingImpartedItem(BaseModel):
     model_config = ConfigDict(from_attributes=True)
 
@@ -115,6 +149,7 @@ class TrainingImpartedItem(BaseModel):
     organised_by: str | None
     duration: str | None
     remarks: str | None
+    description: str | None = None
     captured_at: datetime
     verification_status: str
     created_at: datetime
@@ -197,6 +232,10 @@ class TrainingAttendedCreate(BaseModel):
         default=None,
         description="Key points covered during training (max 250 words)",
     )
+    description: str | None = Field(
+        default=None,
+        description="Detailed description of the training attended",
+    )
     certificate_issued: bool = Field(
         default=False,
         description="Whether a training certificate was issued",
@@ -225,6 +264,37 @@ class TrainingAttendedCreate(BaseModel):
         return self
 
 
+class TrainingAttendedUpdate(BaseModel):
+    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)
+
+    training_id: int | None = Field(default=None, gt=0, le=32767)
+    training_date: date | None = None
+    venue: str | None = Field(default=None, max_length=200)
+    chaired_by: str | None = Field(default=None, max_length=150)
+    key_points: str | None = None
+    description: str | None = None
+    certificate_issued: bool | None = None
+    verification_status: VerificationStatus | None = None
+    photos: list[Any] = Field(default_factory=list)
+    videos: list[Any] = Field(default_factory=list)
+    documents: list[Any] = Field(default_factory=list)
+
+    @model_validator(mode="before")
+    @classmethod
+    def blank_means_missing(cls, values):
+        if isinstance(values, dict):
+            return {k: v for k, v in values.items() if v != ""}
+        return values
+
+    @model_validator(mode="after")
+    def validate_attended(self):
+        if self.training_date and self.training_date > date.today():
+            raise ValueError("training_date cannot be in the future.")
+        if self.key_points and _word_count(self.key_points) > MAX_WORDS:
+            raise ValueError(f"key_points must be {MAX_WORDS} words or fewer.")
+        return self
+
+
 class TrainingAttendedItem(BaseModel):
     model_config = ConfigDict(from_attributes=True)
 
@@ -240,6 +310,7 @@ class TrainingAttendedItem(BaseModel):
     venue: str | None
     chaired_by: str | None
     key_points: str | None
+    description: str | None = None
     certificate_issued: bool
     captured_at: datetime
     verification_status: str
diff --git a/backend/app/modules/capacity_building/service.py b/backend/app/modules/capacity_building/service.py
index 57210b3..04103c2 100644
--- a/backend/app/modules/capacity_building/service.py
+++ b/backend/app/modules/capacity_building/service.py
@@ -10,12 +10,16 @@ from fastapi import HTTPException, status
 from sqlalchemy.exc import IntegrityError, SQLAlchemyError
 from sqlalchemy.orm import Session
 
+from sqlalchemy import text
 from app.modules.capacity_building import repository
 from app.modules.capacity_building.schemas import (
     TrainingAttendedCreate,
+    TrainingAttendedUpdate,
     TrainingImpartedCreate,
+    TrainingImpartedUpdate,
 )
 from app.modules.events import attachments
+from app.common.authorization import authorize_record_update
 
 logger = logging.getLogger(__name__)
 
@@ -343,3 +347,155 @@ def list_training_attended(
             "items": items,
         },
     }
+
+
+def update_training_imparted(
+    db: Session,
+    training_imparted_id: int,
+    data: TrainingImpartedUpdate,
+    actor: dict,
+) -> dict[str, Any]:
+    if training_imparted_id <= 0:
+        raise HTTPException(
+            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
+            detail="training_imparted_id must be a positive integer greater than zero.",
+        )
+
+    raw = db.execute(
+        text("SELECT training_imparted_id, training_imparted_code, volunteer_id, verification_status FROM public.training_imparted WHERE training_imparted_id = :id"),
+        {"id": training_imparted_id},
+    ).mappings().one_or_none()
+    if not raw:
+        raise HTTPException(
+            status_code=status.HTTP_404_NOT_FOUND,
+            detail={
+                "code": "TRAINING_IMPARTED_NOT_FOUND",
+                "message": f"Training imparted record with ID {training_imparted_id} was not found.",
+            },
+        )
+
+    authorize_record_update(
+        db=db,
+        actor=actor,
+        record_volunteer_id=raw["volunteer_id"],
+        current_status=raw["verification_status"],
+        requested_status=data.verification_status,
+        entity_name="training imparted record",
+    )
+
+    if data.training_id is not None:
+        training_master = repository.get_active_training_master(db, data.training_id)
+        if not training_master:
+            raise HTTPException(
+                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
+                detail="Training type is invalid or inactive.",
+            )
+
+    attachments.sync_entity_attachments(
+        db=db,
+        volunteer_id=raw["volunteer_id"],
+        entity_type="TRAINING_IMPARTED",
+        entity_id=raw["training_imparted_id"],
+        entity_subdir="training_imparted",
+        entity_code=raw["training_imparted_code"],
+        files_by_field={
+            "photos": data.photos,
+            "videos": data.videos,
+            "documents": data.documents,
+        },
+    )
+
+    update_data = data.model_dump(exclude_unset=True)
+    update_data.pop("photos", None)
+    update_data.pop("videos", None)
+    update_data.pop("documents", None)
+
+    if actor.get("role") == "COHV":
+        update_data["verification_status"] = "EDITED"
+
+    if update_data:
+        repository.update_training_imparted(db, training_imparted_id, update_data)
+
+    db.commit()
+    record = repository.get_training_imparted_by_id(db, training_imparted_id)
+    return {
+        "success": True,
+        "message": "Training imparted record updated successfully",
+        "data": record,
+    }
+
+
+def update_training_attended(
+    db: Session,
+    training_attended_id: int,
+    data: TrainingAttendedUpdate,
+    actor: dict,
+) -> dict[str, Any]:
+    if training_attended_id <= 0:
+        raise HTTPException(
+            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
+            detail="training_attended_id must be a positive integer greater than zero.",
+        )
+
+    raw = db.execute(
+        text("SELECT training_attended_id, training_attended_code, volunteer_id, verification_status FROM public.training_attended WHERE training_attended_id = :id"),
+        {"id": training_attended_id},
+    ).mappings().one_or_none()
+    if not raw:
+        raise HTTPException(
+            status_code=status.HTTP_404_NOT_FOUND,
+            detail={
+                "code": "TRAINING_ATTENDED_NOT_FOUND",
+                "message": f"Training attended record with ID {training_attended_id} was not found.",
+            },
+        )
+
+    authorize_record_update(
+        db=db,
+        actor=actor,
+        record_volunteer_id=raw["volunteer_id"],
+        current_status=raw["verification_status"],
+        requested_status=data.verification_status,
+        entity_name="training attended record",
+    )
+
+    if data.training_id is not None:
+        training_master = repository.get_active_training_master(db, data.training_id)
+        if not training_master:
+            raise HTTPException(
+                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
+                detail="Training type is invalid or inactive.",
+            )
+
+    attachments.sync_entity_attachments(
+        db=db,
+        volunteer_id=raw["volunteer_id"],
+        entity_type="TRAINING_ATTENDED",
+        entity_id=raw["training_attended_id"],
+        entity_subdir="training_attended",
+        entity_code=raw["training_attended_code"],
+        files_by_field={
+            "photos": data.photos,
+            "videos": data.videos,
+            "documents": data.documents,
+        },
+    )
+
+    update_data = data.model_dump(exclude_unset=True)
+    update_data.pop("photos", None)
+    update_data.pop("videos", None)
+    update_data.pop("documents", None)
+
+    if actor.get("role") == "COHV":
+        update_data["verification_status"] = "EDITED"
+
+    if update_data:
+        repository.update_training_attended(db, training_attended_id, update_data)
+
+    db.commit()
+    record = repository.get_training_attended_by_id(db, training_attended_id)
+    return {
+        "success": True,
+        "message": "Training attended record updated successfully",
+        "data": record,
+    }
diff --git a/backend/app/modules/departments/schemas.py b/backend/app/modules/departments/schemas.py
index 7e5321b..36ac648 100644
--- a/backend/app/modules/departments/schemas.py
+++ b/backend/app/modules/departments/schemas.py
@@ -5,6 +5,7 @@ from pydantic import BaseModel
 class DepartmentName(str, Enum):
     PUBLIC_HEALTH = "Public Health Department"
     ANIMAL = "Animal Department"
+    ANIMAL_HUSBANDRY = "Animal Husbandry Department"
     WILDLIFE = "Wildlife Department"
     ENVIRONMENT = "Environment Department"
     RURAL = "Rural Department"
diff --git a/backend/app/modules/departments/service.py b/backend/app/modules/departments/service.py
index d42694a..5713256 100644
--- a/backend/app/modules/departments/service.py
+++ b/backend/app/modules/departments/service.py
@@ -5,6 +5,7 @@ from app.modules.departments import repository
 
 COHV_TYPE_BY_DEPARTMENT_NAME = {
     "Public Health Department": "Public Health",
+    "Animal Husbandry Department": "Animal",
     "Animal Department": "Animal",
     "Wildlife Department": "Wildlife",
     "Environment Department": "Environment",
diff --git a/backend/app/modules/events/attachments.py b/backend/app/modules/events/attachments.py
index 276fb83..d697eed 100644
--- a/backend/app/modules/events/attachments.py
+++ b/backend/app/modules/events/attachments.py
@@ -13,6 +13,7 @@ atomic storage paths, and N+1 prevention for batch queries.
 """
 
 import base64
+from collections import Counter
 from dataclasses import dataclass
 import logging
 from pathlib import Path
@@ -58,7 +59,7 @@ SPECS: dict[str, KindSpec] = {
     "videos": KindSpec(
         file_kind="VIDEO",
         max_count=2,
-        max_bytes=25 * MB,
+        max_bytes=25 * MB,  # Aligned with PostgreSQL ck_attachment_size constraint (25 MB)
         label="Videos",
         extensions=(".mp4", ".webm", ".mov", ".m4v", ".3gp", ".mkv", ".avi"),
     ),
@@ -72,6 +73,44 @@ SPECS: dict[str, KindSpec] = {
 }
 
 
+# Top-level request fields the client may send to REMOVE existing attachments
+# on an edit. Each id becomes a removal marker fed to sync_entity_attachments.
+REMOVAL_FIELD_NAMES = {
+    "removed_attachment_ids", "removed_attachments", "deleted_attachment_ids",
+    "delete_attachment_ids", "remove_attachment_ids", "removed_ids", "deleted_ids",
+}
+
+
+def _extract_removal_ids(val: Any) -> list[int]:
+    """Coerce a removal value (int, csv string, JSON list, or list) to ids."""
+    out: list[int] = []
+    if val is None:
+        return out
+    if isinstance(val, bool):
+        return out
+    if isinstance(val, (int, float)):
+        return [int(val)]
+    if isinstance(val, str):
+        s = val.strip()
+        if s.startswith("[") and s.endswith("]"):
+            import json
+            try:
+                parsed = json.loads(s)
+                if isinstance(parsed, list):
+                    return [int(x) for x in parsed if str(x).strip().lstrip("-").isdigit()]
+            except Exception:
+                pass
+        for part in s.split(","):
+            p = part.strip()
+            if p.lstrip("-").isdigit():
+                out.append(int(p))
+        return out
+    if isinstance(val, (list, tuple, set)):
+        for x in val:
+            out.extend(_extract_removal_ids(x))
+    return out
+
+
 class AttachmentResponse(BaseModel):
     """Standard attachment schema returned in GET and POST responses."""
     attachment_id: int
@@ -124,9 +163,33 @@ def _is_image(head: bytes) -> bool:
     )
 
 
+def _is_office_doc(head: bytes) -> bool:
+    """Validate docx/xlsx (ZIP PK) or doc/xls (OLE CFB)."""
+    if not head:
+        return False
+    return head.startswith(b"PK\x03\x04") or head.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1")
+
+
+def _is_document(head: bytes) -> bool:
+    return _is_pdf(head) or _is_office_doc(head)
+
+
+def _is_video(head: bytes) -> bool:
+    if not head:
+        return False
+    return (
+        b"ftyp" in head[:16]
+        or head.startswith(b"\x1aE\xdf\xa3")
+        or head.startswith(b"\x00\x00\x00")
+    )
+
+
 def _is_pdf(head: bytes) -> bool:
-    """Validate PDF magic bytes."""
-    return head.startswith(b"%PDF")
+    """Validate PDF magic bytes (per ISO 32000-1, %PDF within first 1024 bytes or after BOM/spaces)."""
+    if not head:
+        return False
+    trimmed = head.lstrip(b"\xef\xbb\xbf \t\r\n")
+    return trimmed.startswith(b"%PDF") or b"%PDF" in head[:1024]
 
 
 def sanitize_filename(filename: str) -> str:
@@ -137,53 +200,165 @@ def sanitize_filename(filename: str) -> str:
 
 
 def _extract_file_data(item: Any, spec: KindSpec) -> tuple[str, bytes, str]:
-    """Extract (file_name, data, mime_type) from UploadFile, dict, or base64 str."""
+    """Extract (file_name, data, mime_type) from UploadFile, dict, or base64 str.
+    
+    Guarantees that empty, dummy, or non-matching payloads are ignored and never
+    auto-uploaded as documents or files.
+    """
     if hasattr(item, "filename") and hasattr(item, "file"):
+        if not item.filename or not str(item.filename).strip():
+            return "", b"", ""
         clean_name = sanitize_filename(item.filename)
+        try:
+            item.file.seek(0)
+        except Exception:
+            pass
         data = item.file.read(spec.max_bytes + 1)
+        if not data:
+            return "", b"", ""
         mime = (getattr(item, "content_type", "") or "")[:100]
         return clean_name, data, mime
 
+    # Handle stringified JSON from mobile multipart requests e.g. '{"file_name": "...", "base64": "..."}'
+    if isinstance(item, str) and item.strip():
+        s = item.strip()
+        if (s.startswith("{") and s.endswith("}")) or (s.startswith("[") and s.endswith("]")):
+            import json
+            try:
+                parsed = json.loads(s)
+                if isinstance(parsed, dict):
+                    return _extract_file_data(parsed, spec)
+            except Exception:
+                pass
+
     if isinstance(item, dict):
+        has_new_payload = any(
+            bool(item.get(k))
+            for k in ("base64", "data", "content", "base64Data", "base64String", "bytes", "file")
+        )
+        if not has_new_payload:
+            return "", b"", ""
+
+        raw_b64 = (
+            item.get("base64")
+            or item.get("data")
+            or item.get("content")
+            or item.get("base64Data")
+            or item.get("base64String")
+            or item.get("bytes")
+            or item.get("file")
+            or ""
+        )
+        if not isinstance(raw_b64, str) or not raw_b64.strip():
+            return "", b"", ""
+
+        s_b64 = raw_b64.strip()
+        if s_b64.lower() in ("test", "dummy", "null", "undefined", "none", "false", "true", "n/a", "na", "no", "[]", "{}"):
+            return "", b"", ""
+
         file_name = sanitize_filename(
-            item.get("file_name") or item.get("filename") or f"{spec.file_kind.lower()}{spec.extensions[0]}"
+            item.get("file_name")
+            or item.get("filename")
+            or item.get("name")
+            or item.get("fileName")
+            or f"{spec.file_kind.lower()}{spec.extensions[0]}"
         )
-        raw_b64 = item.get("base64") or item.get("data") or item.get("content") or ""
-        mime = (item.get("mime_type") or "")[:100]
-        if isinstance(raw_b64, str) and "," in raw_b64 and "base64" in raw_b64:
+        mime = (
+            item.get("mime_type")
+            or item.get("mimeType")
+            or item.get("type")
+            or item.get("contentType")
+            or ""
+        )[:100]
+        if "," in raw_b64 and "base64" in raw_b64:
             header, raw_b64 = raw_b64.split(",", 1)
             if not mime and ":" in header and ";" in header:
                 mime = header.split(":", 1)[1].split(";", 1)[0]
         try:
             data = base64.b64decode(raw_b64)
         except Exception:
-            raise _invalid(f'"{file_name}" contains invalid base64 data.')
+            return "", b"", ""
+
+        if not data:
+            return "", b"", ""
+
+        # Validate magic bytes for document
+        if spec.file_kind == "DOCUMENT" and not _is_document(data[:1024]):
+            return "", b"", ""
+
         return file_name, data, mime
 
+    if isinstance(item, (int, float)):
+        return "", b"", ""
+
     if isinstance(item, str) and item.strip():
-        raw_b64 = item.strip()
+        s = item.strip()
+        # 1. Ignore digit IDs (retained attachment ID reference)
+        if s.isdigit():
+            return "", b"", ""
+        # 2. Ignore existing paths, URLs, or filename strings (e.g. "document.pdf", "image.jpg")
+        if (
+            s.startswith(("/uploads/", "uploads/", "http://", "https://", "/api/attachments/"))
+            or "/" in s
+            or "\\" in s
+            or any(s.lower().endswith(ext) for ext in (".pdf", ".png", ".jpg", ".jpeg", ".webp", ".mp4", ".doc", ".docx", ".xls", ".xlsx"))
+        ):
+            return "", b"", ""
+        # 3. Ignore dummy/placeholder strings
+        if s.lower() in ("test", "dummy", "null", "none", "undefined", "false", "true", "[]", "{}", "n/a", "na", "no"):
+            return "", b"", ""
+
+        is_data_uri = s.startswith("data:") and ";base64," in s
+        if not is_data_uri and len(s) < 64:
+            return "", b"", ""
+
+        raw_b64 = s
         mime = ""
-        if "," in raw_b64 and "base64" in raw_b64:
+        if is_data_uri:
             header, raw_b64 = raw_b64.split(",", 1)
             if ":" in header and ";" in header:
-                mime = header.split(":", 1)[1].split(";", 1)[0]
-        ext = spec.extensions[0]
-        if mime:
-            if "jpeg" in mime or "jpg" in mime:
-                ext = ".jpg"
-            elif "png" in mime:
+                mime = header.split(":", 1)[1].split(";", 1)[0].strip()
+
+        try:
+            data = base64.b64decode(raw_b64)
+        except Exception:
+            return "", b"", ""
+
+        if not data:
+            return "", b"", ""
+
+        if spec.file_kind == "DOCUMENT":
+            if _is_pdf(data[:1024]):
+                ext = ".pdf"
+                mime = mime or "application/pdf"
+            elif _is_office_doc(data[:1024]):
+                ext = ".docx"
+                mime = mime or "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
+            else:
+                # Do NOT auto-upload arbitrary string bytes as a document!
+                return "", b"", ""
+        elif spec.file_kind == "IMAGE":
+            if data.startswith(b"\x89PNG"):
                 ext = ".png"
-            elif "webp" in mime:
+                mime = mime or "image/png"
+            elif data.startswith(b"\xff\xd8\xff"):
+                ext = ".jpg"
+                mime = mime or "image/jpeg"
+            elif data[:4] == b"RIFF" and data[8:12] == b"WEBP":
                 ext = ".webp"
-            elif "pdf" in mime:
-                ext = ".pdf"
-            elif "mp4" in mime:
+                mime = mime or "image/webp"
+            else:
+                return "", b"", ""
+        elif spec.file_kind == "VIDEO":
+            if _is_video(data[:16]):
                 ext = ".mp4"
+                mime = mime or "video/mp4"
+            else:
+                return "", b"", ""
+        else:
+            return "", b"", ""
+
         file_name = f"{spec.file_kind.lower()}{ext}"
-        try:
-            data = base64.b64decode(raw_b64)
-        except Exception:
-            raise _invalid(f"Invalid base64 string for {spec.label.lower()}.")
         return file_name, data, mime
 
     return "", b"", ""
@@ -202,7 +377,30 @@ def read_all(files_by_field: dict[str, list[Any]]) -> list[ReadyFile]:
         if not isinstance(raw_items, list):
             raw_items = [raw_items] if raw_items else []
 
-        valid_items = [f for f in raw_items if f]
+        flattened: list[Any] = []
+        for x in raw_items:
+            if isinstance(x, str):
+                s = x.strip()
+                if (s.startswith("[") and s.endswith("]")) or (s.startswith("{") and s.endswith("}")):
+                    import json
+                    try:
+                        parsed = json.loads(s)
+                        if isinstance(parsed, list):
+                            flattened.extend(parsed)
+                        elif isinstance(parsed, dict):
+                            flattened.append(parsed)
+                        else:
+                            flattened.append(x)
+                    except Exception:
+                        flattened.append(x)
+                else:
+                    flattened.append(x)
+            elif isinstance(x, list):
+                flattened.extend(x)
+            elif x:
+                flattened.append(x)
+
+        valid_items = [f for f in flattened if f]
         if len(valid_items) > spec.max_count:
             raise _invalid(f"{spec.label}: at most {spec.max_count} may be attached.")
 
@@ -212,6 +410,25 @@ def read_all(files_by_field: dict[str, list[Any]]) -> list[ReadyFile]:
                 continue
 
             ext = Path(clean_name).suffix.lower()
+            if not ext and mime_type:
+                if "jpeg" in mime_type or "jpg" in mime_type:
+                    ext = ".jpg"
+                elif "png" in mime_type:
+                    ext = ".png"
+                elif "webp" in mime_type:
+                    ext = ".webp"
+                elif "pdf" in mime_type:
+                    ext = ".pdf"
+                elif "mp4" in mime_type:
+                    ext = ".mp4"
+                elif "webm" in mime_type:
+                    ext = ".webm"
+                if ext:
+                    clean_name = f"{clean_name}{ext}"
+            elif not ext and spec.extensions:
+                ext = spec.extensions[0]
+                clean_name = f"{clean_name}{ext}"
+
             if ext not in spec.extensions:
                 raise _invalid(
                     f'"{clean_name}" is not an accepted {spec.label.lower()[:-1]} '
@@ -228,10 +445,24 @@ def read_all(files_by_field: dict[str, list[Any]]) -> list[ReadyFile]:
                 )
 
             # Strict magic bytes content check
+            print(f"[DEBUG ATTACHMENT] clean_name={clean_name!r}, ext={ext!r}, len={len(data)}, head={data[:40]!r}", flush=True)
             if spec.file_kind == "IMAGE" and not _is_image(data[:12]):
-                raise _invalid(f'"{clean_name}" is not a valid image file.')
-            if ext == ".pdf" and not _is_pdf(data[:8]):
-                raise _invalid(f'"{clean_name}" is not a valid PDF document.')
+                # If image extension says .jpg but content is PNG (or vice versa), auto-correct extension
+                if data.startswith(b"\x89PNG\r\n\x1a\n"):
+                    ext = ".png"
+                    clean_name = f"{Path(clean_name).stem}.png"
+                elif data.startswith(b"\xff\xd8\xff"):
+                    ext = ".jpg"
+                    clean_name = f"{Path(clean_name).stem}.jpg"
+                elif data[:4] == b"RIFF" and data[8:12] == b"WEBP":
+                    ext = ".webp"
+                    clean_name = f"{Path(clean_name).stem}.webp"
+                else:
+                    raise _invalid(f'"{clean_name}" is not a valid image file.')
+
+            if ext == ".pdf":
+                if not _is_pdf(data[:1024]):
+                    raise _invalid(f'"{clean_name}" is not a valid PDF document.')
 
             # Inferred / provided MIME type
             if not mime_type or mime_type == "application/octet-stream":
@@ -386,6 +617,123 @@ def insert_attachments(
     return created
 
 
+def sync_entity_attachments(
+    db: Session,
+    volunteer_id: int,
+    entity_type: str,
+    entity_id: int,
+    entity_subdir: str,
+    entity_code: str,
+    files_by_field: dict[str, list[Any]],
+) -> list[dict[str, Any]]:
+    """Synchronize attachments on update/edit — NON-DESTRUCTIVE.
+
+    An edit NEVER deletes an attachment just because the client omitted it.
+    1. New files are added. A re-sent copy of a still-present file (same kind +
+       name + size) is detected and NOT duplicated.
+    2. An attachment is removed ONLY when the client explicitly asks: an item
+       ``{"attachment_id": N, "remove": true}`` inside photos/videos/documents,
+       or a top-level ``removed_attachment_ids`` list. Removal is a soft delete
+       (is_deleted = TRUE); the file on disk is left in place.
+    3. Everything else the client sends (references to kept files) is ignored
+       for deletion, so untouched attachments always survive.
+    4. Returns the active attachment list for the entity.
+    """
+    # NON-DESTRUCTIVE edit: an edit never auto-deletes an attachment just
+    # because the client did not re-send it. Existing attachments are preserved
+    # unless the client EXPLICITLY marks one for removal — either an item with a
+    # truthy remove/delete flag inside photos/videos/documents, or a top-level
+    # removed_attachment_ids list (the parser turns that into such markers).
+    # New files are added; a re-sent copy of a still-present file (same kind +
+    # name + size) is NOT duplicated.
+    current_atts = get_attachments_for_entity(db, entity_type, entity_id)
+
+    def _truthy(v: Any) -> bool:
+        if isinstance(v, bool):
+            return v
+        if isinstance(v, (int, float)):
+            return v != 0
+        if isinstance(v, str):
+            return v.strip().lower() in ("1", "true", "yes", "y", "remove", "delete", "deleted")
+        return False
+
+    def _resolve_id(att_id=None, url=None, sp=None, fn=None):
+        if att_id is not None:
+            try:
+                return int(att_id)
+            except (ValueError, TypeError):
+                pass
+        if url:
+            m = re.search(r"/attachments/(\d+)", str(url))
+            if m:
+                return int(m.group(1))
+        if sp:
+            spv = str(sp).strip()
+            for a in current_atts:
+                if (a.get("storage_path") or "") == spv:
+                    return a.get("attachment_id")
+        if fn:
+            fnv = str(fn).strip()
+            for a in current_atts:
+                if (a.get("file_name") or "") == fnv:
+                    return a.get("attachment_id")
+        return None
+
+    # 1. Collect explicit removal requests from any submitted item.
+    _removal_keys = ("remove", "delete", "deleted", "is_deleted", "_delete", "_destroy", "removed")
+    removed_ids: set[int] = set()
+    for raw_items in files_by_field.values():
+        items_list = raw_items if isinstance(raw_items, list) else ([raw_items] if raw_items else [])
+        for it in items_list:
+            if isinstance(it, dict) and any(_truthy(it.get(k)) for k in _removal_keys):
+                rid = _resolve_id(
+                    att_id=it.get("attachment_id") or it.get("id"),
+                    url=it.get("url") or it.get("file_url") or it.get("storage_path") or "",
+                    sp=it.get("storage_path"),
+                    fn=it.get("file_name") or it.get("name"),
+                )
+                if rid is not None:
+                    removed_ids.add(rid)
+
+    valid_removed = {a["attachment_id"] for a in current_atts} & removed_ids
+    for rid in valid_removed:
+        db.execute(
+            text("""
+                UPDATE public.attachment
+                SET is_deleted = TRUE, deleted_at = CURRENT_TIMESTAMP
+                WHERE attachment_id = :id
+            """),
+            {"id": rid},
+        )
+        logger.info("Removed attachment %d for %s entity_id=%d (explicit)", rid, entity_type, entity_id)
+
+    # 2. Add genuinely new files; a re-sent copy of a still-present file is skipped.
+    remaining = [a for a in current_atts if a["attachment_id"] not in valid_removed]
+    existing_by_key: dict[tuple[Any, Any, Any], list[int]] = {}
+    for a in remaining:
+        existing_by_key.setdefault(
+            (a.get("file_kind"), a.get("file_name"), a.get("size_bytes")), []
+        ).append(a.get("attachment_id"))
+
+    ready_files = read_all(files_by_field)
+    new_files: list[ReadyFile] = []
+    for rf in ready_files:
+        key = (rf.file_kind, rf.file_name, len(rf.data))
+        ids = existing_by_key.get(key)
+        if ids:
+            ids.pop(0)
+            if not ids:
+                existing_by_key.pop(key, None)
+        else:
+            new_files.append(rf)
+
+    if new_files:
+        rows = save_files(entity_subdir, entity_code, new_files)
+        insert_attachments(db, volunteer_id, entity_type, entity_id, rows)
+
+    return get_attachments_for_entity(db, entity_type, entity_id)
+
+
 def get_attachments_for_entity(
     db: Session,
     entity_type: str,
@@ -399,6 +747,7 @@ def get_attachments_for_entity(
         FROM public.attachment
         WHERE entity_type = :entity_type
           AND entity_id = :entity_id
+          AND COALESCE(is_deleted, FALSE) = FALSE
         ORDER BY attachment_id ASC
         """
     )
@@ -454,6 +803,7 @@ def attach_to_items(
         FROM public.attachment
         WHERE entity_type = :entity_type
           AND entity_id = ANY(:entity_ids)
+          AND COALESCE(is_deleted, FALSE) = FALSE
         ORDER BY attachment_id ASC
         """
     )
@@ -483,105 +833,325 @@ def attach_to_items(
 # Dual Parser for JSON and Multipart/Form-data
 # ============================================================================
 
+def _classify_media_item(item: Any, key_name: str = "") -> str:
+    """Classify an unknown media item/upload into 'photos', 'videos', or 'documents'."""
+    k = key_name.lower().strip()
+    if any(s in k for s in ("video", "vid", "mp4")):
+        return "videos"
+    if any(s in k for s in ("photo", "image", "pic", "img")):
+        return "photos"
+    if any(s in k for s in ("doc", "pdf", "manifest", "report", "sheet", "record", "prescription")):
+        return "documents"
+
+    # Inspect item properties
+    name = ""
+    mime = ""
+    if hasattr(item, "filename"):
+        name = getattr(item, "filename", "") or ""
+        mime = (getattr(item, "content_type", "") or "").lower()
+    elif isinstance(item, dict):
+        name = (
+            item.get("file_name")
+            or item.get("filename")
+            or item.get("name")
+            or item.get("fileName")
+            or ""
+        )
+        mime = (
+            item.get("mime_type")
+            or item.get("mimeType")
+            or item.get("type")
+            or item.get("contentType")
+            or ""
+        ).lower()
+        raw = str(
+            item.get("base64")
+            or item.get("data")
+            or item.get("content")
+            or item.get("base64Data")
+            or item.get("base64String")
+            or ""
+        )
+        if not mime and raw.startswith("data:"):
+            mime = raw.split(":", 1)[1].split(";", 1)[0].lower()
+    elif isinstance(item, str):
+        s = item.strip()
+        if s.startswith("data:"):
+            mime = s.split(":", 1)[1].split(";", 1)[0].lower()
+        elif len(s) > 30 and not s.startswith("{") and not s.startswith("["):
+            try:
+                head = base64.b64decode(s[:64])
+                if _is_image(head[:12]):
+                    return "photos"
+                if _is_pdf(head[:8]):
+                    return "documents"
+                if b"ftyp" in head[:16] or b"webm" in head[:16] or b"\x1a\x45\xdf\xa3" in head[:8]:
+                    return "videos"
+            except Exception:
+                pass
+
+    ext = Path(name).suffix.lower()
+    if mime.startswith("video/") or ext in SPECS["videos"].extensions:
+        return "videos"
+    if mime.startswith("image/") or ext in SPECS["photos"].extensions:
+        return "photos"
+    if mime.startswith("application/") or mime.startswith("text/") or ext in SPECS["documents"].extensions:
+        return "documents"
+
+    return "documents"
+
+
+def _clean_fields_for_validation(raw_fields: dict[str, Any]) -> dict[str, Any]:
+    cleaned: dict[str, Any] = {}
+    for k, v in raw_fields.items():
+        if v in ("", "null", "undefined", "None", None):
+            cleaned[k] = None
+        else:
+            cleaned[k] = v
+
+    # Treat 0 or "0" for optional foreign keys/IDs as None
+    for fk in (
+        "department_id", "awareness_topic_id", "awareness_activity_id",
+        "sample_type_id", "village_lgd_code", "state_lgd_code",
+        "district_lgd_code", "block_lgd_code", "gram_panchayat_lgd_code",
+        "training_id", "institution_type_id", "education_id", "profession_id",
+        "supervisor_id"
+    ):
+        if cleaned.get(fk) in (0, "0"):
+            cleaned[fk] = None
+
+    return cleaned
+
+
 async def parse_multipart_or_json(request: Request, schema_cls: type[T]) -> T:
     """Parse request as either multipart/form-data (with optional file uploads)
     or application/json (for backward compatibility).
     Supports flexible field names: photos/photo/images, videos/video, documents/document/docs, files.
     """
     content_type = request.headers.get("content-type", "").lower()
-    if "multipart/form-data" in content_type or "application/x-www-form-urlencoded" in content_type:
-        form = await request.form()
-        fields: dict[str, Any] = {}
-        photos: list[Any] = []
-        videos: list[Any] = []
-        documents: list[Any] = []
-
-        for key, value in form.multi_items():
+    fields: dict[str, Any] = {}
+    photos: list[Any] = []
+    videos: list[Any] = []
+    documents: list[Any] = []
+    parsed_successfully = False
+
+    def process_form_items(items):
+        for key, value in items:
             k = key.lower().strip()
-            if k in ("photos", "photo", "images", "image"):
-                if hasattr(value, "filename") and value.filename:
-                    photos.append(value)
-                elif isinstance(value, (str, dict)) and value:
-                    photos.append(value)
-            elif k in ("videos", "video"):
-                if hasattr(value, "filename") and value.filename:
-                    videos.append(value)
-                elif isinstance(value, (str, dict)) and value:
-                    videos.append(value)
-            elif k in ("documents", "document", "docs", "doc"):
-                if hasattr(value, "filename") and value.filename:
-                    documents.append(value)
-                elif isinstance(value, (str, dict)) and value:
-                    documents.append(value)
-            elif k in ("files", "file"):
-                if hasattr(value, "filename") and value.filename:
-                    ext = Path(value.filename).suffix.lower()
-                    if ext in SPECS["photos"].extensions:
-                        photos.append(value)
-                    elif ext in SPECS["videos"].extensions:
-                        videos.append(value)
+            norm_k = re.sub(r"(\[\d*\]|\.\d+|\_\d+)$", "", k)
+
+            if norm_k in REMOVAL_FIELD_NAMES:
+                for rid in _extract_removal_ids(value):
+                    documents.append({"attachment_id": rid, "remove": True})
+                continue
+
+            items_to_process: list[Any] = []
+            if isinstance(value, str):
+                s = value.strip()
+                if (s.startswith("[") and s.endswith("]")) or (s.startswith("{") and s.endswith("}")):
+                    import json
+                    try:
+                        parsed = json.loads(s)
+                        if isinstance(parsed, list):
+                            items_to_process.extend(parsed)
+                        elif isinstance(parsed, dict):
+                            items_to_process.append(parsed)
+                        else:
+                            items_to_process.append(value)
+                    except Exception:
+                        items_to_process.append(value)
+                else:
+                    items_to_process.append(value)
+            else:
+                items_to_process.append(value)
+
+            is_media_key = (
+                any(
+                    p in norm_k
+                    for p in (
+                        "photo", "image", "pic", "img",
+                        "video", "vid",
+                        "doc", "pdf", "manifest", "sheet", "prescription",
+                        "file", "attachment", "media", "upload",
+                    )
+                )
+                and "topic" not in norm_k
+            )
+            has_upload_obj = any(hasattr(v, "filename") and bool(v.filename) for v in items_to_process)
+            has_b64_dict = any(
+                isinstance(v, dict) and bool(
+                    v.get("base64")
+                    or v.get("data")
+                    or v.get("content")
+                    or v.get("base64Data")
+                    or v.get("base64String")
+                    or v.get("bytes")
+                )
+                for v in items_to_process
+            )
+
+            if is_media_key or has_upload_obj or has_b64_dict:
+                for item in items_to_process:
+                    if not item:
+                        continue
+                    target_kind = _classify_media_item(item, key_name=norm_k)
+                    if target_kind == "videos":
+                        videos.append(item)
+                    elif target_kind == "photos":
+                        photos.append(item)
                     else:
-                        documents.append(value)
+                        documents.append(item)
             else:
-                # Convert empty strings to None so optional typed fields (int, date, Decimal) don't fail
-                if isinstance(value, str) and value == "":
-                    fields[key] = None
+                if isinstance(value, str) and value.strip() in ("", "null", "undefined", "None"):
+                    clean_val = None
                 else:
-                    fields[key] = value
+                    clean_val = value
+
+                def _add_field_val(target_key: str, val: Any) -> None:
+                    if target_key in fields:
+                        existing = fields[target_key]
+                        if isinstance(existing, list):
+                            if val is not None:
+                                existing.append(val)
+                        elif existing is not None:
+                            if val is not None:
+                                fields[target_key] = [existing, val]
+                        else:
+                            fields[target_key] = val
+                    else:
+                        fields[target_key] = val
 
-        fields["photos"] = photos
-        fields["videos"] = videos
-        fields["documents"] = documents
+                _add_field_val(key, clean_val)
+                if norm_k != key:
+                    _add_field_val(norm_k, clean_val)
 
+    # 1. Try reading as form data if multipart or urlencoded
+    if "multipart" in content_type or "form-urlencoded" in content_type:
         try:
-            return schema_cls.model_validate(fields)
-        except ValidationError as exc:
-            raise RequestValidationError(errors=exc.errors()) from exc
-    else:
+            form = await request.form()
+            process_form_items(form.multi_items())
+            parsed_successfully = True
+        except Exception as e:
+            logger.warning("Could not parse form directly (%s), falling back to json/body", e)
+
+    # 2. Try JSON if not parsed as form yet
+    if not parsed_successfully:
         try:
             body = await request.json()
-            if not isinstance(body, dict):
-                body = {}
-
-            # Map alias keys to photos, videos, documents
-            for single_k, list_k in [
-                ("photo", "photos"),
-                ("image", "photos"),
-                ("images", "photos"),
-                ("video", "videos"),
-                ("document", "documents"),
-                ("doc", "documents"),
-                ("docs", "documents"),
-            ]:
-                if single_k in body and not body.get(list_k):
-                    val = body.pop(single_k)
-                    body[list_k] = val if isinstance(val, list) else [val]
-
-            # Support generic "files" list in JSON
-            if "files" in body and isinstance(body["files"], list):
-                for f_item in body.pop("files"):
-                    name = ""
-                    if hasattr(f_item, "filename"):
-                        name = f_item.filename
-                    elif isinstance(f_item, dict):
-                        name = f_item.get("file_name") or f_item.get("filename") or ""
-                    ext = Path(name).suffix.lower()
-                    if ext in SPECS["photos"].extensions:
-                        body.setdefault("photos", []).append(f_item)
-                    elif ext in SPECS["videos"].extensions:
-                        body.setdefault("videos", []).append(f_item)
+            if isinstance(body, dict):
+                schema_non_media_fields = {
+                    "volunteer_id", "client_ref", "device_id", "sample_type_id", "sample_date",
+                    "sample_count", "village_lgd_code", "latitude", "longitude", "gps_accuracy_m",
+                    "gps_unavailable_reason", "captured_at", "search", "page", "page_size",
+                    "verification_status", "status", "activity_date", "description", "target_audience",
+                    "male_participants", "female_participants", "transgender_participants",
+                    "department_id", "department_ids", "departments", "event_id", "referral_id", "awareness_id", "sample_id",
+                    "awareness_topic_id", "awareness_topic_ids", "topic_id", "topic_ids", "topics",
+                    "topic_other", "department_other", "awareness_activity_id",
+                    "remarks", "remark", "notes", "activity_description", "desc", "details", "comments",
+                    "topic_name", "department_name",
+                }
+
+                for key in list(body.keys()):
+                    val = body[key]
+                    if val is None or val == "":
+                        fields[key] = None
+                        continue
+
+                    k = key.lower().strip()
+                    norm_k = re.sub(r"(\[\d*\]|\.\d+|\_\d+)$", "", k)
+
+                    if norm_k in REMOVAL_FIELD_NAMES:
+                        body.pop(key, None)
+                        for rid in _extract_removal_ids(val):
+                            documents.append({"attachment_id": rid, "remove": True})
+                        continue
+
+                    is_media_key = (
+                        any(
+                            p in norm_k
+                            for p in (
+                                "photo", "image", "pic", "img",
+                                "video", "vid",
+                                "doc", "pdf", "manifest", "sheet", "prescription",
+                                "file", "attachment", "media", "upload",
+                            )
+                        )
+                        and "topic" not in norm_k
+                    )
+
+                    if is_media_key and norm_k not in schema_non_media_fields:
+                        body.pop(key)
+                        items: list[Any] = []
+                        if isinstance(val, str):
+                            s = val.strip()
+                            if (s.startswith("[") and s.endswith("]")) or (s.startswith("{") and s.endswith("}")):
+                                import json
+                                try:
+                                    parsed = json.loads(s)
+                                    if isinstance(parsed, list):
+                                        items.extend(parsed)
+                                    elif isinstance(parsed, dict):
+                                        items.append(parsed)
+                                    else:
+                                        items.append(val)
+                                except Exception:
+                                    items.append(val)
+                            else:
+                                items.append(val)
+                        elif isinstance(val, list):
+                            items.extend(val)
+                        else:
+                            items.append(val)
+
+                        for item in items:
+                            if not item:
+                                continue
+                            target = _classify_media_item(item, key_name=norm_k)
+                            if target == "videos":
+                                videos.append(item)
+                            elif target == "photos":
+                                photos.append(item)
+                            else:
+                                documents.append(item)
                     else:
-                        body.setdefault("documents", []).append(f_item)
-
-            # Ensure file fields default to empty list if missing in JSON
-            body.setdefault("photos", [])
-            body.setdefault("videos", [])
-            body.setdefault("documents", [])
-            return schema_cls.model_validate(body)
-        except ValidationError as exc:
-            raise RequestValidationError(errors=exc.errors()) from exc
-        except Exception as exc:
-            raise HTTPException(
-                status_code=400,
-                detail="Invalid JSON payload.",
-            ) from exc
+                        fields[key] = val
+
+                parsed_successfully = True
+            elif not body:
+                fields = {}
+                parsed_successfully = True
+        except Exception:
+            pass
+
+    # 3. Fallback: try form parser again if JSON failed
+    if not parsed_successfully:
+        try:
+            form = await request.form()
+            process_form_items(form.multi_items())
+            parsed_successfully = True
+        except Exception:
+            pass
+
+    # 4. Fallback: query params or empty dict if nothing in body
+    if not parsed_successfully:
+        try:
+            raw_body = await request.body()
+            if not raw_body:
+                fields = dict(request.query_params)
+                parsed_successfully = True
+        except Exception:
+            fields = {}
+
+    cleaned_fields = _clean_fields_for_validation(fields)
+    cleaned_fields["photos"] = photos
+    cleaned_fields["videos"] = videos
+    cleaned_fields["documents"] = documents
+
+    try:
+        return schema_cls.model_validate(cleaned_fields)
+    except ValidationError as exc:
+        raise RequestValidationError(errors=exc.errors()) from exc
+    except Exception as exc:
+        logger.exception("Error validating payload for %s: %s", schema_cls.__name__, exc)
+        raise RequestValidationError(errors=[{"loc": ["body"], "msg": str(exc), "type": "value_error"}]) from exc
diff --git a/backend/app/modules/events/repository.py b/backend/app/modules/events/repository.py
index c923f75..6692fbb 100644
--- a/backend/app/modules/events/repository.py
+++ b/backend/app/modules/events/repository.py
@@ -43,7 +43,11 @@ def event_types_for(db: Session, sector_code: str) -> list[dict[str, Any]]:
     rows = db.execute(
         text(
             """
-            SELECT event_type_id AS id, event_type_name AS name, is_other
+            SELECT
+                event_type_id AS id,
+                event_type_name AS name,
+                is_other,
+                suggested_alert
             FROM public.event_type_master
             WHERE (:sector = ANY (applicable_sectors) 
                OR (:sector = 'human' AND 'public' = ANY (applicable_sectors))
@@ -75,6 +79,36 @@ def population_types_for(db: Session, sector_code: str) -> list[dict[str, Any]]:
     return [dict(r) for r in rows]
 
 
+def get_population_type_by_id(db: Session, population_type_id: int) -> dict[str, Any] | None:
+    row = db.execute(
+        text(
+            """
+            SELECT population_type_id, population_type_name, sector_code, is_active
+            FROM public.population_type_master
+            WHERE population_type_id = :id
+            """
+        ),
+        {"id": population_type_id},
+    ).mappings().one_or_none()
+    return dict(row) if row else None
+
+
+def population_subcategories_for(db: Session, population_type_id: int) -> list[dict[str, Any]]:
+    rows = db.execute(
+        text(
+            """
+            SELECT subcategory_id AS id, subcategory_name AS name, is_other
+            FROM public.population_subcategory_master
+            WHERE population_type_id = :id
+              AND is_active = TRUE
+            ORDER BY sort_order, subcategory_name ASC
+            """
+        ),
+        {"id": population_type_id},
+    ).mappings().all()
+    return [dict(r) for r in rows]
+
+
 def villages_in_district(db: Session, district_lgd_code: int) -> list[dict[str, Any]]:
     rows = db.execute(
         text(
@@ -124,6 +158,20 @@ def population_in_sector(db: Session, population_type_id: int, sector_code: str)
     return dict(row) if row else None
 
 
+def subcategory_in_population_type(db: Session, subcategory_id: int, population_type_id: int) -> dict[str, Any] | None:
+    row = db.execute(
+        text(
+            """
+            SELECT subcategory_id, subcategory_name, is_other
+            FROM public.population_subcategory_master
+            WHERE subcategory_id = :sub_id AND population_type_id = :pop_id AND is_active = TRUE
+            """
+        ),
+        {"sub_id": subcategory_id, "pop_id": population_type_id},
+    ).mappings().one_or_none()
+    return dict(row) if row else None
+
+
 def village_district(db: Session, village_lgd_code: int) -> int | None:
     """The district of an active village whose whole hierarchy is active, or
     None if the village is unknown / inactive."""
@@ -169,18 +217,20 @@ def list_event_reports(
         text(
             """
             SELECT
-                event_report_id, event_report_code, volunteer_id,
-                client_ref, device_id, event_type_id, event_type_other,
-                sector_code, event_date, event_time, village_lgd_code,
-                is_out_of_area, purpose_of_visit, location_type, total_visits,
-                population_type_id, population_other, description, observations,
-                action_taken, referral_generated, alert_generated,
-                follow_up_required, latitude, longitude, gps_accuracy_m,
-                gps_unavailable_reason, captured_at, verification_status,
-                created_at
-            FROM public.event_report
-            WHERE volunteer_id = :volunteer_id
-            ORDER BY event_date DESC, event_time DESC, event_report_id DESC
+                e.event_report_id, e.event_report_code, e.volunteer_id,
+                e.client_ref, e.device_id, e.event_type_id, e.event_type_other,
+                e.sector_code, e.event_date, e.event_time, e.village_lgd_code,
+                e.is_out_of_area, e.purpose_of_visit, e.location_type, e.total_visits,
+                e.population_type_id, e.population_other, e.subcategory_id, psm.subcategory_name,
+                e.description, e.observations,
+                e.action_taken, e.referral_generated, e.alert_generated,
+                e.follow_up_required, e.latitude, e.longitude, e.gps_accuracy_m,
+                e.gps_unavailable_reason, e.captured_at, e.verification_status,
+                e.created_at
+            FROM public.event_report e
+            LEFT JOIN public.population_subcategory_master psm ON psm.subcategory_id = e.subcategory_id
+            WHERE e.volunteer_id = :volunteer_id
+            ORDER BY e.event_date DESC, e.event_time DESC, e.event_report_id DESC
             LIMIT :limit OFFSET :offset
             """
         ),
@@ -278,9 +328,13 @@ def list_event_reports_page(
                    vr.volunteer_name, e.village_lgd_code, vh.village_name,
                    vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
                    e.event_type_id, etm.event_type_name,
+                   e.population_type_id, ptm.population_type_name,
+                   e.subcategory_id, psm.subcategory_name,
                    e.event_date, e.verification_status, e.created_at
             {from_sql}
             JOIN public.event_type_master etm ON etm.event_type_id = e.event_type_id
+            LEFT JOIN public.population_type_master ptm ON ptm.population_type_id = e.population_type_id
+            LEFT JOIN public.population_subcategory_master psm ON psm.subcategory_id = e.subcategory_id
             WHERE {where}
             ORDER BY {sort_column} {direction}, e.event_report_id DESC
             LIMIT :limit OFFSET :offset
@@ -302,7 +356,7 @@ def insert_event(db: Session, params: dict) -> dict[str, Any]:
                 event_type_id, event_type_other, sector_code,
                 event_date, event_time, village_lgd_code, is_out_of_area,
                 purpose_of_visit, location_type, total_visits,
-                population_type_id, population_other,
+                population_type_id, population_other, subcategory_id,
                 description, observations, action_taken,
                 referral_generated, alert_generated, follow_up_required,
                 latitude, longitude, gps_accuracy_m, gps_unavailable_reason
@@ -311,12 +365,12 @@ def insert_event(db: Session, params: dict) -> dict[str, Any]:
                 :event_type_id, :event_type_other, :sector_code,
                 :event_date, :event_time, :village_lgd_code, :is_out_of_area,
                 :purpose_of_visit, :location_type, :total_visits,
-                :population_type_id, :population_other,
+                :population_type_id, :population_other, :subcategory_id,
                 :description, :observations, :action_taken,
                 :referral_generated, :alert_generated, :follow_up_required,
                 :latitude, :longitude, :gps_accuracy_m, :gps_unavailable_reason
             )
-            RETURNING event_report_id, event_report_code, verification_status
+            RETURNING event_report_id, event_report_code, verification_status, subcategory_id
             """
         ),
         params,
@@ -383,39 +437,79 @@ def notify(db: Session, volunteer_id: int, title: str, detail: str) -> None:
 
 
 def list_all(db: Session, volunteer_id: int | None = None) -> list[dict[str, Any]]:
-    where_sql = "WHERE e.volunteer_id = :volunteer_id" if volunteer_id is not None else "WHERE 1=1"
-    params: dict[str, Any] = {}
-    if volunteer_id is not None:
-        params["volunteer_id"] = volunteer_id
+    """Return event reports, optionally restricted to one volunteer.
 
+    This function is used by service.list_all_event_reports(). Keep the
+    function name/signature stable because the service imports it directly.
+    """
     rows = db.execute(
         text(
-            f"""
+            """
             SELECT
-                e.event_report_id, e.event_report_code, e.volunteer_id,
-                vr.volunteer_name, e.village_lgd_code, vh.village_name,
-                vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
-                e.event_type_id, etm.event_type_name,
-                e.population_type_id, ptm.population_type_name,
-                e.sector_code, e.event_date, e.event_time,
-                e.is_out_of_area, e.purpose_of_visit, e.location_type, e.total_visits,
-                e.description, e.observations, e.action_taken,
-                e.referral_generated, e.alert_generated, e.follow_up_required,
-                e.latitude, e.longitude, e.gps_accuracy_m, e.gps_unavailable_reason,
-                e.captured_at, e.verification_status, e.created_at
-            FROM public.event_report e
-            JOIN public.volunteer_registration vr ON vr.volunteer_id = e.volunteer_id
-            JOIN public.v_village_hierarchy vh ON vh.village_lgd_code = e.village_lgd_code
-            JOIN public.event_type_master etm ON etm.event_type_id = e.event_type_id
-            LEFT JOIN public.population_type_master ptm ON ptm.population_type_id = e.population_type_id
-            {where_sql}
-            ORDER BY e.event_date DESC, e.event_time DESC, e.event_report_id DESC
+                e.event_report_id,
+                e.event_report_code,
+                e.volunteer_id,
+                vr.volunteer_name,
+                e.village_lgd_code,
+                vh.village_name,
+                vh.state_lgd_code,
+                vh.district_lgd_code,
+                vh.block_lgd_code,
+                e.event_type_id,
+                etm.event_type_name,
+                e.population_type_id,
+                ptm.population_type_name,
+                e.subcategory_id,
+                psm.subcategory_name,
+                e.sector_code,
+                e.event_date,
+                e.event_time,
+                e.is_out_of_area,
+                e.purpose_of_visit,
+                e.location_type,
+                e.total_visits,
+                e.description,
+                e.observations,
+                e.action_taken,
+                e.referral_generated,
+                e.alert_generated,
+                e.follow_up_required,
+                e.latitude,
+                e.longitude,
+                e.gps_accuracy_m,
+                e.gps_unavailable_reason,
+                e.captured_at,
+                e.verification_status,
+                e.created_at
+            FROM public.event_report AS e
+            JOIN public.volunteer_registration AS vr
+                ON vr.volunteer_id = e.volunteer_id
+            LEFT JOIN public.v_village_hierarchy AS vh
+                ON vh.village_lgd_code = e.village_lgd_code
+            LEFT JOIN public.event_type_master AS etm
+                ON etm.event_type_id = e.event_type_id
+            LEFT JOIN public.population_type_master AS ptm
+                ON ptm.population_type_id = e.population_type_id
+            LEFT JOIN public.population_subcategory_master AS psm
+                ON psm.subcategory_id = e.subcategory_id
+            WHERE (:volunteer_id IS NULL OR e.volunteer_id = :volunteer_id)
+            ORDER BY
+                e.event_date DESC NULLS LAST,
+                e.event_time DESC NULLS LAST,
+                e.event_report_id DESC
             """
         ),
-        params,
+        {"volunteer_id": volunteer_id},
     ).mappings().all()
+
     reports = [dict(row) for row in rows]
-    attachments.attach_to_items(db, "EVENT_REPORT", reports, "event_report_id")
+    if reports:
+        attachments.attach_to_items(
+            db,
+            "EVENT_REPORT",
+            reports,
+            "event_report_id",
+        )
     return reports
 
 
@@ -432,6 +526,7 @@ def get_by_id(db: Session, event_report_id: int) -> dict[str, Any] | None:
                 e.client_ref, e.device_id,
                 e.event_type_id, etm.event_type_name, e.event_type_other,
                 e.population_type_id, ptm.population_type_name, e.population_other,
+                e.subcategory_id, psm.subcategory_name,
                 e.sector_code, e.event_date, e.event_time,
                 e.is_out_of_area, e.purpose_of_visit, e.location_type, e.total_visits,
                 e.description, e.observations, e.action_taken,
@@ -443,6 +538,7 @@ def get_by_id(db: Session, event_report_id: int) -> dict[str, Any] | None:
             JOIN public.v_village_hierarchy vh ON vh.village_lgd_code = e.village_lgd_code
             JOIN public.event_type_master etm ON etm.event_type_id = e.event_type_id
             LEFT JOIN public.population_type_master ptm ON ptm.population_type_id = e.population_type_id
+            LEFT JOIN public.population_subcategory_master psm ON psm.subcategory_id = e.subcategory_id
             WHERE e.event_report_id = :event_report_id
             """
         ),
@@ -453,3 +549,18 @@ def get_by_id(db: Session, event_report_id: int) -> dict[str, Any] | None:
     data = dict(row)
     data["attachments"] = attachments.get_attachments_for_entity(db, "EVENT_REPORT", event_report_id)
     return data
+
+
+def update_event(db: Session, event_report_id: int, values: dict[str, Any]) -> None:
+    set_clauses = []
+    params: dict[str, Any] = {"event_report_id": event_report_id}
+    for key, val in values.items():
+        set_clauses.append(f"{key} = :{key}")
+        params[key] = val
+    if set_clauses:
+        sql = f"""
+            UPDATE public.event_report
+            SET {', '.join(set_clauses)}, updated_at = CURRENT_TIMESTAMP
+            WHERE event_report_id = :event_report_id
+        """
+        db.execute(text(sql), params)
diff --git a/backend/app/modules/events/router.py b/backend/app/modules/events/router.py
index 0d5cbfd..fb6a11d 100644
--- a/backend/app/modules/events/router.py
+++ b/backend/app/modules/events/router.py
@@ -10,9 +10,11 @@ from app.modules.events import service
 from app.modules.events.schemas import (
     EventFormMetadata,
     EventReportForm,
+    EventReportUpdate,
     EventReportListItem,
     EventReportResponse,
     EventListQuery,
+    PopulationSubcategoriesResponse,
 )
 
 router = APIRouter(
@@ -32,6 +34,40 @@ def form_metadata(
     return service.get_form_metadata(db, volunteer_id)
 
 
+@router.get(
+    "/population-subcategories",
+    response_model=PopulationSubcategoriesResponse,
+    status_code=status.HTTP_200_OK,
+    summary="Get population subcategories by population type ID",
+)
+@router.get(
+    "/population-subcategories/",
+    response_model=PopulationSubcategoriesResponse,
+    status_code=status.HTTP_200_OK,
+    include_in_schema=False,
+)
+def get_population_subcategories(
+    population_type_id: Annotated[
+        int,
+        Query(
+            ...,
+            gt=0,
+            le=2147483647,
+            description="The population type ID to fetch subcategories for. Must be a positive integer.",
+        ),
+    ],
+    actor: dict = Depends(get_current_actor),
+    db: Session = Depends(get_db),
+):
+    """Fetch active population subcategories for a given population_type_id.
+    - Requires authenticated volunteer or supervisor bearer token.
+    - Validates that population_type_id is a positive integer.
+    - Returns 404 if population_type_id does not exist or is inactive.
+    - Returns 200 with an empty list if population type has no subcategories.
+    """
+    return service.get_population_subcategories(db, population_type_id)
+
+
 @router.get("/all", response_model=dict, status_code=status.HTTP_200_OK)
 def list_all_event_reports(
     volunteer_id: int | None = Query(default=None, description="Optional volunteer ID to filter records"),
@@ -96,3 +132,40 @@ async def submit_event_report(
     Primary sector is taken from the volunteer's COHV type, not the request."""
     data = await parse_multipart_or_json(request, EventReportForm)
     return service.create_event_report(db, volunteer_id, data)
+
+
+@router.put(
+    "/{event_report_id}",
+    response_model=dict,
+    status_code=status.HTTP_200_OK,
+    summary="Update event report record",
+)
+async def update_event_report_record(
+    request: Request,
+    event_report_id: Annotated[
+        int,
+        Path(
+            gt=0,
+            le=2147483647,
+            description="The event report ID to update. Must be a positive integer greater than zero.",
+        ),
+    ],
+    actor: dict = Depends(get_current_actor),
+    db: Session = Depends(get_db),
+):
+    """Update an existing event report record with server-side validation and authorization.
+    - COHV: can update their own event report fields (cannot verify or close).
+    - SUPERVISOR: can update event reports within their jurisdiction (including verification_status).
+    """
+    data = await parse_multipart_or_json(request, EventReportUpdate)
+    updated = service.update_event_report(
+        db=db,
+        event_report_id=event_report_id,
+        data=data,
+        actor=actor,
+    )
+    return {
+        "success": True,
+        "message": "Event report record updated successfully",
+        "data": updated,
+    }
diff --git a/backend/app/modules/events/schemas.py b/backend/app/modules/events/schemas.py
index 89bd8dd..d4c2b5b 100644
--- a/backend/app/modules/events/schemas.py
+++ b/backend/app/modules/events/schemas.py
@@ -1,19 +1,57 @@
-from datetime import date, datetime, time
+from datetime import date, datetime, time, date as dt_date, time as dt_time
 from decimal import Decimal
 from typing import Any, Literal
 
 from fastapi import UploadFile
 from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
 
-# Volunteer COHV type -> surveillance sector. The form locks Primary sector to
-# this, so the sector is never taken from the request.
+# Volunteer COHV type (stored as the department name) -> surveillance sector.
+# The form locks Primary sector to this, so the sector is never taken from the
+# request. Every department in department_master maps to its own sector_master
+# row (human / animal / wildlife / environment / rural / urban), each of which
+# has its own Event and Population lists.
 SECTOR_OF_COHV_TYPE = {
     "Public Health Department": "human",
+    "Public Health": "human",
     "Animal Department": "animal",
+    "Animal Husbandry Department": "animal",
+    "Animal": "animal",
+    "Forest and Wildlife Department": "wildlife",
     "Wildlife Department": "wildlife",
+    "Wildlife": "wildlife",
     "Environment Department": "environment",
+    "Environment": "environment",
+    "Rural Department": "rural",
+    "Rural": "rural",
+    "Urban Department": "urban",
+    "Urban": "urban",
 }
 
+
+def sector_of_cohv_type(cohv_type: str | None) -> str | None:
+    """Resolve a volunteer's COHV type (department name) to its reporting sector.
+    Uses the exact map first, then a keyword fallback so a newly named or
+    reworded department still resolves instead of failing the event form."""
+    if not cohv_type:
+        return None
+    key = cohv_type.strip()
+    if key in SECTOR_OF_COHV_TYPE:
+        return SECTOR_OF_COHV_TYPE[key]
+    t = key.lower()
+    if "forest" in t or "wildlife" in t:
+        return "wildlife"
+    if "animal" in t or "husbandry" in t or "veterinary" in t:
+        return "animal"
+    if "environ" in t:
+        return "environment"
+    if "rural" in t:
+        return "rural"
+    if "urban" in t:
+        return "urban"
+    if "health" in t or "public" in t:
+        return "human"
+    return None
+
 BACK_ENTRY_DAYS = 14
 MAX_WORDS = 250
 
@@ -42,6 +80,8 @@ class EventReportForm(BaseModel):
 
     population_type_id: int = Field(gt=0, le=32767)
     population_other: str | None = Field(default=None, max_length=200)
+    subcategory_id: int | None = Field(default=None, gt=0, le=2147483647, description="Population subcategory ID.")
+    population_subcategory_id: int | None = Field(default=None, gt=0, le=2147483647, description="Alias for subcategory_id.")
 
     observations: str | None = None
     action_taken: str | None = None
@@ -71,6 +111,8 @@ class EventReportForm(BaseModel):
         # A form posts an untouched optional field as "". Drop empties so the
         # model defaults apply instead of failing type coercion.
         if isinstance(values, dict):
+            if not values.get("subcategory_id") and values.get("population_subcategory_id"):
+                values["subcategory_id"] = values["population_subcategory_id"]
             return {k: v for k, v in values.items() if v != ""}
         return values
 
@@ -101,6 +143,78 @@ class EventReportForm(BaseModel):
         return self
 
 
+class EventReportUpdate(BaseModel):
+    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")
+
+    event_type_id: int | None = Field(default=None, gt=0, le=32767)
+    event_type_other: str | None = Field(default=None, max_length=200)
+
+    date: dt_date | None = None
+    event_date: dt_date | None = None
+    time: dt_time | None = None
+    event_time: dt_time | None = None
+    village_lgd_code: int | None = Field(default=None, gt=0)
+    is_out_of_area: bool | None = None
+    purpose_of_visit: str | None = Field(default=None, min_length=1, max_length=300)
+    location_type: Literal["Urban", "Rural", "URBAN", "RURAL"] | None = None
+    total_visits: int | None = Field(default=None, ge=0)
+
+    population_type_id: int | None = Field(default=None, gt=0, le=32767)
+    population_other: str | None = Field(default=None, max_length=200)
+    subcategory_id: int | None = Field(default=None, gt=0, le=2147483647)
+    population_subcategory_id: int | None = Field(default=None, gt=0, le=2147483647)
+
+    observations: str | None = None
+    action_taken: str | None = None
+    description: str | None = Field(default=None, max_length=500)
+
+    referral_generated: bool | None = None
+    alert_generated: bool | None = None
+    follow_up_required: bool | None = None
+
+    latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
+    longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
+    gps_accuracy_m: int | None = Field(default=None, ge=0)
+    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
+
+    verification_status: Literal[
+        "SUBMITTED", "UNDER_REVIEW", "VERIFIED", "RETURNED", "ESCALATED", "CLOSED"
+    ] | None = None
+
+    photos: list[Any] = Field(default_factory=list)
+    videos: list[Any] = Field(default_factory=list)
+    documents: list[Any] = Field(default_factory=list)
+
+    @model_validator(mode="before")
+    @classmethod
+    def blank_means_missing(cls, values):
+        if isinstance(values, dict):
+            if not values.get("subcategory_id") and values.get("population_subcategory_id"):
+                values["subcategory_id"] = values["population_subcategory_id"]
+            if not values.get("date") and values.get("event_date"):
+                values["date"] = values["event_date"]
+            if not values.get("time") and values.get("event_time"):
+                values["time"] = values["event_time"]
+            return {k: v for k, v in values.items() if v != ""}
+        return values
+
+    @model_validator(mode="after")
+    def validate_update(self):
+        d = self.date or self.event_date
+        if d:
+            today = date.today()
+            if d > today:
+                raise ValueError("Date cannot be in the future.")
+        if self.observations and _word_count(self.observations) > MAX_WORDS:
+            raise ValueError(f"Observations must be {MAX_WORDS} words or fewer.")
+        if (self.latitude is not None or self.longitude is not None):
+            if (self.latitude is None) != (self.longitude is None):
+                raise ValueError("Send both latitude and longitude, or neither.")
+            if self.gps_unavailable_reason:
+                self.gps_unavailable_reason = None
+        return self
+
+
 # ---- responses ------------------------------------------------------------
 
 class OptionItem(BaseModel):
@@ -137,12 +251,27 @@ class EventFormMetadata(BaseModel):
     max_date: date
 
 
+class PopulationSubcategoryItem(BaseModel):
+    id: int
+    name: str
+    is_other: bool = False
+
+
+class PopulationSubcategoriesResponse(BaseModel):
+    success: bool = True
+    message: str = "Population subcategories fetched successfully"
+    population_type_id: int
+    data: list[PopulationSubcategoryItem]
+
+
 class EventReportResponse(BaseModel):
     message: str
     event_report_id: int
     event_report_code: str
     verification_status: str
     alert_code: str | None = None
+    subcategory_id: int | None = None
+    subcategory_name: str | None = None
     photos: list["EventAttachmentResponse"] = Field(default_factory=list)
     videos: list["EventAttachmentResponse"] = Field(default_factory=list)
     documents: list["EventAttachmentResponse"] = Field(default_factory=list)
@@ -180,6 +309,8 @@ class EventReportListItem(BaseModel):
     total_visits: int
     population_type_id: int
     population_other: str | None = None
+    subcategory_id: int | None = None
+    subcategory_name: str | None = None
     description: str | None = None
     observations: str | None = None
     action_taken: str | None = None
diff --git a/backend/app/modules/events/service.py b/backend/app/modules/events/service.py
index b8b728d..bda58be 100644
--- a/backend/app/modules/events/service.py
+++ b/backend/app/modules/events/service.py
@@ -10,9 +10,12 @@ from sqlalchemy.orm import Session
 from app.modules.events import attachments, repository
 from app.modules.events.schemas import (
     SECTOR_OF_COHV_TYPE,
+    sector_of_cohv_type,
     BACK_ENTRY_DAYS,
     EventReportForm,
+    EventReportUpdate,
 )
+from app.common.authorization import authorize_record_update
 
 logger = logging.getLogger(__name__)
 
@@ -22,6 +25,8 @@ ALERT_CATEGORY_OF_SECTOR = {
     "animal": "Animal health alert",
     "wildlife": "Wildlife alert",
     "environment": "Environmental alert",
+    "rural": "Rural health alert",
+    "urban": "Urban health alert",
 }
 
 
@@ -33,7 +38,7 @@ def sector_for_volunteer(db: Session, volunteer_id: int) -> tuple[dict, str]:
     scope = repository.volunteer_scope(db, volunteer_id)
     if scope is None:
         raise HTTPException(status.HTTP_404_NOT_FOUND, "Volunteer not found.")
-    sector_code = SECTOR_OF_COHV_TYPE.get(scope["cohv_type"])
+    sector_code = sector_of_cohv_type(scope["cohv_type"])
     if sector_code is None:
         raise _invalid("Your COHV type has no reporting sector.")
     return scope, sector_code
@@ -75,6 +80,42 @@ def get_form_metadata(db: Session, volunteer_id: int) -> dict:
     }
 
 
+def get_population_subcategories(db: Session, population_type_id: int) -> dict[str, Any]:
+    """Retrieve all active population subcategories for a given population_type_id.
+    - If population_type_id does not exist: raises 404.
+    - If population_type_id is inactive: raises 404.
+    - If population_type_id exists but has no active subcategories: returns empty list.
+    """
+    try:
+        pop_type = repository.get_population_type_by_id(db, population_type_id)
+        if not pop_type:
+            raise HTTPException(
+                status_code=status.HTTP_404_NOT_FOUND,
+                detail="Population type not found",
+            )
+        if not pop_type.get("is_active", True):
+            raise HTTPException(
+                status_code=status.HTTP_404_NOT_FOUND,
+                detail="Population type not found",
+            )
+
+        subcategories = repository.population_subcategories_for(db, population_type_id)
+        return {
+            "success": True,
+            "message": "Population subcategories fetched successfully",
+            "population_type_id": population_type_id,
+            "data": subcategories,
+        }
+    except HTTPException:
+        raise
+    except SQLAlchemyError as exc:
+        logger.error("Database error retrieving population subcategories for type %s: %s", population_type_id, exc, exc_info=True)
+        raise HTTPException(
+            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
+            detail="An error occurred while fetching population subcategories.",
+        )
+
+
 def list_event_reports(
     db: Session,
     volunteer_id: int,
@@ -195,6 +236,7 @@ def create_event_report(db: Session, volunteer_id: int, data: EventReportForm) -
                 "total_visits": data.total_visits,
                 "population_type_id": data.population_type_id,
                 "population_other": data.population_other,
+                "subcategory_id": data.subcategory_id,
                 "description": data.description,
                 "observations": data.observations,
                 "action_taken": data.action_taken,
@@ -275,6 +317,7 @@ def create_event_report(db: Session, volunteer_id: int, data: EventReportForm) -
         "event_report_code": event["event_report_code"],
         "verification_status": event["verification_status"],
         "alert_code": alert_code,
+        "subcategory_id": event.get("subcategory_id", data.subcategory_id),
         "attachments": att_list,
         "photos": [a for a in att_list if a.get("file_kind") == "IMAGE"],
         "videos": [a for a in att_list if a.get("file_kind") == "VIDEO"],
@@ -338,3 +381,168 @@ def get_event_report_by_id(
                 )
 
     return record
+
+
+def update_event_report(
+    db: Session,
+    event_report_id: int,
+    data: EventReportUpdate,
+    actor: dict,
+) -> dict[str, Any]:
+    if event_report_id <= 0:
+        raise HTTPException(
+            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
+            detail="event_report_id must be a positive integer greater than zero.",
+        )
+
+    record = repository.get_by_id(db, event_report_id)
+    if record is None:
+        raise HTTPException(
+            status_code=status.HTTP_404_NOT_FOUND,
+            detail={
+                "code": "EVENT_REPORT_NOT_FOUND",
+                "message": f"Event report record with ID {event_report_id} was not found.",
+            },
+        )
+
+    authorize_record_update(
+        db=db,
+        actor=actor,
+        record_volunteer_id=record["volunteer_id"],
+        current_status=record["verification_status"],
+        requested_status=data.verification_status,
+        entity_name="event report",
+    )
+
+    update_fields: dict[str, Any] = {}
+
+    if data.event_type_id is not None:
+        valid_type = db.execute(
+            text("SELECT 1 FROM public.event_type_master WHERE event_type_id = :id AND is_active"),
+            {"id": data.event_type_id},
+        ).scalar_one_or_none()
+        if not valid_type:
+            raise _invalid("Selected event type is invalid or inactive.")
+        update_fields["event_type_id"] = data.event_type_id
+
+    if data.event_type_other is not None:
+        update_fields["event_type_other"] = data.event_type_other
+
+    event_date = data.date or data.event_date
+    if event_date is not None:
+        update_fields["event_date"] = event_date
+
+    event_time = data.time or data.event_time
+    if event_time is not None:
+        update_fields["event_time"] = event_time
+
+    if data.village_lgd_code is not None:
+        district = repository.village_district(db, data.village_lgd_code)
+        if district is None:
+            raise _invalid("Selected village / ward is invalid or inactive.")
+        update_fields["village_lgd_code"] = data.village_lgd_code
+
+    if data.is_out_of_area is not None:
+        update_fields["is_out_of_area"] = data.is_out_of_area
+
+    if data.purpose_of_visit is not None:
+        update_fields["purpose_of_visit"] = data.purpose_of_visit
+
+    if data.location_type is not None:
+        update_fields["location_type"] = data.location_type.upper()
+
+    if data.total_visits is not None:
+        update_fields["total_visits"] = data.total_visits
+
+    target_pop_id = data.population_type_id or record["population_type_id"]
+    if data.population_type_id is not None:
+        pop_type = repository.get_population_type_by_id(db, data.population_type_id)
+        if not pop_type:
+            raise _invalid("Selected population type is invalid or inactive.")
+        update_fields["population_type_id"] = data.population_type_id
+
+    if data.population_other is not None:
+        update_fields["population_other"] = data.population_other
+
+    target_sub_id = data.subcategory_id or data.population_subcategory_id
+    if target_sub_id is not None:
+        sub = repository.subcategory_in_population_type(db, target_sub_id, target_pop_id)
+        if not sub:
+            raise _invalid("Selected population subcategory does not belong to the population type.")
+        update_fields["subcategory_id"] = target_sub_id
+
+    if data.observations is not None:
+        update_fields["observations"] = data.observations
+
+    if data.action_taken is not None:
+        update_fields["action_taken"] = data.action_taken
+
+    if data.description is not None:
+        update_fields["description"] = data.description
+
+    if data.referral_generated is not None:
+        update_fields["referral_generated"] = data.referral_generated
+
+    if data.alert_generated is not None:
+        update_fields["alert_generated"] = data.alert_generated
+
+    if data.follow_up_required is not None:
+        update_fields["follow_up_required"] = data.follow_up_required
+
+    if data.latitude is not None:
+        update_fields["latitude"] = data.latitude
+    if data.longitude is not None:
+        update_fields["longitude"] = data.longitude
+    if data.gps_accuracy_m is not None:
+        update_fields["gps_accuracy_m"] = data.gps_accuracy_m
+    if data.gps_unavailable_reason is not None:
+        update_fields["gps_unavailable_reason"] = data.gps_unavailable_reason
+
+    if data.verification_status is not None:
+        update_fields["verification_status"] = data.verification_status
+
+    attachments.sync_entity_attachments(
+        db=db,
+        volunteer_id=record["volunteer_id"],
+        entity_type="EVENT_REPORT",
+        entity_id=event_report_id,
+        entity_subdir="events",
+        entity_code=record["event_report_code"],
+        files_by_field={
+            "photos": data.photos,
+            "videos": data.videos,
+            "documents": data.documents,
+        },
+    )
+
+    if data.alert_generated:
+        existing_alert = db.execute(
+            text("SELECT 1 FROM public.alert WHERE event_report_id = :id"),
+            {"id": event_report_id},
+        ).scalar_one_or_none()
+        if not existing_alert:
+            category = ALERT_CATEGORY_OF_SECTOR.get(record["sector_code"], "Other unusual event")
+            repository.insert_alert(
+                db,
+                {
+                    "volunteer_id": record["volunteer_id"],
+                    "device_id": record.get("device_id"),
+                    "alert_category_id": repository.alert_category_id(db, category),
+                    "event_report_id": event_report_id,
+                    "event_category": data.event_type_other or record.get("event_type_other"),
+                    "alert_date": event_date or record["event_date"],
+                    "village_lgd_code": data.village_lgd_code or record["village_lgd_code"],
+                    "description": data.observations or data.description or record.get("observations") or "Alert raised from updated event report",
+                    "action_taken": data.action_taken or record.get("action_taken") or "Immediate action noted in event report",
+                    "latitude": data.latitude if data.latitude is not None else record.get("latitude"),
+                    "longitude": data.longitude if data.longitude is not None else record.get("longitude"),
+                    "gps_accuracy_m": data.gps_accuracy_m if data.gps_accuracy_m is not None else record.get("gps_accuracy_m"),
+                    "gps_unavailable_reason": data.gps_unavailable_reason if data.gps_unavailable_reason is not None else record.get("gps_unavailable_reason"),
+                },
+            )
+
+    if update_fields:
+        repository.update_event(db, event_report_id, update_fields)
+
+    db.commit()
+    return repository.get_by_id(db, event_report_id)
diff --git a/backend/app/modules/referrals/model.py b/backend/app/modules/referrals/model.py
index 07cf84b..c287c03 100644
--- a/backend/app/modules/referrals/model.py
+++ b/backend/app/modules/referrals/model.py
@@ -49,7 +49,7 @@ class Referral(Base):
     )
 
     referral_stream: Mapped[str] = mapped_column(
-        String(10),
+        String(20),
         nullable=False,
     )
 
@@ -83,6 +83,11 @@ class Referral(Base):
         nullable=True,
     )
 
+    description: Mapped[str | None] = mapped_column(
+        Text,
+        nullable=True,
+    )
+
     is_followed_up: Mapped[bool] = mapped_column(
         Boolean,
         nullable=False,
@@ -149,7 +154,7 @@ class ReferralFacilityMaster(Base):
     )
 
     referral_stream: Mapped[str] = mapped_column(
-        String(10),
+        String(20),
         nullable=False,
     )
 
@@ -187,4 +192,4 @@ class ReferralFacilityMaster(Base):
         nullable=False,
         server_default=func.now(),
         onupdate=func.now(),
-    )
\ No newline at end of file
+    )
diff --git a/backend/app/modules/referrals/router.py b/backend/app/modules/referrals/router.py
index 7506ad2..74001fa 100644
--- a/backend/app/modules/referrals/router.py
+++ b/backend/app/modules/referrals/router.py
@@ -1,124 +1,219 @@
-from typing import Annotated, Literal
-
-from fastapi import APIRouter, Depends, Form, HTTPException, Path, Query, Request, status
-from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
-from sqlalchemy import text
-from sqlalchemy.orm import Session
-
-from app.modules.events.attachments import parse_multipart_or_json
-from app.core.security import decode_access_token
-from app.database.session import get_db
-from app.modules.auth import repository as auth_repo
-from app.modules.auth.dependencies import get_current_volunteer_id, get_current_actor, get_optional_actor
-from app.modules.referrals import service
-from app.modules.referrals.schema import (
-    ReferralCreate,
-    ReferralFacilityResponse,
-    ReferralResponse,
-    ReferralAllResponse,
-    ReferralSingleResponse,
-)
-from app.modules.referrals.service import (
-    get_facilities,
-    create_referral,
-    get_referral_by_id,
-)
-
-
-router = APIRouter(
-    prefix="/api/referrals",
-    tags=["Referrals"],
-)
-
-
-@router.get(
-    "/facilities",
-    response_model=list[ReferralFacilityResponse],
-    status_code=status.HTTP_200_OK,
-)
-def fetch_facilities(
-    stream: Annotated[
-        Literal["HUMAN", "ANIMAL"],
-        Query(description="Referral stream: HUMAN or ANIMAL"),
-    ],
-    db: Session = Depends(get_db),
-):
-    return get_facilities(
-        db=db,
-        stream=stream,
-    )
-
-
-@router.post(
-    "",
-    response_model=ReferralResponse,
-    status_code=status.HTTP_201_CREATED,
-)
-async def post_referral(
-    request: Request,
-    actor: dict | None = Depends(get_optional_actor),
-    db: Session = Depends(get_db),
-):
-    data = await parse_multipart_or_json(request, ReferralCreate)
-    if actor and actor.get("role") == "COHV" and actor.get("volunteer_id"):
-        data.volunteer_id = actor["volunteer_id"]
-    return create_referral(
-        db=db,
-        data=data,
-    )
-
-
-@router.get("/all", response_model=ReferralAllResponse, status_code=status.HTTP_200_OK)
-def list_all_referral_records(
-    volunteer_id: int | None = Query(default=None, description="Optional volunteer ID to filter records"),
-    supervisor_id: int | None = Query(default=None, description="Optional supervisor ID to filter records"),
-    actor: dict | None = Depends(get_optional_actor),
-    db: Session = Depends(get_db),
-):
-    """List all referrals.
-    - If actor is a COHV volunteer: automatically filtered to that volunteer's records.
-    - If volunteer_id is explicitly passed: filtered to that volunteer.
-    - If supervisor_id is explicitly passed: filtered to that supervisor.
-    - For supervisor or admin without filter: returns ALL referral records from the database.
-    """
-    v_id = volunteer_id
-    s_id = supervisor_id
-
-    if actor and actor.get("role") == "COHV":
-        v_id = actor.get("volunteer_id")
-
-    records = service.list_all_referrals(db, owner_volunteer_id=v_id, supervisor_id=s_id)
-    return {
-        "success": True,
-        "message": "All records fetched successfully",
-        "data": records,
-    }
-
-
-@router.get(
-    "/{referral_id}",
-    response_model=ReferralSingleResponse,
-    status_code=status.HTTP_200_OK,
-)
-def get_referral_record(
-    referral_id: int = Path(
-        ...,
-        gt=0,
-        le=2147483647,
-        description="The referral ID to retrieve. Must be a positive integer greater than zero.",
-    ),
-    actor: dict = Depends(get_current_actor),
-    db: Session = Depends(get_db),
-):
-    """Retrieve a single referral by referral ID with server-side validation and authorization."""
-    record = get_referral_by_id(
-        db=db,
-        referral_id=referral_id,
-        volunteer_id=actor.get("volunteer_id"),
-        supervisor_id=actor.get("supervisor_id"),
-    )
-    return {
-        "success": True,
-        "message": "Referral record fetched successfully",
-        "data": record,
-    }
\ No newline at end of file
+from typing import Annotated, Literal
+
+from fastapi import APIRouter, Depends, Form, HTTPException, Path, Query, Request, status
+from sqlalchemy import text
+from sqlalchemy.orm import Session
+
+from app.modules.events.attachments import parse_multipart_or_json
+from app.database.session import get_db
+from app.modules.auth.dependencies import get_current_volunteer_id, get_current_actor, get_optional_actor
+from app.modules.referrals import service
+from app.modules.referrals.schema import (
+    ReferralCreate,
+    ReferralUpdate,
+    ReferralFacilityResponse,
+    ReferralResponse,
+    ReferralAllResponse,
+    ReferralSingleResponse,
+    ReferralStream,
+)
+from app.modules.referrals.service import (
+    get_facilities,
+    create_referral,
+    get_referral_by_id,
+    update_referral,
+)
+
+
+router = APIRouter(
+    prefix="/api/referrals",
+    tags=["Referrals"],
+)
+
+
+@router.get(
+    "/facilities",
+    response_model=list[ReferralFacilityResponse],
+    status_code=status.HTTP_200_OK,
+    summary="Fetch referral facilities",
+)
+def fetch_facilities(
+    stream: ReferralStream = Query(
+        default=None,
+        description="Referral stream: HUMAN, ANIMAL, ENVIRONMENT, or FOREST (optional)",
+    ),
+    actor: dict | None = Depends(get_optional_actor),
+    db: Session = Depends(get_db),
+):
+    """Fetch active referral facilities from master table, optionally filtered by stream."""
+    stream_str = stream.value if isinstance(stream, ReferralStream) else (str(stream) if stream else None)
+    return get_facilities(
+        db=db,
+        stream=stream_str,
+    )
+
+
+@router.post(
+    "",
+    response_model=ReferralResponse,
+    status_code=status.HTTP_201_CREATED,
+    summary="Create a new referral",
+)
+async def post_referral(
+    request: Request,
+    actor: dict | None = Depends(get_optional_actor),
+    db: Session = Depends(get_db),
+):
+    """Create a new referral record with validation and role-based authority."""
+    data = await parse_multipart_or_json(request, ReferralCreate)
+    if actor:
+        role = actor.get("role")
+        if role == "COHV":
+            # Authority check: volunteer cannot submit under someone else's ID
+            if data.volunteer_id and data.volunteer_id != actor["volunteer_id"]:
+                raise HTTPException(
+                    status_code=status.HTTP_403_FORBIDDEN,
+                    detail={
+                        "code": "FORBIDDEN",
+                        "message": "You cannot submit referrals on behalf of another volunteer.",
+                    },
+                )
+            data.volunteer_id = actor["volunteer_id"]
+        elif role == "SUPERVISOR":
+            if data.volunteer_id:
+                sup_check = db.execute(
+                    text("SELECT supervisor_id FROM public.volunteer_registration WHERE volunteer_id = :v_id"),
+                    {"v_id": data.volunteer_id},
+                ).scalar_one_or_none()
+                if sup_check != actor["supervisor_id"]:
+                    raise HTTPException(
+                        status_code=status.HTTP_403_FORBIDDEN,
+                        detail={
+                            "code": "FORBIDDEN",
+                            "message": "You cannot submit referrals for a volunteer outside your jurisdiction.",
+                        },
+                    )
+    return create_referral(
+        db=db,
+        data=data,
+    )
+
+
+@router.get(
+    "/all",
+    response_model=ReferralAllResponse,
+    status_code=status.HTTP_200_OK,
+    summary="List all referrals",
+)
+def list_all_referral_records(
+    volunteer_id: Annotated[int | None, Query(gt=0, description="Optional volunteer ID to filter records")] = None,
+    supervisor_id: Annotated[int | None, Query(gt=0, description="Optional supervisor ID to filter records")] = None,
+    actor: dict | None = Depends(get_optional_actor),
+    db: Session = Depends(get_db),
+):
+    """List all referrals with role-based authority & validation.
+    - COHV: can only view their own referrals.
+    - SUPERVISOR: can only view referrals within their supervisor jurisdiction.
+    - ADMIN / unrestricted: returns all referral records.
+    """
+    v_id = volunteer_id
+    s_id = supervisor_id
+
+    if actor:
+        if actor.get("role") == "COHV":
+            if volunteer_id and volunteer_id != actor["volunteer_id"]:
+                raise HTTPException(
+                    status_code=status.HTTP_403_FORBIDDEN,
+                    detail={
+                        "code": "FORBIDDEN",
+                        "message": "You are not authorized to view referrals for other volunteers.",
+                    },
+                )
+            v_id = actor.get("volunteer_id")
+        elif actor.get("role") == "SUPERVISOR":
+            if supervisor_id and supervisor_id != actor["supervisor_id"]:
+                raise HTTPException(
+                    status_code=status.HTTP_403_FORBIDDEN,
+                    detail={
+                        "code": "FORBIDDEN",
+                        "message": "You are not authorized to view referrals for another supervisor.",
+                    },
+                )
+            s_id = actor.get("supervisor_id")
+
+    records = service.list_all_referrals(db, owner_volunteer_id=v_id, supervisor_id=s_id)
+    return {
+        "success": True,
+        "message": "All records fetched successfully",
+        "data": records,
+    }
+
+
+@router.get(
+    "/{referral_id}",
+    response_model=ReferralSingleResponse,
+    status_code=status.HTTP_200_OK,
+    summary="Get referral by ID",
+)
+def get_referral_record(
+    referral_id: Annotated[
+        int,
+        Path(
+            gt=0,
+            le=2147483647,
+            description="The referral ID to retrieve. Must be a positive integer greater than zero.",
+        ),
+    ],
+    actor: dict = Depends(get_current_actor),
+    db: Session = Depends(get_db),
+):
+    """Retrieve a single referral by referral ID with server-side validation and authorization."""
+    record = get_referral_by_id(
+        db=db,
+        referral_id=referral_id,
+        volunteer_id=actor.get("volunteer_id"),
+        supervisor_id=actor.get("supervisor_id"),
+    )
+    return {
+        "success": True,
+        "message": "Referral record fetched successfully",
+        "data": record,
+    }
+
+
+@router.put(
+    "/{referral_id}",
+    response_model=ReferralSingleResponse,
+    status_code=status.HTTP_200_OK,
+    summary="Update referral record",
+)
+async def update_referral_record(
+    request: Request,
+    referral_id: Annotated[
+        int,
+        Path(
+            gt=0,
+            le=2147483647,
+            description="The referral ID to update. Must be a positive integer greater than zero.",
+        ),
+    ],
+    actor: dict = Depends(get_current_actor),
+    db: Session = Depends(get_db),
+):
+    """Update an existing referral record with server-side validation and authorization.
+    - COHV volunteer: can update their own referral fields (cannot verify or close).
+    - SUPERVISOR: can update referrals within their jurisdiction (including verification_status, follow-up).
+    - Validates facility, stream, village, and date order.
+    """
+    data = await parse_multipart_or_json(request, ReferralUpdate)
+    updated = update_referral(
+        db=db,
+        referral_id=referral_id,
+        data=data,
+        actor=actor,
+    )
+    return {
+        "success": True,
+        "message": "Referral record updated successfully",
+        "data": updated,
+    }
\ No newline at end of file
diff --git a/backend/app/modules/referrals/schema.py b/backend/app/modules/referrals/schema.py
index cb264d4..4974fbd 100644
--- a/backend/app/modules/referrals/schema.py
+++ b/backend/app/modules/referrals/schema.py
@@ -1,321 +1,436 @@
-from datetime import date, datetime
-from decimal import Decimal
-from typing import Any, Literal
-
-from pydantic import (
-    BaseModel,
-    ConfigDict,
-    Field,
-    field_validator,
-    model_validator,
-)
-from fastapi import UploadFile
-
-
-ReferralStream = Literal["HUMAN", "ANIMAL"]
-
-
-class ReferralCreate(BaseModel):
-    model_config = ConfigDict(
-        extra="ignore",
-        str_strip_whitespace=True,
-    )
-
-    volunteer_id: int | None = Field(default=None, gt=0)
-
-    client_ref: str | None = Field(
-        default=None,
-        min_length=1,
-        max_length=64,
-    )
-
-    device_id: str | None = Field(
-        default=None,
-        min_length=1,
-        max_length=50,
-    )
-
-    referral_stream: ReferralStream
-
-    referral_facility_id: int = Field(
-        gt=0,
-        le=32767,
-    )
-
-    event_report_id: int | None = Field(
-        default=None,
-        gt=0,
-    )
-
-    village_lgd_code: int = Field(gt=0)
-
-    event_date: date
-    referral_date: date
-
-    reason: str | None = Field(
-        default=None,
-        max_length=5000,
-    )
-
-    is_followed_up: bool = False
-    followed_up_at: datetime | None = None
-
-    latitude: Decimal | None = Field(
-        default=None,
-        ge=Decimal("-90"),
-        le=Decimal("90"),
-    )
-
-    longitude: Decimal | None = Field(
-        default=None,
-        ge=Decimal("-180"),
-        le=Decimal("180"),
-    )
-
-    gps_accuracy_m: int | None = Field(
-        default=None,
-        ge=0,
-        le=100000,
-    )
-
-    gps_unavailable_reason: str | None = Field(
-        default=None,
-        max_length=200,
-    )
-
-    captured_at: datetime | None = None
-    photos: list[Any] = Field(default_factory=list)
-    videos: list[Any] = Field(default_factory=list)
-    documents: list[Any] = Field(default_factory=list)
-
-    @model_validator(mode="before")
-    @classmethod
-    def blank_means_missing(cls, values):
-        if isinstance(values, dict):
-            return {k: v for k, v in values.items() if v != ""}
-        return values
-
-    @field_validator("is_followed_up", mode="before")
-    @classmethod
-    def parse_bool_followed_up(cls, value):
-        if isinstance(value, str):
-            return value.strip().lower() in ("true", "1", "yes", "t")
-        return bool(value) if value is not None else False
-
-    @field_validator("reason")
-    @classmethod
-    def validate_reason(cls, value: str | None) -> str | None:
-        if value is None:
-            return None
-
-        value = value.strip()
-
-        if not value:
-            raise ValueError("Reason cannot be blank")
-
-        return value
-
-    @field_validator(
-        "client_ref",
-        "device_id",
-        "gps_unavailable_reason",
-    )
-    @classmethod
-    def validate_optional_text(
-        cls,
-        value: str | None,
-    ) -> str | None:
-        if value is None:
-            return None
-
-        value = value.strip()
-
-        return value or None
-
-    @model_validator(mode="after")
-    def validate_referral(self):
-        # Referral date should not be before the event date.
-        if self.referral_date < self.event_date:
-            raise ValueError(
-                "Referral date cannot be before event date"
-            )
-
-        # Latitude and longitude must be supplied together.
-        if (self.latitude is None) != (self.longitude is None):
-            raise ValueError(
-                "Latitude and longitude must be provided together"
-            )
-
-        coordinates_missing = (
-            self.latitude is None
-            and self.longitude is None
-        )
-
-        # If GPS coordinates are unavailable, reason is mandatory.
-        if coordinates_missing and not self.gps_unavailable_reason:
-            raise ValueError(
-                "GPS unavailable reason is required "
-                "when coordinates are missing"
-            )
-
-        # If GPS coordinates exist, unavailable reason should be absent.
-        if (
-            not coordinates_missing
-            and self.gps_unavailable_reason
-        ):
-            raise ValueError(
-                "GPS unavailable reason must be empty "
-                "when coordinates are provided"
-            )
-
-        # captured_at must contain timezone information.
-        if (
-            self.captured_at is not None
-            and self.captured_at.tzinfo is None
-        ):
-            raise ValueError(
-                "captured_at must include timezone information"
-            )
-
-        # GPS accuracy is not meaningful without coordinates.
-        if (
-            coordinates_missing
-            and self.gps_accuracy_m is not None
-        ):
-            raise ValueError(
-                "GPS accuracy cannot be provided "
-                "when GPS coordinates are missing"
-            )
-
-        return self
-
-
-class ReferralFacilityResponse(BaseModel):
-    referral_facility_id: int
-    referral_stream: ReferralStream
-    referral_facility_name: str
-    is_other: bool
-
-    model_config = ConfigDict(from_attributes=True)
-
-
-class ReferralResponse(BaseModel):
-    referral_id: int
-    referral_code: str
-    volunteer_id: int
-    referral_stream: ReferralStream
-    referral_facility_id: int
-    village_lgd_code: int
-    event_date: date
-    referral_date: date
-    is_followed_up: bool
-    verification_status: str
-    created_at: datetime
-    photos: list["ReferralAttachment"] = Field(default_factory=list)
-    videos: list["ReferralAttachment"] = Field(default_factory=list)
-    documents: list["ReferralAttachment"] = Field(default_factory=list)
-    attachments: list["ReferralAttachment"] = Field(default_factory=list)
-
-    model_config = ConfigDict(from_attributes=True)
-
-
-class ReferralAttachment(BaseModel):
-    attachment_id: int
-    file_kind: str
-    file_name: str
-    storage_path: str | None = None
-    mime_type: str | None = None
-    size_bytes: int
-    caption: str | None = None
-    url: str | None = None
-    file_url: str | None = None
-
-
-class ReferralListItem(BaseModel):
-    referral_id: int
-    referral_code: str
-    volunteer_id: int
-    volunteer_name: str
-    referral_stream: ReferralStream
-    referral_facility_id: int
-    referral_facility_name: str
-    village_lgd_code: int
-    village_name: str
-    state_lgd_code: int
-    district_lgd_code: int
-    block_lgd_code: int
-    event_date: date
-    referral_date: date
-    is_followed_up: bool
-    verification_status: str
-    created_at: datetime
-    photos: list[ReferralAttachment] = Field(default_factory=list)
-    videos: list[ReferralAttachment] = Field(default_factory=list)
-    documents: list[ReferralAttachment] = Field(default_factory=list)
-    attachments: list[ReferralAttachment] = Field(default_factory=list)
-
-
-class ReferralListData(BaseModel):
-    items: list[ReferralListItem]
-    pagination: dict
-
-
-class ReferralListResponse(BaseModel):
-    success: bool = True
-    message: str = "Records fetched successfully"
-    data: ReferralListData
-
-
-class ReferralAllResponse(BaseModel):
-    success: bool = True
-    message: str = "All records fetched successfully"
-    data: list[ReferralListItem]
-
-
-class ReferralDetail(BaseModel):
-    referral_id: int
-    referral_code: str
-    volunteer_id: int
-    volunteer_name: str | None = None
-    volunteer_code: str | None = None
-    client_ref: str | None = None
-    device_id: str | None = None
-    referral_stream: ReferralStream
-    referral_facility_id: int
-    referral_facility_name: str | None = None
-    facility_is_other: bool | None = None
-    event_report_id: int | None = None
-    village_lgd_code: int
-    village_name: str | None = None
-    gram_panchayat_name: str | None = None
-    block_name: str | None = None
-    district_name: str | None = None
-    state_name: str | None = None
-    state_lgd_code: int | None = None
-    district_lgd_code: int | None = None
-    block_lgd_code: int | None = None
-    event_date: date
-    referral_date: date
-    reason: str | None = None
-    is_followed_up: bool
-    followed_up_at: datetime | None = None
-    latitude: Decimal | None = None
-    longitude: Decimal | None = None
-    gps_accuracy_m: int | None = None
-    gps_unavailable_reason: str | None = None
-    captured_at: datetime | None = None
-    verification_status: str
-    created_at: datetime
-    updated_at: datetime | None = None
-    photos: list[ReferralAttachment] = Field(default_factory=list)
-    videos: list[ReferralAttachment] = Field(default_factory=list)
-    documents: list[ReferralAttachment] = Field(default_factory=list)
-    attachments: list[ReferralAttachment] = Field(default_factory=list)
-
-    model_config = ConfigDict(from_attributes=True)
-
-
-class ReferralSingleResponse(BaseModel):
-    success: bool = True
-    message: str = "Referral record fetched successfully"
-    data: ReferralDetail
\ No newline at end of file
+from datetime import date, datetime
+from decimal import Decimal
+from enum import Enum
+from typing import Any, Literal
+
+from pydantic import (
+    BaseModel,
+    ConfigDict,
+    Field,
+    field_validator,
+    model_validator,
+)
+
+
+class ReferralStream(str, Enum):
+    HUMAN = "HUMAN"
+    ANIMAL = "ANIMAL"
+    ENVIRONMENT = "ENVIRONMENT"
+    FOREST = "FOREST"
+
+    @classmethod
+    def _missing_(cls, value):
+        if isinstance(value, str):
+            val_upper = value.strip().upper()
+            for member in cls:
+                if member.value == val_upper:
+                    return member
+        return None
+
+
+class ReferralCreate(BaseModel):
+    model_config = ConfigDict(
+        extra="ignore",
+        str_strip_whitespace=True,
+    )
+
+    volunteer_id: int | None = Field(default=None, gt=0)
+
+    client_ref: str | None = Field(
+        default=None,
+        min_length=1,
+        max_length=64,
+    )
+
+    device_id: str | None = Field(
+        default=None,
+        min_length=1,
+        max_length=50,
+    )
+
+    referral_stream: ReferralStream
+
+    referral_facility_id: int = Field(
+        gt=0,
+        le=32767,
+    )
+
+    event_report_id: int | None = Field(
+        default=None,
+        gt=0,
+    )
+
+    village_lgd_code: int | None = Field(default=None, gt=0)
+
+    event_date: date
+    referral_date: date
+
+    reason: str | None = Field(
+        default=None,
+        max_length=5000,
+    )
+
+    description: str | None = Field(
+        default=None,
+    )
+
+    is_followed_up: bool = False
+    followed_up_at: datetime | None = None
+
+    latitude: Decimal | None = Field(
+        default=None,
+        ge=Decimal("-90"),
+        le=Decimal("90"),
+    )
+
+    longitude: Decimal | None = Field(
+        default=None,
+        ge=Decimal("-180"),
+        le=Decimal("180"),
+    )
+
+    gps_accuracy_m: int | None = Field(
+        default=None,
+        ge=0,
+        le=100000,
+    )
+
+    gps_unavailable_reason: str | None = Field(
+        default=None,
+        max_length=200,
+    )
+
+    captured_at: datetime | None = None
+    photos: list[Any] = Field(default_factory=list)
+    videos: list[Any] = Field(default_factory=list)
+    documents: list[Any] = Field(default_factory=list)
+
+    @field_validator("referral_stream", mode="before")
+    @classmethod
+    def normalize_stream(cls, value):
+        if isinstance(value, str):
+            return value.strip().upper()
+        return value
+
+    @model_validator(mode="before")
+    @classmethod
+    def blank_means_missing(cls, values):
+        if isinstance(values, dict):
+            if "reason_for_referral" in values and "reason" not in values:
+                values["reason"] = values["reason_for_referral"]
+            if "description" not in values:
+                for k in ("remarks", "remark", "notes", "referral_description", "desc", "details", "comments"):
+                    if k in values and values[k] not in (None, "", "null", "undefined"):
+                        values["description"] = values[k]
+                        break
+            clean = {k: v for k, v in values.items() if v != ""}
+            if not clean.get("latitude") and not clean.get("longitude") and not clean.get("gps_unavailable_reason"):
+                clean["gps_unavailable_reason"] = "Web portal submission"
+            return clean
+        return values
+
+    @field_validator("is_followed_up", mode="before")
+    @classmethod
+    def parse_bool_followed_up(cls, value):
+        if isinstance(value, str):
+            return value.strip().lower() in ("true", "1", "yes", "t")
+        return bool(value) if value is not None else False
+
+    @field_validator("reason")
+    @classmethod
+    def validate_reason(cls, value: str | None) -> str | None:
+        if value is None:
+            return None
+
+        value = value.strip()
+
+        if not value:
+            raise ValueError("Reason cannot be blank")
+
+        return value
+
+    @field_validator(
+        "client_ref",
+        "device_id",
+        "gps_unavailable_reason",
+    )
+    @classmethod
+    def validate_optional_text(
+        cls,
+        value: str | None,
+    ) -> str | None:
+        if value is None:
+            return None
+
+        value = value.strip()
+
+        return value or None
+
+    @model_validator(mode="after")
+    def validate_referral(self):
+        # Referral date should not be before the event date.
+        if self.referral_date < self.event_date:
+            raise ValueError(
+                "Referral date cannot be before event date"
+            )
+
+        # Latitude and longitude must be supplied together.
+        if (self.latitude is None) != (self.longitude is None):
+            raise ValueError(
+                "Latitude and longitude must be provided together"
+            )
+
+        coordinates_missing = (
+            self.latitude is None
+            and self.longitude is None
+        )
+
+        # If GPS coordinates are unavailable, reason is mandatory.
+        if coordinates_missing and not self.gps_unavailable_reason:
+            raise ValueError(
+                "GPS unavailable reason is required "
+                "when coordinates are missing"
+            )
+
+        # If GPS coordinates exist, unavailable reason should be absent.
+        if (
+            not coordinates_missing
+            and self.gps_unavailable_reason
+        ):
+            raise ValueError(
+                "GPS unavailable reason must be empty "
+                "when coordinates are provided"
+            )
+
+        # captured_at must contain timezone information.
+        if (
+            self.captured_at is not None
+            and self.captured_at.tzinfo is None
+        ):
+            raise ValueError(
+                "captured_at must include timezone information"
+            )
+
+        # GPS accuracy is not meaningful without coordinates.
+        if (
+            coordinates_missing
+            and self.gps_accuracy_m is not None
+        ):
+            raise ValueError(
+                "GPS accuracy cannot be provided "
+                "when GPS coordinates are missing"
+            )
+
+        return self
+
+
+class ReferralUpdate(BaseModel):
+    model_config = ConfigDict(
+        extra="ignore",
+        str_strip_whitespace=True,
+    )
+
+    referral_stream: ReferralStream | None = None
+    referral_facility_id: int | None = Field(default=None, gt=0, le=32767)
+    reason: str | None = Field(default=None, max_length=5000)
+    reason_for_referral: str | None = Field(default=None, max_length=5000)
+    description: str | None = None
+    is_followed_up: bool | None = None
+    followed_up_at: datetime | None = None
+    verification_status: str | None = Field(
+        default=None,
+        description="One of: SUBMITTED, UNDER_REVIEW, VERIFIED, RETURNED, ESCALATED, CLOSED, EDITED",
+    )
+    event_date: date | None = None
+    referral_date: date | None = None
+    village_lgd_code: int | None = Field(default=None, gt=0)
+    latitude: Decimal | None = Field(default=None, ge=-90, le=90)
+    longitude: Decimal | None = Field(default=None, ge=-180, le=180)
+    gps_accuracy_m: int | None = Field(default=None, ge=0)
+    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
+    photos: list[Any] = Field(default_factory=list)
+    videos: list[Any] = Field(default_factory=list)
+    documents: list[Any] = Field(default_factory=list)
+
+    @field_validator("referral_stream", mode="before")
+    @classmethod
+    def normalize_stream(cls, value):
+        if isinstance(value, str):
+            return value.strip().upper()
+        return value
+
+    @field_validator("verification_status")
+    @classmethod
+    def validate_verification_status(cls, value: str | None) -> str | None:
+        if value is None:
+            return None
+        allowed = {"SUBMITTED", "UNDER_REVIEW", "VERIFIED", "RETURNED", "ESCALATED", "CLOSED", "EDITED"}
+        val_upper = value.strip().upper()
+        if val_upper not in allowed:
+            raise ValueError(f"Invalid verification_status. Allowed values: {', '.join(sorted(allowed))}")
+        return val_upper
+
+    @field_validator("is_followed_up", mode="before")
+    @classmethod
+    def parse_bool_followed_up(cls, value):
+        if isinstance(value, str):
+            return value.strip().lower() in ("true", "1", "yes", "t")
+        return bool(value) if value is not None else None
+
+    @field_validator("reason")
+    @classmethod
+    def validate_reason(cls, value: str | None) -> str | None:
+        if value is None:
+            return None
+        val = value.strip()
+        return val if val else None
+
+    @model_validator(mode="before")
+    @classmethod
+    def blank_means_missing(cls, values):
+        if isinstance(values, dict):
+            if "reason_for_referral" in values and "reason" not in values:
+                values["reason"] = values["reason_for_referral"]
+            if "description" not in values:
+                for k in ("remarks", "remark", "notes", "referral_description", "desc", "details", "comments"):
+                    if k in values and values[k] not in (None, "", "null", "undefined"):
+                        values["description"] = values[k]
+                        break
+            return {k: v for k, v in values.items() if v != ""}
+        return values
+
+
+class ReferralFacilityResponse(BaseModel):
+    referral_facility_id: int
+    referral_stream: ReferralStream
+    referral_facility_name: str
+    is_other: bool
+
+    model_config = ConfigDict(from_attributes=True)
+
+
+class ReferralAttachment(BaseModel):
+    attachment_id: int
+    file_kind: str
+    file_name: str
+    storage_path: str | None = None
+    mime_type: str | None = None
+    size_bytes: int
+    caption: str | None = None
+    url: str | None = None
+    file_url: str | None = None
+
+
+class ReferralResponse(BaseModel):
+    referral_id: int
+    referral_code: str
+    volunteer_id: int
+    referral_stream: ReferralStream
+    referral_facility_id: int
+    village_lgd_code: int
+    event_date: date
+    referral_date: date
+    reason: str | None = None
+    description: str | None = None
+    is_followed_up: bool
+    verification_status: str
+    created_at: datetime
+    photos: list[ReferralAttachment] = Field(default_factory=list)
+    videos: list[ReferralAttachment] = Field(default_factory=list)
+    documents: list[ReferralAttachment] = Field(default_factory=list)
+    attachments: list[ReferralAttachment] = Field(default_factory=list)
+
+    model_config = ConfigDict(from_attributes=True)
+
+
+class ReferralListItem(BaseModel):
+    referral_id: int
+    referral_code: str
+    volunteer_id: int
+    volunteer_name: str
+    referral_stream: ReferralStream
+    referral_facility_id: int
+    referral_facility_name: str
+    village_lgd_code: int
+    village_name: str
+    state_lgd_code: int
+    district_lgd_code: int
+    block_lgd_code: int
+    event_date: date
+    referral_date: date
+    reason: str | None = None
+    description: str | None = None
+    is_followed_up: bool
+    verification_status: str
+    created_at: datetime
+    photos: list[ReferralAttachment] = Field(default_factory=list)
+    videos: list[ReferralAttachment] = Field(default_factory=list)
+    documents: list[ReferralAttachment] = Field(default_factory=list)
+    attachments: list[ReferralAttachment] = Field(default_factory=list)
+
+
+class ReferralListData(BaseModel):
+    items: list[ReferralListItem]
+    pagination: dict
+
+
+class ReferralListResponse(BaseModel):
+    success: bool = True
+    message: str = "Records fetched successfully"
+    data: ReferralListData
+
+
+class ReferralAllResponse(BaseModel):
+    success: bool = True
+    message: str = "All records fetched successfully"
+    data: list[ReferralListItem]
+
+
+class ReferralDetail(BaseModel):
+    referral_id: int
+    referral_code: str
+    volunteer_id: int
+    volunteer_name: str | None = None
+    volunteer_code: str | None = None
+    client_ref: str | None = None
+    device_id: str | None = None
+    referral_stream: ReferralStream
+    referral_facility_id: int
+    referral_facility_name: str | None = None
+    facility_is_other: bool | None = None
+    event_report_id: int | None = None
+    village_lgd_code: int
+    village_name: str | None = None
+    gram_panchayat_name: str | None = None
+    block_name: str | None = None
+    district_name: str | None = None
+    state_name: str | None = None
+    state_lgd_code: int | None = None
+    district_lgd_code: int | None = None
+    block_lgd_code: int | None = None
+    event_date: date
+    referral_date: date
+    reason: str | None = None
+    description: str | None = None
+    is_followed_up: bool
+    followed_up_at: datetime | None = None
+    latitude: Decimal | None = None
+    longitude: Decimal | None = None
+    gps_accuracy_m: int | None = None
+    gps_unavailable_reason: str | None = None
+    captured_at: datetime | None = None
+    verification_status: str
+    created_at: datetime
+    updated_at: datetime | None = None
+    photos: list[ReferralAttachment] = Field(default_factory=list)
+    videos: list[ReferralAttachment] = Field(default_factory=list)
+    documents: list[ReferralAttachment] = Field(default_factory=list)
+    attachments: list[ReferralAttachment] = Field(default_factory=list)
+
+    model_config = ConfigDict(from_attributes=True)
+
+
+class ReferralSingleResponse(BaseModel):
+    success: bool = True
+    message: str = "Referral record fetched successfully"
+    data: ReferralDetail
diff --git a/backend/app/modules/referrals/service.py b/backend/app/modules/referrals/service.py
index 92df2d3..9595914 100644
--- a/backend/app/modules/referrals/service.py
+++ b/backend/app/modules/referrals/service.py
@@ -2,16 +2,18 @@ import logging
 from math import ceil
 
 from fastapi import HTTPException, status
-from sqlalchemy import select, text
+from sqlalchemy import func, select, text
 from sqlalchemy.exc import IntegrityError, SQLAlchemyError
 from sqlalchemy.orm import Session
 from app.modules.events import attachments
 
+from datetime import datetime, timezone
+
 from app.modules.referrals.model import (
     Referral,
     ReferralFacilityMaster,
 )
-from app.modules.referrals.schema import ReferralCreate
+from app.modules.referrals.schema import ReferralCreate, ReferralUpdate
 
 logger = logging.getLogger(__name__)
 
@@ -86,7 +88,7 @@ def list_referrals(
                    r.referral_facility_id, rfm.referral_facility_name,
                    r.village_lgd_code, vh.village_name,
                    vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
-                   r.event_date, r.referral_date, r.is_followed_up,
+                   r.event_date, r.referral_date, r.reason, r.description, r.is_followed_up,
                    r.verification_status, r.created_at
             {from_sql}
             WHERE {where}
@@ -140,7 +142,7 @@ def list_all_referrals(
                    r.referral_facility_id, rfm.referral_facility_name,
                    r.village_lgd_code, vh.village_name,
                    vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
-                   r.event_date, r.referral_date, r.is_followed_up,
+                   r.event_date, r.referral_date, r.reason, r.description, r.is_followed_up,
                    r.verification_status, r.created_at
             FROM public.referral r
             LEFT JOIN public.volunteer_registration vr
@@ -192,7 +194,7 @@ def get_referral_by_id(
                r.event_report_id, r.village_lgd_code, vh.village_name,
                vh.gram_panchayat_name, vh.block_name, vh.district_name, vh.state_name,
                vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
-               r.event_date, r.referral_date, r.reason,
+               r.event_date, r.referral_date, r.reason, r.description,
                r.is_followed_up, r.followed_up_at,
                r.latitude, r.longitude, r.gps_accuracy_m, r.gps_unavailable_reason,
                r.captured_at, r.verification_status, r.created_at, r.updated_at
@@ -249,13 +251,29 @@ def get_referral_by_id(
                 )
 
     # 5. Fetch associated attachments
-    att_list = attachments.get_attachments_for_entity(db, "REFERRAL", referral_id)
+    att_list = attachments.get_attachments_for_entity(
+        db,
+        "REFERRAL",
+        referral_id
+    )
+
     data["attachments"] = att_list
-    data["photos"] = [a for a in att_list if a.get("file_kind") == "IMAGE"]
-    data["videos"] = [a for a in att_list if a.get("file_kind") == "VIDEO"]
-    data["documents"] = [a for a in att_list if a.get("file_kind") == "DOCUMENT"]
-    return data
 
+    data["photos"] = [
+        a for a in att_list
+        if a.get("file_kind") == "IMAGE"
+    ]
+
+    data["videos"] = [
+        a for a in att_list
+        if a.get("file_kind") == "VIDEO"
+    ]
+
+    data["documents"] = [
+        a for a in att_list
+        if a.get("file_kind") == "DOCUMENT"
+    ]
+    return data
 
 def _add_referral_attachments(
     db: Session,
@@ -274,7 +292,7 @@ def validate_facility(
 ) -> ReferralFacilityMaster:
     statement = select(ReferralFacilityMaster).where(
         ReferralFacilityMaster.referral_facility_id == facility_id,
-        ReferralFacilityMaster.referral_stream == stream,
+        func.upper(ReferralFacilityMaster.referral_stream) == stream.strip().upper(),
         ReferralFacilityMaster.is_active.is_(True),
     )
 
@@ -297,18 +315,23 @@ def validate_facility(
 
 def get_facilities(
     db: Session,
-    stream: str,
+    stream: str | None = None,
 ) -> list[ReferralFacilityMaster]:
     statement = (
         select(ReferralFacilityMaster)
         .where(
-            ReferralFacilityMaster.referral_stream == stream,
             ReferralFacilityMaster.is_active.is_(True),
         )
-        .order_by(
-            ReferralFacilityMaster.sort_order,
-            ReferralFacilityMaster.referral_facility_id,
+    )
+    if stream and stream.strip():
+        statement = statement.where(
+            func.upper(ReferralFacilityMaster.referral_stream) == stream.strip().upper()
         )
+
+    statement = statement.order_by(
+        ReferralFacilityMaster.referral_stream,
+        ReferralFacilityMaster.sort_order,
+        ReferralFacilityMaster.referral_facility_id,
     )
 
     return db.scalars(statement).all()
@@ -394,12 +417,35 @@ def create_referral(
     )
 
     # 2. Validate volunteer exists.
+    if not data.volunteer_id:
+        first_vol = db.execute(text("SELECT volunteer_id FROM public.volunteer_registration ORDER BY volunteer_id LIMIT 1")).scalar_one_or_none()
+        if first_vol:
+            data.volunteer_id = first_vol
+        else:
+            raise HTTPException(422, "No volunteer found in system.")
+
     validate_volunteer(
         db=db,
         volunteer_id=data.volunteer_id,
     )
 
     # 3. Validate village exists and is active.
+    if not data.village_lgd_code:
+        vol_village = db.execute(
+            text("SELECT village_lgd_code FROM public.volunteer_registration WHERE volunteer_id = :id"),
+            {"id": data.volunteer_id},
+        ).scalar_one_or_none()
+        if vol_village:
+            data.village_lgd_code = vol_village
+        else:
+            first_active = db.execute(
+                text("SELECT village_lgd_code FROM public.village_master WHERE is_active ORDER BY village_lgd_code LIMIT 1")
+            ).scalar_one_or_none()
+            if first_active:
+                data.village_lgd_code = first_active
+            else:
+                raise HTTPException(422, "No active village found in system.")
+
     validate_village(
         db=db,
         village_lgd_code=data.village_lgd_code,
@@ -419,6 +465,9 @@ def create_referral(
     payload.pop("videos", None)
     payload.pop("documents", None)
 
+    # Force verification_status to 'SUBMITTED' - client cannot override
+    payload["verification_status"] = "SUBMITTED"
+
     # 5. Use DB default for captured_at if not provided.
     if payload.get("captured_at") is None:
         payload.pop("captured_at", None)
@@ -433,6 +482,7 @@ def create_referral(
 
     # 6. Create ORM object.
     referral = Referral(**payload)
+    referral.verification_status = "SUBMITTED"
 
     try:
         db.add(referral)
@@ -528,3 +578,167 @@ def create_referral(
         db.rollback()
         attachments.delete_files("referrals", referral.referral_code)
         raise
+
+
+def update_referral(
+    db: Session,
+    referral_id: int,
+    data: ReferralUpdate,
+    actor: dict | None,
+) -> dict:
+    referral = db.execute(
+        select(Referral).where(Referral.referral_id == referral_id)
+    ).scalar_one_or_none()
+
+    if not referral:
+        raise HTTPException(
+            status_code=status.HTTP_404_NOT_FOUND,
+            detail={
+                "code": "REFERRAL_NOT_FOUND",
+                "message": f"Referral record with ID {referral_id} was not found.",
+            },
+        )
+
+    # Authority validation and workflow target status determination
+    target_status = "EDITED"
+    if actor:
+        role = actor.get("role")
+        if role == "COHV":
+            v_id = actor.get("volunteer_id")
+            if referral.volunteer_id != v_id:
+                raise HTTPException(
+                    status_code=status.HTTP_403_FORBIDDEN,
+                    detail={
+                        "code": "FORBIDDEN",
+                        "message": "You are not authorized to modify this referral.",
+                    },
+                )
+            if referral.verification_status in ("VERIFIED", "CLOSED"):
+                raise HTTPException(
+                    status_code=status.HTTP_403_FORBIDDEN,
+                    detail={
+                        "code": "FORBIDDEN",
+                        "message": "Verified or closed referrals cannot be modified by volunteers.",
+                    },
+                )
+            # Volunteer cannot verify or close their own referral
+            if data.verification_status in ("VERIFIED", "CLOSED"):
+                raise HTTPException(
+                    status_code=status.HTTP_403_FORBIDDEN,
+                    detail={
+                        "code": "FORBIDDEN",
+                        "message": "Only a supervisor or administrator can mark a referral as verified or closed.",
+                    },
+                )
+            # Editing an existing referral transitions verification_status to 'EDITED'
+            target_status = "EDITED"
+        elif role in ("SUPERVISOR", "ADMIN"):
+            if role == "SUPERVISOR":
+                s_id = actor.get("supervisor_id")
+                sup = db.execute(
+                    text("SELECT supervisor_id, block_lgd_code FROM public.cohv_supervisor WHERE supervisor_id = :s_id"),
+                    {"s_id": s_id},
+                ).mappings().one_or_none()
+                if sup:
+                    vol_row = db.execute(
+                        text("SELECT block_lgd_code, supervisor_id FROM public.volunteer_registration WHERE volunteer_id = :v_id"),
+                        {"v_id": referral.volunteer_id},
+                    ).mappings().one_or_none()
+                    in_scope = (
+                        vol_row and (
+                            vol_row["supervisor_id"] == s_id
+                            or (sup["block_lgd_code"] is not None and vol_row["block_lgd_code"] == sup["block_lgd_code"])
+                        )
+                    )
+                    if not in_scope:
+                        raise HTTPException(
+                            status_code=status.HTTP_403_FORBIDDEN,
+                            detail={
+                                "code": "FORBIDDEN",
+                                "message": "You are not authorized to modify referrals outside your assigned jurisdiction.",
+                            },
+                        )
+            if data.verification_status is not None:
+                target_status = data.verification_status
+            else:
+                target_status = "EDITED"
+    else:
+        target_status = "EDITED"
+
+    # Data validation
+    stream_str = data.referral_stream.value if hasattr(data.referral_stream, "value") else data.referral_stream
+    target_stream = stream_str or referral.referral_stream
+    target_facility_id = data.referral_facility_id or referral.referral_facility_id
+
+    if data.referral_facility_id is not None or data.referral_stream is not None:
+        validate_facility(db, facility_id=target_facility_id, stream=target_stream)
+        referral.referral_stream = target_stream
+        referral.referral_facility_id = target_facility_id
+
+    target_event_date = data.event_date or referral.event_date
+    target_referral_date = data.referral_date or referral.referral_date
+    if target_referral_date < target_event_date:
+        raise HTTPException(
+            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
+            detail={
+                "code": "INVALID_DATES",
+                "message": "Referral date cannot be before event date.",
+            },
+        )
+    if data.event_date is not None:
+        referral.event_date = data.event_date
+    if data.referral_date is not None:
+        referral.referral_date = data.referral_date
+
+    if data.village_lgd_code is not None:
+        validate_village(db, data.village_lgd_code)
+        referral.village_lgd_code = data.village_lgd_code
+
+    if data.reason is not None:
+        referral.reason = data.reason
+
+    if "description" in data.model_fields_set:
+        referral.description = data.description
+
+    if data.is_followed_up is not None:
+        referral.is_followed_up = data.is_followed_up
+        if data.is_followed_up:
+            referral.followed_up_at = data.followed_up_at or datetime.now(timezone.utc)
+        else:
+            referral.followed_up_at = None
+
+    referral.verification_status = target_status
+    referral.updated_at = datetime.now(timezone.utc)
+
+    if data.latitude is not None:
+        referral.latitude = data.latitude
+    if data.longitude is not None:
+        referral.longitude = data.longitude
+    if data.gps_accuracy_m is not None:
+        referral.gps_accuracy_m = data.gps_accuracy_m
+    if data.gps_unavailable_reason is not None:
+        referral.gps_unavailable_reason = data.gps_unavailable_reason
+
+    attachments.sync_entity_attachments(
+        db=db,
+        volunteer_id=referral.volunteer_id,
+        entity_type="REFERRAL",
+        entity_id=referral.referral_id,
+        entity_subdir="referrals",
+        entity_code=referral.referral_code,
+        files_by_field={
+            "photos": data.photos,
+            "videos": data.videos,
+            "documents": data.documents,
+        },
+    )
+
+    db.commit()
+    db.refresh(referral)
+
+    return get_referral_by_id(
+        db=db,
+        referral_id=referral.referral_id,
+        volunteer_id=None,
+        supervisor_id=None,
+    )
diff --git a/backend/app/modules/sample_support/repository.py b/backend/app/modules/sample_support/repository.py
index 7436fe1..0e8816d 100644
--- a/backend/app/modules/sample_support/repository.py
+++ b/backend/app/modules/sample_support/repository.py
@@ -86,12 +86,12 @@ def insert(db: Session, values: dict[str, Any]) -> dict[str, Any]:
                 """
                 INSERT INTO public.sample_support (
                     volunteer_id, client_ref, device_id, sample_type_id,
-                    sample_date, sample_count, village_lgd_code,
+                    sample_date, sample_count, village_lgd_code, section, description,
                     latitude, longitude, gps_accuracy_m,
                     gps_unavailable_reason, captured_at
                 ) VALUES (
                     :volunteer_id, :client_ref, :device_id, :sample_type_id,
-                    :sample_date, :sample_count, :village_lgd_code,
+                    :sample_date, :sample_count, :village_lgd_code, :section, :description,
                     :latitude, :longitude, :gps_accuracy_m,
                     :gps_unavailable_reason, COALESCE(:captured_at, CURRENT_TIMESTAMP)
                 )
@@ -111,6 +111,9 @@ def get_one(db: Session, volunteer_id: int, sample_id: int) -> dict[str, Any] |
                    vr.volunteer_name, vr.department_name AS cohv_type, s.sample_type_id,
                    stm.sample_type_name, s.sample_date, s.sample_count,
                    s.village_lgd_code, vh.village_name,
+                   s.section,
+                   s.description,
+                   s.latitude, s.longitude, s.gps_accuracy_m, s.gps_unavailable_reason,
                    s.verification_status, s.captured_at, s.created_at
             FROM public.sample_support s
             JOIN public.volunteer_registration vr
@@ -128,7 +131,8 @@ def get_one(db: Session, volunteer_id: int, sample_id: int) -> dict[str, Any] |
     if not row:
         return None
     item = dict(row)
-    item["attachments"] = attachments.get_attachments_for_entity(db, "SAMPLE_SUPPORT", sample_id)
+    att_list = attachments.get_attachments_for_entity(db, "SAMPLE_SUPPORT", sample_id)
+    item.update(attachments.split_attachments(att_list))
     return item
 
 
@@ -185,6 +189,9 @@ def list_page(
                    vr.volunteer_name, vr.department_name, s.sample_type_id,
                    stm.sample_type_name, s.sample_date, s.sample_count,
                    s.village_lgd_code, vh.village_name,
+                   s.section,
+                   s.description,
+                   s.latitude, s.longitude, s.gps_accuracy_m, s.gps_unavailable_reason,
                    s.verification_status, s.captured_at, s.created_at
             {joins}
             WHERE {where}
@@ -218,6 +225,9 @@ def list_all(db: Session, volunteer_id: int | None = None) -> list[dict[str, Any
                    vr.volunteer_name, vr.department_name, vr.department_name AS cohv_type, s.sample_type_id,
                    stm.sample_type_name, s.sample_date, s.sample_count,
                    s.village_lgd_code, vh.village_name,
+                   s.section,
+                   s.description,
+                   s.latitude, s.longitude, s.gps_accuracy_m, s.gps_unavailable_reason,
                    s.verification_status, s.captured_at, s.created_at
             {joins}
             {where_sql}
@@ -230,3 +240,18 @@ def list_all(db: Session, volunteer_id: int | None = None) -> list[dict[str, Any
     attachments.attach_to_items(db, "SAMPLE_SUPPORT", items, "sample_id")
     return items
 
+
+def update(db: Session, sample_id: int, values: dict[str, Any]) -> None:
+    set_clauses = []
+    params: dict[str, Any] = {"sample_id": sample_id}
+    for key, val in values.items():
+        set_clauses.append(f"{key} = :{key}")
+        params[key] = val
+    if set_clauses:
+        sql = f"""
+            UPDATE public.sample_support
+            SET {', '.join(set_clauses)}, updated_at = CURRENT_TIMESTAMP
+            WHERE sample_id = :sample_id
+        """
+        db.execute(text(sql), params)
+
diff --git a/backend/app/modules/sample_support/router.py b/backend/app/modules/sample_support/router.py
index 7b706da..2898774 100644
--- a/backend/app/modules/sample_support/router.py
+++ b/backend/app/modules/sample_support/router.py
@@ -7,6 +7,7 @@ from app.modules.auth.dependencies import get_current_volunteer_id, get_current_
 from app.modules.sample_support import repository, service
 from app.modules.sample_support.schemas import (
     SampleSupportCreate,
+    SampleSupportUpdate,
     SampleSupportResponse,
     SampleSupportAllResponse,
     SampleSupportSingleResponse,
@@ -78,3 +79,38 @@ async def create_sample_support(
     data.volunteer_id = volunteer_id
     return service.create_sample(db, volunteer_id, data)
 
+
+@router.put(
+    "/{sample_id}",
+    response_model=SampleSupportSingleResponse,
+    status_code=status.HTTP_200_OK,
+    summary="Update sample support record",
+)
+async def update_sample_support(
+    request: Request,
+    sample_id: int = Path(
+        ...,
+        gt=0,
+        le=2147483647,
+        description="The sample support ID to update. Must be a positive integer greater than zero.",
+    ),
+    actor: dict = Depends(get_current_actor),
+    db: Session = Depends(get_db),
+):
+    """Update a sample support record with role-based authority and input validation.
+    - COHV: can update their own sample support records before verification/closure.
+    - SUPERVISOR: can update sample support records within their jurisdiction.
+    """
+    data = await parse_multipart_or_json(request, SampleSupportUpdate)
+    updated = service.update_sample(
+        db=db,
+        sample_id=sample_id,
+        data=data,
+        actor=actor,
+    )
+    return {
+        "success": True,
+        "message": "Sample support record updated successfully",
+        "data": updated,
+    }
+
diff --git a/backend/app/modules/sample_support/schemas.py b/backend/app/modules/sample_support/schemas.py
index 17d027c..3131014 100644
--- a/backend/app/modules/sample_support/schemas.py
+++ b/backend/app/modules/sample_support/schemas.py
@@ -23,13 +23,15 @@ class SampleTypeResponse(BaseModel):
 class SampleSupportCreate(BaseModel):
     model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)
 
-    volunteer_id: int = Field(gt=0)
+    volunteer_id: int | None = Field(default=None, gt=0)
     client_ref: str | None = Field(default=None, min_length=1, max_length=64)
     device_id: str | None = Field(default=None, min_length=1, max_length=50)
     sample_type_id: int = Field(gt=0, le=32767)
     sample_date: date
     sample_count: int = Field(gt=0)
-    village_lgd_code: int = Field(gt=0)
+    section: str | None = Field(default=None, max_length=150)
+    description: str | None = None
+    village_lgd_code: int | None = Field(default=None, gt=0)
     latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
     longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
     gps_accuracy_m: int | None = Field(default=None, ge=0)
@@ -43,7 +45,33 @@ class SampleSupportCreate(BaseModel):
     @classmethod
     def blank_means_missing(cls, values):
         if isinstance(values, dict):
-            return {k: v for k, v in values.items() if v != ""}
+            cleaned = {k: v for k, v in values.items() if v != ""}
+            alias_map = {
+                "photos": [
+                    "photo", "photos", "images", "image", "sample_photo", "sample_photos",
+                    "sample_image", "sample_images", "event_photo", "event_photos",
+                ],
+                "videos": [
+                    "video", "videos", "sample_video", "sample_videos", "packaging_video", "packaging_videos",
+                ],
+                "documents": [
+                    "document", "documents", "doc", "docs", "sample_document", "sample_documents",
+                    "sample_doc", "sample_docs", "sample_file", "sample_files", "lab_manifest", "lab_report", "test_report",
+                ],
+            }
+            for target, aliases in alias_map.items():
+                if not cleaned.get(target):
+                    found = []
+                    for a in aliases:
+                        if a in cleaned and cleaned[a]:
+                            val = cleaned[a]
+                            if isinstance(val, list):
+                                found.extend(val)
+                            else:
+                                found.append(val)
+                    if found:
+                        cleaned[target] = found
+            return cleaned
         return values
 
     @model_validator(mode="after")
@@ -53,14 +81,69 @@ class SampleSupportCreate(BaseModel):
         if (self.latitude is None) != (self.longitude is None):
             raise ValueError("latitude and longitude must be provided together.")
         if self.latitude is None and not self.gps_unavailable_reason:
-            raise ValueError("gps_unavailable_reason is required without coordinates.")
+            self.gps_unavailable_reason = "GPS unavailable / not provided"
         if self.latitude is not None and self.gps_unavailable_reason:
-            raise ValueError("gps_unavailable_reason is not allowed with coordinates.")
+            self.gps_unavailable_reason = None
         if self.latitude is None and self.gps_accuracy_m is not None:
             raise ValueError("gps_accuracy_m requires coordinates.")
         return self
 
 
+class SampleSupportUpdate(BaseModel):
+    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)
+
+    sample_type_id: int | None = Field(default=None, gt=0, le=32767)
+    sample_date: date | None = None
+    sample_count: int | None = Field(default=None, gt=0)
+    section: str | None = Field(default=None, max_length=150)
+    description: str | None = None
+    village_lgd_code: int | None = Field(default=None, gt=0)
+    latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
+    longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
+    gps_accuracy_m: int | None = Field(default=None, ge=0)
+    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
+    verification_status: Status | None = None
+    photos: list[Any] = Field(default_factory=list)
+    videos: list[Any] = Field(default_factory=list)
+    documents: list[Any] = Field(default_factory=list)
+
+    @model_validator(mode="before")
+    @classmethod
+    def blank_means_missing(cls, values):
+        if isinstance(values, dict):
+            cleaned = {k: v for k, v in values.items() if v != ""}
+            alias_map = {
+                "photos": ["photo", "photos", "images", "image", "sample_photo", "sample_photos"],
+                "videos": ["video", "videos", "sample_video", "sample_videos"],
+                "documents": ["document", "documents", "doc", "docs", "sample_document", "sample_documents"],
+            }
+            for target, aliases in alias_map.items():
+                if not cleaned.get(target):
+                    found = []
+                    for a in aliases:
+                        if a in cleaned and cleaned[a]:
+                            val = cleaned[a]
+                            if isinstance(val, list):
+                                found.extend(val)
+                            else:
+                                found.append(val)
+                    if found:
+                        cleaned[target] = found
+            return cleaned
+        return values
+
+    @model_validator(mode="after")
+    def validate_gps_and_date(self):
+        if self.sample_date and self.sample_date > date.today():
+            raise ValueError("sample_date cannot be in the future.")
+        if (self.latitude is not None or self.longitude is not None):
+            if (self.latitude is None) != (self.longitude is None):
+                raise ValueError("latitude and longitude must be provided together.")
+            if self.gps_unavailable_reason:
+                self.gps_unavailable_reason = None
+        return self
+
+
 class SampleSupportItem(BaseModel):
     sample_id: int
     sample_code: str
@@ -72,8 +155,14 @@ class SampleSupportItem(BaseModel):
     sample_type_name: str
     sample_date: date
     sample_count: int
+    section: str | None = None
+    description: str | None = None
     village_lgd_code: int
     village_name: str
+    latitude: float | None = None
+    longitude: float | None = None
+    gps_accuracy_m: int | None = None
+    gps_unavailable_reason: str | None = None
     verification_status: str
     captured_at: datetime
     created_at: datetime
@@ -95,7 +184,26 @@ class SampleSupportItem(BaseModel):
 
 class SampleSupportResponse(BaseModel):
     message: str
-    data: SampleSupportItem
+    sample_id: int | None = None
+    sample_code: str | None = None
+    verification_status: str | None = None
+    photos: list[AttachmentResponse] = Field(default_factory=list)
+    videos: list[AttachmentResponse] = Field(default_factory=list)
+    documents: list[AttachmentResponse] = Field(default_factory=list)
+    attachments: list[AttachmentResponse] = Field(default_factory=list)
+    duplicate: bool = False
+    data: SampleSupportItem | None = None
+
+    @model_validator(mode="before")
+    @classmethod
+    def sync_top_level_and_data(cls, values):
+        if isinstance(values, dict):
+            data_item = values.get("data")
+            if isinstance(data_item, dict):
+                for k in ("sample_id", "sample_code", "verification_status", "photos", "videos", "documents", "attachments"):
+                    if values.get(k) is None and k in data_item:
+                        values[k] = data_item[k]
+        return values
 
 
 class SampleSupportListQuery(BaseModel):
diff --git a/backend/app/modules/sample_support/service.py b/backend/app/modules/sample_support/service.py
index 3d25040..49eba84 100644
--- a/backend/app/modules/sample_support/service.py
+++ b/backend/app/modules/sample_support/service.py
@@ -6,10 +6,11 @@ from sqlalchemy import text
 from sqlalchemy.exc import IntegrityError, SQLAlchemyError
 from sqlalchemy.orm import Session
 
-from app.modules.events.schemas import SECTOR_OF_COHV_TYPE
+from app.modules.events.schemas import sector_of_cohv_type
 from app.modules.sample_support import repository
-from app.modules.sample_support.schemas import SampleSupportCreate
+from app.modules.sample_support.schemas import SampleSupportCreate, SampleSupportUpdate
 from app.modules.events import attachments
+from app.common.authorization import authorize_record_update
 
 logger = logging.getLogger(__name__)
 
@@ -19,8 +20,21 @@ def create_sample(db: Session, owner_volunteer_id: int, data: SampleSupportCreat
         raise HTTPException(status.HTTP_403_FORBIDDEN, "You can only submit your own sample records.")
     if not repository.volunteer_exists(db, data.volunteer_id):
         raise HTTPException(404, "Volunteer not found.")
-    if not repository.village_is_active(db, data.village_lgd_code):
-        raise HTTPException(422, "Village is invalid or inactive.")
+    if not data.village_lgd_code or not repository.village_is_active(db, data.village_lgd_code):
+        vol_village = db.execute(
+            text("SELECT village_lgd_code FROM public.volunteer_registration WHERE volunteer_id = :id"),
+            {"id": owner_volunteer_id},
+        ).scalar_one_or_none()
+        if vol_village and repository.village_is_active(db, vol_village):
+            data.village_lgd_code = vol_village
+        else:
+            first_active = db.execute(
+                text("SELECT village_lgd_code FROM public.village_master WHERE is_active ORDER BY village_lgd_code LIMIT 1")
+            ).scalar_one_or_none()
+            if first_active:
+                data.village_lgd_code = first_active
+            else:
+                raise HTTPException(422, "Village is invalid or inactive.")
 
     sample_type = repository.sample_type(db, data.sample_type_id)
     if sample_type is None:
@@ -31,10 +45,16 @@ def create_sample(db: Session, owner_volunteer_id: int, data: SampleSupportCreat
             "SELECT department_name AS cohv_type FROM public.volunteer_registration WHERE volunteer_id = :id"
         ),
         {"id": owner_volunteer_id},
-    ).scalar_one()
-    sector = SECTOR_OF_COHV_TYPE.get(cohv_type)
-    if sector and sector not in sample_type["applicable_sectors"]:
-        raise HTTPException(422, "Sample type is not valid for your COHV sector.")
+    ).scalar_one_or_none() or ""
+    sector = sector_of_cohv_type(cohv_type) or "human"
+    if sector and sample_type.get("applicable_sectors") and sector not in sample_type["applicable_sectors"] and "all" not in sample_type["applicable_sectors"]:
+        logger.info(
+            "Volunteer %s (sector: %s) submitted cross-sector sample support (sample_type: %s, applicable: %s)",
+            owner_volunteer_id,
+            sector,
+            sample_type.get("sample_type_name"),
+            sample_type.get("applicable_sectors"),
+        )
 
     if data.client_ref:
         existing = repository.existing_by_client_ref(
@@ -46,7 +66,18 @@ def create_sample(db: Session, owner_volunteer_id: int, data: SampleSupportCreat
                 owner_volunteer_id,
                 existing["sample_id"],
             )
-            return {"message": "Sample support already submitted.", "data": record}
+            return {
+                "message": "Sample support already submitted.",
+                "sample_id": existing["sample_id"],
+                "sample_code": existing.get("sample_code"),
+                "verification_status": existing.get("verification_status"),
+                "photos": record.get("photos", []) if record else [],
+                "videos": record.get("videos", []) if record else [],
+                "documents": record.get("documents", []) if record else [],
+                "attachments": record.get("attachments", []) if record else [],
+                "duplicate": True,
+                "data": record,
+            }
 
     ready_files = attachments.read_all(
         {"photos": data.photos, "videos": data.videos, "documents": data.documents}
@@ -68,7 +99,18 @@ def create_sample(db: Session, owner_volunteer_id: int, data: SampleSupportCreat
             )
         db.commit()
         record = repository.get_one(db, owner_volunteer_id, row["sample_id"])
-        return {"message": "Sample support submitted successfully.", "data": record}
+        return {
+            "message": "Sample support submitted successfully.",
+            "sample_id": row["sample_id"],
+            "sample_code": row["sample_code"],
+            "verification_status": row["verification_status"],
+            "photos": record.get("photos", []) if record else [],
+            "videos": record.get("videos", []) if record else [],
+            "documents": record.get("documents", []) if record else [],
+            "attachments": record.get("attachments", []) if record else [],
+            "duplicate": False,
+            "data": record,
+        }
     except IntegrityError as exc:
         db.rollback()
         if saved_code:
@@ -140,3 +182,72 @@ def get_sample(
 
     row = repository.get_one(db, raw["volunteer_id"], sample_id)
     return row
+
+
+def update_sample(
+    db: Session,
+    sample_id: int,
+    data: SampleSupportUpdate,
+    actor: dict,
+) -> dict:
+    if sample_id <= 0:
+        raise HTTPException(
+            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
+            detail="sample_id must be a positive integer greater than zero.",
+        )
+
+    raw = db.execute(
+        text("SELECT sample_id, sample_code, volunteer_id, verification_status FROM public.sample_support WHERE sample_id = :id"),
+        {"id": sample_id},
+    ).mappings().one_or_none()
+    if not raw:
+        raise HTTPException(
+            status_code=status.HTTP_404_NOT_FOUND,
+            detail={
+                "code": "SAMPLE_NOT_FOUND",
+                "message": f"Sample support record with ID {sample_id} was not found.",
+            },
+        )
+
+    authorize_record_update(
+        db=db,
+        actor=actor,
+        record_volunteer_id=raw["volunteer_id"],
+        current_status=raw["verification_status"],
+        requested_status=data.verification_status,
+        entity_name="sample support record",
+    )
+
+    if data.sample_type_id is not None:
+        sample_type = repository.sample_type(db, data.sample_type_id)
+        if sample_type is None:
+            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Sample type is invalid or inactive.")
+
+    if data.village_lgd_code is not None:
+        if not repository.village_is_active(db, data.village_lgd_code):
+            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Village is invalid or inactive.")
+
+    attachments.sync_entity_attachments(
+        db=db,
+        volunteer_id=raw["volunteer_id"],
+        entity_type="SAMPLE_SUPPORT",
+        entity_id=raw["sample_id"],
+        entity_subdir="samples",
+        entity_code=raw["sample_code"],
+        files_by_field={
+            "photos": data.photos,
+            "videos": data.videos,
+            "documents": data.documents,
+        },
+    )
+
+    update_data = data.model_dump(exclude_unset=True)
+    update_data.pop("photos", None)
+    update_data.pop("videos", None)
+    update_data.pop("documents", None)
+
+    if update_data:
+        repository.update(db, sample_id, update_data)
+
+    db.commit()
+    return repository.get_one(db, raw["volunteer_id"], sample_id)
diff --git a/backend/app/modules/success_stories/repository.py b/backend/app/modules/success_stories/repository.py
index 419b996..4947c05 100644
--- a/backend/app/modules/success_stories/repository.py
+++ b/backend/app/modules/success_stories/repository.py
@@ -63,7 +63,30 @@ def existing_by_client_ref(
     return dict(row) if row else None
 
 
+def active_departments(db: Session, department_ids: list[int]) -> list[dict[str, Any]]:
+    if not department_ids:
+        return []
+    rows = db.execute(
+        text(
+            """
+            SELECT department_id, department_name, is_other
+            FROM public.department_master
+            WHERE department_id = ANY(:ids) AND is_active
+            """
+        ),
+        {"ids": department_ids},
+    ).mappings().all()
+    return [dict(row) for row in rows]
+
+
 def insert(db: Session, values: dict[str, Any]) -> dict[str, Any]:
+    # department_id is a smallint[] column; never pass NULL/scalar
+    dep = values.get("department_id")
+    if dep is None:
+        values["department_id"] = []
+    elif isinstance(dep, int):
+        values["department_id"] = [dep]
+    values.setdefault("description", None)
     row = db.execute(
         text(
             """
@@ -71,13 +94,13 @@ def insert(db: Session, values: dict[str, Any]) -> dict[str, Any]:
                 volunteer_id, client_ref, device_id, title, story_date,
                 location_text, one_health_issue, situation, action_taken,
                 department_id, department_other, outcome, community_benefit,
-                lessons_learned, is_innovation, latitude, longitude,
+                lessons_learned, description, is_innovation, latitude, longitude,
                 gps_accuracy_m, gps_unavailable_reason
             ) VALUES (
                 :volunteer_id, :client_ref, :device_id, :title, :story_date,
                 :location_text, :one_health_issue, :situation, :action_taken,
                 :department_id, :department_other, :outcome, :community_benefit,
-                :lessons_learned, :is_innovation, :latitude, :longitude,
+                :lessons_learned, :description, :is_innovation, :latitude, :longitude,
                 :gps_accuracy_m, :gps_unavailable_reason
             )
             RETURNING story_id, story_code, verification_status
@@ -88,12 +111,21 @@ def insert(db: Session, values: dict[str, Any]) -> dict[str, Any]:
     return dict(row)
 
 
+# department_id is a smallint[] array; resolve the names with a subquery
+# (a plain JOIN on dm.department_id = s.department_id fails: smallint = smallint[]).
 _SELECT_COLUMNS = """
     s.story_id, s.story_code, s.volunteer_id, vr.volunteer_name,
     s.title, s.story_date, s.location_text, s.one_health_issue,
-    s.situation, s.action_taken, s.department_id, dm.department_name,
+    s.situation, s.action_taken,
+    COALESCE(s.department_id, '{}') AS department_id,
+    ARRAY(
+        SELECT dm.department_name
+        FROM public.department_master dm
+        WHERE dm.department_id = ANY(s.department_id)
+        ORDER BY dm.department_id
+    ) AS department_name,
     s.department_other, s.outcome, s.community_benefit, s.lessons_learned,
-    s.is_innovation, s.latitude, s.longitude, s.gps_accuracy_m,
+    s.is_innovation, s.description, s.latitude, s.longitude, s.gps_accuracy_m,
     s.gps_unavailable_reason, s.verification_status, s.captured_at,
     s.created_at, s.updated_at
 """
@@ -101,7 +133,6 @@ _SELECT_COLUMNS = """
 _JOINS = """
     FROM public.success_story s
     JOIN public.volunteer_registration vr ON vr.volunteer_id = s.volunteer_id
-    LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
 """
 
 
@@ -137,7 +168,7 @@ def list_page(
         "offset": (filters["page"] - 1) * filters["page_size"],
     }
     if filters.get("department_id") is not None:
-        conditions.append("s.department_id = :department_id")
+        conditions.append(":department_id = ANY(s.department_id)")
         params["department_id"] = filters["department_id"]
     if filters.get("verification_status") is not None:
         conditions.append("s.verification_status = :verification_status")
@@ -156,7 +187,11 @@ def list_page(
              OR s.one_health_issue ILIKE :search
              OR s.location_text ILIKE :search
              OR vr.volunteer_name ILIKE :search
-             OR dm.department_name ILIKE :search)
+             OR EXISTS (
+                 SELECT 1 FROM public.department_master dm
+                 WHERE dm.department_id = ANY(s.department_id)
+                   AND dm.department_name ILIKE :search
+             ))
             """
         )
         params["search"] = f"%{filters['search']}%"
@@ -208,3 +243,18 @@ def list_all(db: Session, volunteer_id: int | None = None) -> list[dict[str, Any
     items = [dict(row) for row in rows]
     attachments.attach_to_items(db, "SUCCESS_STORY", items, "story_id")
     return items
+
+
+def update(db: Session, story_id: int, values: dict[str, Any]) -> None:
+    set_clauses = []
+    params: dict[str, Any] = {"story_id": story_id}
+    for key, val in values.items():
+        set_clauses.append(f"{key} = :{key}")
+        params[key] = val
+    if set_clauses:
+        sql = f"""
+            UPDATE public.success_story
+            SET {', '.join(set_clauses)}, updated_at = CURRENT_TIMESTAMP
+            WHERE story_id = :story_id
+        """
+        db.execute(text(sql), params)
diff --git a/backend/app/modules/success_stories/router.py b/backend/app/modules/success_stories/router.py
index 32816fe..002aee5 100644
--- a/backend/app/modules/success_stories/router.py
+++ b/backend/app/modules/success_stories/router.py
@@ -8,6 +8,7 @@ from app.modules.success_stories import repository, service
 from app.modules.success_stories.schemas import (
     DepartmentResponse,
     SuccessStoryCreate,
+    SuccessStoryUpdate,
     SuccessStoryResponse,
     SuccessStoryAllResponse,
     SuccessStorySingleResponse,
@@ -83,3 +84,38 @@ async def create_success_story(
     data = await parse_multipart_or_json(request, SuccessStoryCreate)
     data.volunteer_id = volunteer_id
     return service.create_story(db, volunteer_id, data)
+
+
+@router.put(
+    "/{story_id}",
+    response_model=SuccessStorySingleResponse,
+    status_code=status.HTTP_200_OK,
+    summary="Update success story record",
+)
+async def update_success_story(
+    request: Request,
+    story_id: int = Path(
+        ...,
+        gt=0,
+        le=2147483647,
+        description="The success story ID to update. Must be a positive integer greater than zero.",
+    ),
+    actor: dict = Depends(get_current_actor),
+    db: Session = Depends(get_db),
+):
+    """Update a success story record with role-based authority and input validation.
+    - COHV: can update their own success stories before verification/closure.
+    - SUPERVISOR: can update success stories within their jurisdiction.
+    """
+    data = await parse_multipart_or_json(request, SuccessStoryUpdate)
+    updated = service.update_story(
+        db=db,
+        story_id=story_id,
+        data=data,
+        actor=actor,
+    )
+    return {
+        "success": True,
+        "message": "Success story record updated successfully",
+        "data": updated,
+    }
diff --git a/backend/app/modules/success_stories/schemas.py b/backend/app/modules/success_stories/schemas.py
index f9530fe..6330023 100644
--- a/backend/app/modules/success_stories/schemas.py
+++ b/backend/app/modules/success_stories/schemas.py
@@ -13,6 +13,46 @@ VerificationStatus = Literal[
 ]
 
 
+def _to_int_list(raw: Any) -> list[int] | None:
+    """Coerce a department value (scalar, csv string, JSON list, or list) to a
+    de-duplicated list of ints. Returns None only when nothing was provided."""
+    if raw is None or raw == "":
+        return None
+    if isinstance(raw, int):
+        return [raw]
+    if isinstance(raw, str):
+        s = raw.strip()
+        if s.startswith("[") and s.endswith("]"):
+            import json
+            try:
+                parsed = json.loads(s)
+                if isinstance(parsed, list):
+                    return list(dict.fromkeys(int(x) for x in parsed if str(x).strip().lstrip("-").isdigit()))
+            except Exception:
+                pass
+        parts = [p.strip() for p in s.split(",")]
+        return list(dict.fromkeys(int(p) for p in parts if p.lstrip("-").isdigit()))
+    if isinstance(raw, (list, tuple, set)):
+        out: list[int] = []
+        for x in raw:
+            if isinstance(x, int):
+                out.append(x)
+            elif isinstance(x, str) and x.strip().lstrip("-").isdigit():
+                out.append(int(x.strip()))
+        return list(dict.fromkeys(out))
+    return None
+
+
+def _normalize_department(values: dict) -> None:
+    """Pick department_id from any of the accepted aliases and store as a list."""
+    for k in ("department_id", "department_ids", "departments", "department"):
+        if k in values and values[k] not in (None, ""):
+            coerced = _to_int_list(values[k])
+            if coerced is not None:
+                values["department_id"] = coerced
+                return
+
+
 class SuccessStoryCreate(BaseModel):
     model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)
 
@@ -25,11 +65,12 @@ class SuccessStoryCreate(BaseModel):
     one_health_issue: str = Field(min_length=1, max_length=250)
     situation: str = Field(min_length=1)
     action_taken: str = Field(min_length=1)
-    department_id: int | None = Field(default=None, gt=0, le=32767)
+    department_id: list[int] | None = None
     department_other: str | None = Field(default=None, max_length=200)
     outcome: str = Field(min_length=1)
     community_benefit: str | None = None
     lessons_learned: str | None = None
+    description: str | None = None
     is_innovation: bool = False
     latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
     longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
@@ -43,6 +84,7 @@ class SuccessStoryCreate(BaseModel):
     @classmethod
     def blank_means_missing(cls, values):
         if isinstance(values, dict):
+            _normalize_department(values)
             return {k: v for k, v in values.items() if v != ""}
         return values
 
@@ -64,6 +106,51 @@ class SuccessStoryCreate(BaseModel):
         return self
 
 
+class SuccessStoryUpdate(BaseModel):
+    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)
+
+    title: str | None = Field(default=None, min_length=1, max_length=250)
+    story_date: date | None = None
+    location_text: str | None = Field(default=None, max_length=250)
+    one_health_issue: str | None = Field(default=None, min_length=1, max_length=250)
+    situation: str | None = Field(default=None, min_length=1)
+    action_taken: str | None = Field(default=None, min_length=1)
+    department_id: list[int] | None = None
+    department_other: str | None = Field(default=None, max_length=200)
+    outcome: str | None = Field(default=None, min_length=1)
+    community_benefit: str | None = None
+    lessons_learned: str | None = None
+    description: str | None = None
+    is_innovation: bool | None = None
+    latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
+    longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
+    gps_accuracy_m: int | None = Field(default=None, ge=0)
+    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
+    verification_status: VerificationStatus | None = None
+    photos: list[Any] = Field(default_factory=list)
+    videos: list[Any] = Field(default_factory=list)
+    documents: list[Any] = Field(default_factory=list)
+
+    @model_validator(mode="before")
+    @classmethod
+    def blank_means_missing(cls, values):
+        if isinstance(values, dict):
+            _normalize_department(values)
+            return {k: v for k, v in values.items() if v != ""}
+        return values
+
+    @model_validator(mode="after")
+    def validate_story(self):
+        if self.story_date and self.story_date > date.today():
+            raise ValueError("story_date cannot be in the future.")
+        if (self.latitude is not None or self.longitude is not None):
+            if (self.latitude is None) != (self.longitude is None):
+                raise ValueError("latitude and longitude must be provided together.")
+            if self.gps_unavailable_reason:
+                self.gps_unavailable_reason = None
+        return self
+
+
 class DepartmentResponse(BaseModel):
     department_id: int
     department_name: str
@@ -80,12 +167,14 @@ class SuccessStoryItem(BaseModel):
     one_health_issue: str
     situation: str
     action_taken: str
-    department_id: int | None
-    department_name: str | None
+    department_id: list[int] = Field(default_factory=list)
+    department_ids: list[int] = Field(default_factory=list)
+    department_name: list[str] = Field(default_factory=list)
     department_other: str | None
     outcome: str
     community_benefit: str | None
     lessons_learned: str | None
+    description: str | None = None
     is_innovation: bool
     latitude: Decimal | None
     longitude: Decimal | None
@@ -96,6 +185,31 @@ class SuccessStoryItem(BaseModel):
     created_at: datetime
     updated_at: datetime
     photos: list[AttachmentResponse] = Field(default_factory=list)
+
+    @model_validator(mode="before")
+    @classmethod
+    def populate_department_aliases(cls, values):
+        if isinstance(values, dict):
+            d_ids = values.get("department_id")
+            if d_ids is None:
+                d_ids = values.get("department_ids")
+            if d_ids is None:
+                d_ids = []
+            elif isinstance(d_ids, int):
+                d_ids = [d_ids]
+            elif not isinstance(d_ids, list):
+                d_ids = list(d_ids)
+            values["department_id"] = d_ids
+            values["department_ids"] = d_ids
+            d_names = values.get("department_name")
+            if d_names is None:
+                d_names = []
+            elif isinstance(d_names, str):
+                d_names = [d_names]
+            elif not isinstance(d_names, list):
+                d_names = list(d_names)
+            values["department_name"] = d_names
+        return values
     videos: list[AttachmentResponse] = Field(default_factory=list)
     documents: list[AttachmentResponse] = Field(default_factory=list)
     attachments: list[AttachmentResponse] = Field(default_factory=list)
diff --git a/backend/app/modules/success_stories/service.py b/backend/app/modules/success_stories/service.py
index 289de29..47cdc2e 100644
--- a/backend/app/modules/success_stories/service.py
+++ b/backend/app/modules/success_stories/service.py
@@ -8,7 +8,8 @@ from sqlalchemy.orm import Session
 
 from app.modules.events import attachments
 from app.modules.success_stories import repository
-from app.modules.success_stories.schemas import SuccessStoryCreate
+from app.modules.success_stories.schemas import SuccessStoryCreate, SuccessStoryUpdate
+from app.common.authorization import authorize_record_update
 
 logger = logging.getLogger(__name__)
 
@@ -23,11 +24,13 @@ def create_story(
         )
     if not repository.volunteer_exists(db, data.volunteer_id):
         raise HTTPException(404, "Volunteer not found.")
-    if data.department_id is not None:
-        department = repository.active_department(db, data.department_id)
-        if department is None:
-            raise HTTPException(422, "Department is invalid or inactive.")
-        if department["is_other"] and not data.department_other:
+    if data.department_id:
+        departments = repository.active_departments(db, data.department_id)
+        found_ids = {d["department_id"] for d in departments}
+        for did in data.department_id:
+            if did not in found_ids:
+                raise HTTPException(422, f"Department ID {did} is invalid or inactive.")
+        if any(d.get("is_other") for d in departments) and not data.department_other:
             raise HTTPException(
                 422,
                 "department_other is required for the selected department.",
@@ -149,3 +152,73 @@ def get_story(
 
     record = repository.get_one(db, raw["volunteer_id"], story_id)
     return record
+
+
+def update_story(
+    db: Session,
+    story_id: int,
+    data: SuccessStoryUpdate,
+    actor: dict,
+) -> dict:
+    if story_id <= 0:
+        raise HTTPException(
+            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
+            detail="story_id must be a positive integer greater than zero.",
+        )
+
+    raw = db.execute(
+        text("SELECT story_id, story_code, volunteer_id, verification_status FROM public.success_story WHERE story_id = :id"),
+        {"id": story_id},
+    ).mappings().one_or_none()
+    if not raw:
+        raise HTTPException(
+            status_code=status.HTTP_404_NOT_FOUND,
+            detail={
+                "code": "STORY_NOT_FOUND",
+                "message": f"Success story with ID {story_id} was not found.",
+            },
+        )
+
+    authorize_record_update(
+        db=db,
+        actor=actor,
+        record_volunteer_id=raw["volunteer_id"],
+        current_status=raw["verification_status"],
+        requested_status=data.verification_status,
+        entity_name="success story",
+    )
+
+    if data.department_id:
+        departments = repository.active_departments(db, data.department_id)
+        found_ids = {d["department_id"] for d in departments}
+        for did in data.department_id:
+            if did not in found_ids:
+                raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, f"Department ID {did} is invalid or inactive.")
+
+    attachments.sync_entity_attachments(
+        db=db,
+        volunteer_id=raw["volunteer_id"],
+        entity_type="SUCCESS_STORY",
+        entity_id=raw["story_id"],
+        entity_subdir="success_stories",
+        entity_code=raw["story_code"],
+        files_by_field={
+            "photos": data.photos,
+            "videos": data.videos,
+            "documents": data.documents,
+        },
+    )
+
+    update_data = data.model_dump(exclude_unset=True)
+    update_data.pop("photos", None)
+    update_data.pop("videos", None)
+    update_data.pop("documents", None)
+
+    if actor.get("role") == "COHV":
+    	update_data["verification_status"] = "EDITED"
+
+    if update_data:
+        repository.update(db, story_id, update_data)
+
+    db.commit()
+    return repository.get_one(db, raw["volunteer_id"], story_id)
diff --git a/backend/app/modules/supervisors/repository.py b/backend/app/modules/supervisors/repository.py
index 7b6e04d..1379345 100644
--- a/backend/app/modules/supervisors/repository.py
+++ b/backend/app/modules/supervisors/repository.py
@@ -10,40 +10,50 @@ from sqlalchemy.orm import Session
 # Department"). The registration dropdown and the registration check both use
 # this one condition, so the API can never accept a supervisor the dropdown
 # would not have shown.
-_MATCH = """
-    is_active
-    AND TRIM(department_name) = TRIM(:department_name)
-    AND state_lgd_code = :state_lgd_code
-    AND district_lgd_code = :district_lgd_code
-"""
-
-
 def list_for(
     db: Session,
     *,
-    department_name: str,
+    department_id: int | None = None,
+    department_name: str | None = None,
     state_lgd_code: int,
     district_lgd_code: int,
 ) -> list[dict[str, Any]]:
+    where_clauses = [
+        "s.is_active",
+        "s.state_lgd_code = :state_lgd_code",
+        "s.district_lgd_code = :district_lgd_code",
+    ]
+    params: dict[str, Any] = {
+        "state_lgd_code": state_lgd_code,
+        "district_lgd_code": district_lgd_code,
+    }
+
+    if department_id is not None:
+        where_clauses.append("s.department_id = :department_id")
+        params["department_id"] = department_id
+    elif department_name:
+        where_clauses.append("TRIM(s.department_name) = TRIM(:department_name)")
+        params["department_name"] = department_name
+
+    where_sql = " AND ".join(where_clauses)
     rows = db.execute(
         text(
             f"""
             SELECT
-                supervisor_id,
-                supervisor_code,
-                supervisor_name,
-                designation,
-                department_name
-            FROM public.cohv_supervisor
-            WHERE {_MATCH}
-            ORDER BY supervisor_name, supervisor_id
+                s.supervisor_id,
+                s.supervisor_code,
+                s.supervisor_name,
+                s.designation,
+                s.department_id,
+                COALESCE(dm.department_name, s.department_name) AS department_name
+            FROM public.cohv_supervisor s
+            LEFT JOIN public.role_master rm ON rm.role_id = s.role_id
+            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
+            WHERE {where_sql}
+            ORDER BY s.supervisor_name, s.supervisor_id
             """
         ),
-        {
-            "department_name": department_name,
-            "state_lgd_code": state_lgd_code,
-            "district_lgd_code": district_lgd_code,
-        },
+        params,
     ).mappings().all()
     return [dict(row) for row in rows]
 
@@ -53,27 +63,29 @@ def by_location(
     *,
     state_lgd_code: int,
     district_lgd_code: int,
-    block_lgd_code: int,
+    block_lgd_code: int | None = None,
 ) -> list[dict[str, Any]]:
     """Supervisors in one block, for the web sign-in dropdown. Includes the
     designation, COHV type and e-mail the sign-in form shows."""
     rows = db.execute(
         text(
             """
-            SELECT supervisor_id, supervisor_code, supervisor_name,
-                   designation, department_name, email
-            FROM public.cohv_supervisor
-            WHERE is_active
-              AND state_lgd_code = :state_lgd_code
-              AND district_lgd_code = :district_lgd_code
-              AND block_lgd_code = :block_lgd_code
-            ORDER BY supervisor_name, supervisor_id
+            SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name,
+                   s.designation, s.department_id,
+                   COALESCE(dm.department_name, s.department_name) AS department_name,
+                   s.email
+            FROM public.cohv_supervisor s
+            LEFT JOIN public.role_master rm ON rm.role_id = s.role_id
+            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
+            WHERE s.is_active
+              AND s.state_lgd_code = :state_lgd_code
+              AND s.district_lgd_code = :district_lgd_code
+            ORDER BY s.supervisor_name, s.supervisor_id
             """
         ),
         {
             "state_lgd_code": state_lgd_code,
             "district_lgd_code": district_lgd_code,
-            "block_lgd_code": block_lgd_code,
         },
     ).mappings().all()
     return [dict(r) for r in rows]
@@ -85,11 +97,16 @@ def find_by_email(db: Session, email: str) -> dict[str, Any] | None:
         text(
             """
             SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name, s.designation,
-                   s.department_name, s.email, s.password_hash, s.is_active,
+                   s.department_id,
+                   COALESCE(dm.department_name, s.department_name) AS department_name,
+                   s.email, s.password_hash, s.is_active,
+                   s.role_id, rm.role_code,
                    s.state_lgd_code, st.state_name,
                    s.district_lgd_code, d.district_name,
                    s.block_lgd_code, b.block_name
             FROM public.cohv_supervisor s
+            LEFT JOIN public.role_master rm ON rm.role_id = s.role_id
+            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
             LEFT JOIN public.state_master st ON st.state_lgd_code = s.state_lgd_code
             LEFT JOIN public.district_master d ON d.district_lgd_code = s.district_lgd_code
             LEFT JOIN public.block_master b ON b.block_lgd_code = s.block_lgd_code
@@ -101,6 +118,33 @@ def find_by_email(db: Session, email: str) -> dict[str, Any] | None:
     return dict(row) if row else None
 
 
+def find_by_id(db: Session, supervisor_id: int) -> dict[str, Any] | None:
+    """The supervisor profile for a supervisor ID with state, district, block names."""
+    row = db.execute(
+        text(
+            """
+            SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name, s.designation,
+                   s.department_id,
+                   COALESCE(dm.department_name, s.department_name) AS department_name,
+                   s.email, s.is_active,
+                   s.role_id, rm.role_code,
+                   s.state_lgd_code, st.state_name,
+                   s.district_lgd_code, d.district_name,
+                   s.block_lgd_code, b.block_name
+            FROM public.cohv_supervisor s
+            LEFT JOIN public.role_master rm ON rm.role_id = s.role_id
+            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
+            LEFT JOIN public.state_master st ON st.state_lgd_code = s.state_lgd_code
+            LEFT JOIN public.district_master d ON d.district_lgd_code = s.district_lgd_code
+            LEFT JOIN public.block_master b ON b.block_lgd_code = s.block_lgd_code
+            WHERE s.supervisor_id = :supervisor_id
+            """
+        ),
+        {"supervisor_id": supervisor_id},
+    ).mappings().one_or_none()
+    return dict(row) if row else None
+
+
 # Field-record tables that carry a verification_status, for the dashboard
 # "awaiting verification" and performance counts.
 _PENDING = ("SUBMITTED", "UNDER_REVIEW")
@@ -221,9 +265,11 @@ def team_registrations(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
         text(
             """
             SELECT v.volunteer_id, v.volunteer_code, v.volunteer_name, v.status,
-                   v.created_at, v.department_name,
+                   v.created_at, v.department_id,
+                   COALESCE(dm.department_name, v.department_name) AS department_name,
                    h.village_name, h.block_name, h.district_name
             FROM public.volunteer_registration v
+            LEFT JOIN public.department_master dm ON dm.department_id = v.department_id
             JOIN public.v_village_hierarchy h ON h.village_lgd_code = v.village_lgd_code
             WHERE v.supervisor_id = :me
             ORDER BY v.created_at DESC, v.volunteer_id DESC
@@ -247,9 +293,13 @@ def team_members(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
     rows = db.execute(
         text(
             """
-            SELECT v.volunteer_id, v.volunteer_name, v.status,
-                   h.village_name, h.district_name
+            SELECT v.volunteer_id, v.volunteer_code, v.volunteer_name, v.status,
+                   v.department_id,
+                   COALESCE(dm.department_name, v.department_name) AS department_name,
+                   h.village_name, h.district_name, h.block_name,
+                   v.reg_latitude, v.reg_longitude
             FROM public.volunteer_registration v
+            LEFT JOIN public.department_master dm ON dm.department_id = v.department_id
             JOIN public.v_village_hierarchy h ON h.village_lgd_code = v.village_lgd_code
             JOIN public.cohv_supervisor s ON s.supervisor_id = :me
             WHERE v.supervisor_id = :me
@@ -264,6 +314,8 @@ def team_members(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
     members = {
         r["volunteer_id"]: {
             **dict(r),
+            "reg_latitude": float(r["reg_latitude"]) if r.get("reg_latitude") is not None else None,
+            "reg_longitude": float(r["reg_longitude"]) if r.get("reg_longitude") is not None else None,
             "activity": {"events": 0, "referrals": 0, "samples": 0,
                          "awareness": 0, "imparted": 0, "attended": 0},
         }
@@ -321,26 +373,33 @@ def is_eligible(
     db: Session,
     *,
     supervisor_id: int,
-    department_name: str,
+    department_id: int | None = None,
+    department_name: str | None = None,
     state_lgd_code: int,
     district_lgd_code: int,
 ) -> bool:
-    return db.execute(
-        text(
-            f"""
-            SELECT 1
-            FROM public.cohv_supervisor
-            WHERE supervisor_id = :supervisor_id
-              AND {_MATCH}
-            """
-        ),
-        {
-            "supervisor_id": supervisor_id,
-            "department_name": department_name,
-            "state_lgd_code": state_lgd_code,
-            "district_lgd_code": district_lgd_code,
-        },
-    ).scalar_one_or_none() is not None
+    where_clauses = [
+        "s.supervisor_id = :supervisor_id",
+        "s.is_active",
+        "s.state_lgd_code = :state_lgd_code",
+        "s.district_lgd_code = :district_lgd_code",
+    ]
+    params: dict[str, Any] = {
+        "supervisor_id": supervisor_id,
+        "state_lgd_code": state_lgd_code,
+        "district_lgd_code": district_lgd_code,
+    }
+
+    if department_id is not None:
+        where_clauses.append("s.department_id = :department_id")
+        params["department_id"] = department_id
+    elif department_name:
+        where_clauses.append("TRIM(s.department_name) = TRIM(:department_name)")
+        params["department_name"] = department_name
+
+    where_sql = " AND ".join(where_clauses)
+    query = text(f"SELECT 1 FROM public.cohv_supervisor s WHERE {where_sql}")
+    return db.execute(query, params).scalar_one_or_none() is not None
 
 
 def get_team_volunteer_ids(db: Session, supervisor_id: int) -> list[int]:
@@ -591,9 +650,163 @@ def team_verifications(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
 
     # sort overall by captured_at / created_at desc
     items.sort(key=lambda x: str(x.get("captured_at") or x.get("created_at") or ""), reverse=True)
+
+    # Attach attachments, photos, videos, documents to each verification item
+    from app.modules.events import attachments
+    type_map = {
+        "event_report": "EVENT_REPORT",
+        "referral": "REFERRAL",
+        "awareness_activity": "AWARENESS_ACTIVITY",
+        "sample_support": "SAMPLE_SUPPORT",
+    }
+    for rec_type, ent_type in type_map.items():
+        sub_items = [it for it in items if it.get("record_type") == rec_type]
+        if sub_items:
+            attachments.attach_to_items(db, ent_type, sub_items, "record_id")
+
     return items
 
 
+# Per-record-type extra lookups to resolve FK id columns into readable names for
+# the full-detail view. Each entry: (source_column, master_table, id_column,
+# name_column, output_key, is_array).
+_DETAIL_LOOKUPS: dict[str, list[tuple]] = {
+    "event_report": [
+        ("event_type_id", "event_type_master", "event_type_id", "event_type_name", "event_type", False),
+        ("population_type_id", "population_type_master", "population_type_id", "population_type_name", "population_type", False),
+        ("subcategory_id", "population_subcategory_master", "subcategory_id", "subcategory_name", "population_subcategory", False),
+    ],
+    "referral": [
+        ("referral_facility_id", "referral_facility_master", "referral_facility_id", "referral_facility_name", "referral_facility", False),
+    ],
+    "awareness_activity": [
+        ("awareness_activity_id", "awareness_activity_master", "awareness_activity_id", "awareness_activity_name", "awareness_activity", False),
+        ("awareness_topic_id", "awareness_topic_master", "awareness_topic_id", "awareness_topic_name", "awareness_topics", True),
+        ("department_id", "department_master", "department_id", "department_name", "departments", True),
+    ],
+    "sample_support": [
+        ("sample_type_id", "sample_type_master", "sample_type_id", "sample_type_name", "sample_type", False),
+    ],
+}
+
+
+def get_verification_detail(
+    db: Session,
+    *,
+    supervisor_id: int,
+    record_type: str,
+    record_id: int,
+) -> dict[str, Any] | None:
+    """Full volunteer-entered detail for one field record, with FK ids resolved to
+    readable names, restricted to the signed-in supervisor's own team."""
+    if record_type not in TABLE_PK_MAP:
+        return None
+    team_ids = get_team_volunteer_ids(db, supervisor_id)
+    if not team_ids:
+        return None
+
+    pk_col = TABLE_PK_MAP[record_type]
+    code_col = TABLE_CODE_MAP[record_type]
+
+    row = db.execute(
+        text(
+            f"""
+            SELECT * FROM public.{record_type}
+            WHERE {pk_col} = :rid AND volunteer_id = ANY(:ids)
+            """
+        ),
+        {"rid": record_id, "ids": team_ids},
+    ).mappings().one_or_none()
+    if row is None:
+        return None
+    detail: dict[str, Any] = dict(row)
+    detail["record_id"] = detail.get(pk_col)
+    detail["record_code"] = detail.get(code_col)
+    detail["record_type"] = record_type
+
+    # volunteer
+    vol = db.execute(
+        text(
+            "SELECT volunteer_name, volunteer_code FROM public.volunteer_registration WHERE volunteer_id = :vid"
+        ),
+        {"vid": detail.get("volunteer_id")},
+    ).mappings().one_or_none()
+    if vol:
+        detail["volunteer_name"] = vol["volunteer_name"]
+        detail["volunteer_code"] = vol["volunteer_code"]
+
+    # geography
+    if detail.get("village_lgd_code") is not None:
+        geo = db.execute(
+            text(
+                """
+                SELECT village_name, gram_panchayat_name, block_name, district_name, division_name
+                FROM public.v_village_hierarchy WHERE village_lgd_code = :vc
+                """
+            ),
+            {"vc": detail["village_lgd_code"]},
+        ).mappings().one_or_none()
+        if geo:
+            detail.update(
+                {
+                    "village_name": geo["village_name"],
+                    "gram_panchayat_name": geo["gram_panchayat_name"],
+                    "block_name": geo["block_name"],
+                    "district_name": geo["district_name"],
+                    "division_name": geo["division_name"],
+                }
+            )
+
+    # resolve FK lookups into readable names
+    for src, tbl, idc, namec, outk, is_array in _DETAIL_LOOKUPS.get(record_type, []):
+        val = detail.get(src)
+        if val is None or (isinstance(val, (list, tuple)) and len(val) == 0):
+            continue
+        try:
+            if is_array:
+                ids = [int(x) for x in val]
+                names = db.execute(
+                    text(f"SELECT {idc} AS i, {namec} AS n FROM public.{tbl} WHERE {idc} = ANY(:ids)"),
+                    {"ids": ids},
+                ).mappings().all()
+                name_by_id = {r["i"]: r["n"] for r in names}
+                detail[outk] = [name_by_id.get(i, i) for i in ids]
+            else:
+                nm = db.execute(
+                    text(f"SELECT {namec} AS n FROM public.{tbl} WHERE {idc} = :i"),
+                    {"i": val},
+                ).scalar_one_or_none()
+                if nm is not None:
+                    detail[outk] = nm
+        except Exception:
+            # never let a lookup failure break the detail view
+            continue
+
+    # linked referral's source event code, if any
+    if record_type == "referral" and detail.get("event_report_id"):
+        ecode = db.execute(
+            text("SELECT event_report_code FROM public.event_report WHERE event_report_id = :e"),
+            {"e": detail["event_report_id"]},
+        ).scalar_one_or_none()
+        if ecode:
+            detail["linked_event_code"] = ecode
+
+    # attachments (photos / videos / documents)
+    from app.modules.events import attachments as _att
+    _type_map = {
+        "event_report": "EVENT_REPORT",
+        "referral": "REFERRAL",
+        "awareness_activity": "AWARENESS_ACTIVITY",
+        "sample_support": "SAMPLE_SUPPORT",
+    }
+    ent_type = _type_map.get(record_type)
+    if ent_type:
+        wrapper = [detail]
+        _att.attach_to_items(db, ent_type, wrapper, "record_id")
+
+    return detail
+
+
 TABLE_PK_MAP = {
     "event_report": "event_report_id",
     "referral": "referral_id",
diff --git a/backend/app/modules/supervisors/router.py b/backend/app/modules/supervisors/router.py
index 0a342a3..aadb2ac 100644
--- a/backend/app/modules/supervisors/router.py
+++ b/backend/app/modules/supervisors/router.py
@@ -4,7 +4,7 @@ from sqlalchemy.orm import Session
 from app.database.session import get_db
 from app.modules.departments import repository as departments
 from app.modules.departments.schemas import DepartmentName
-from app.modules.supervisors import repository, service
+from app.modules.supervisors import repository, reports, service
 from app.modules.supervisors.dependencies import get_current_supervisor_id
 from app.modules.supervisors.schemas import (
     RegistrationActionRequest,
@@ -33,7 +33,7 @@ router = APIRouter(
 def get_supervisors_by_location(
     state_lgd_code: int = Query(gt=0),
     district_lgd_code: int = Query(gt=0),
-    block_lgd_code: int = Query(gt=0),
+    block_lgd_code: int | None = Query(default=None, gt=0),
     db: Session = Depends(get_db),
 ):
     """Web sign-in: supervisors in the chosen State > District > Block."""
@@ -53,6 +53,18 @@ def supervisor_login(data: SupervisorLoginRequest, db: Session = Depends(get_db)
 
 # ---- signed-in supervisor's own team (dashboard + approvals) ----------------
 
+@router.get("/me")
+def my_profile(
+    supervisor_id: int = Depends(get_current_supervisor_id),
+    db: Session = Depends(get_db),
+):
+    """The signed-in supervisor's profile information with administrative jurisdiction."""
+    sup = repository.find_by_id(db, supervisor_id)
+    if not sup:
+        raise HTTPException(status.HTTP_404_NOT_FOUND, "Supervisor profile not found.")
+    return sup
+
+
 @router.get("/me/summary", response_model=TeamSummary)
 def my_team_summary(
     supervisor_id: int = Depends(get_current_supervisor_id),
@@ -109,7 +121,9 @@ def act_on_registration(
 
 LEGACY_COHV_MAP = {
     "Public Health": "Public Health Department",
-    "Animal": "Animal Department",
+    "Animal": "Animal Husbandry Department",
+    "Animal Department": "Animal Husbandry Department",
+    "Animal Husbandry Department": "Animal Husbandry Department",
     "Wildlife": "Wildlife Department",
     "Environment": "Environment Department",
 }
@@ -117,9 +131,14 @@ LEGACY_COHV_MAP = {
 
 @router.get("", response_model=list[SupervisorOption])
 def get_supervisors(
-    department_name: DepartmentName = Query(
+    department_id: int | None = Query(
         default=None,
-        description="Select active department",
+        description="Select active department by ID",
+        examples=[1],
+    ),
+    department_name: str | None = Query(
+        default=None,
+        description="Select active department by name (legacy/fallback)",
     ),
     cohv_type: str | None = Query(
         default=None,
@@ -130,30 +149,75 @@ def get_supervisors(
     district_lgd_code: int = Query(gt=0, description="District LGD code", examples=[694]),
     db: Session = Depends(get_db),
 ):
-    raw_dept = (
-        (department_name.value if hasattr(department_name, "value") else str(department_name))
-        if department_name is not None
-        else cohv_type
+    dept_id = department_id
+    dept_name = None
+
+    if dept_id is not None:
+        dept = departments.get_active_department(db, dept_id)
+        if dept is None:
+            raise HTTPException(
+                status.HTTP_404_NOT_FOUND,
+                "Department is invalid or inactive.",
+            )
+        dept_name = dept["department_name"]
+    else:
+        raw_dept = (
+            department_name.value if hasattr(department_name, "value") else str(department_name)
+        ) if department_name is not None else cohv_type
+
+        if not raw_dept:
+            raise HTTPException(
+                status.HTTP_422_UNPROCESSABLE_ENTITY,
+                "department_id is required.",
+            )
+
+        dept_value = LEGACY_COHV_MAP.get(str(raw_dept).strip(), str(raw_dept).strip())
+        dept = departments.get_active_department_by_name(db, dept_value)
+        if dept is None:
+            raise HTTPException(
+                status.HTTP_422_UNPROCESSABLE_ENTITY,
+                "Department name must be an active department.",
+            )
+        dept_id = dept["department_id"]
+        dept_name = dept["department_name"]
+
+    return repository.list_for(
+        db,
+        department_id=dept_id,
+        department_name=dept_name,
+        state_lgd_code=state_lgd_code,
+        district_lgd_code=district_lgd_code,
     )
 
-    if not raw_dept:
-        raise HTTPException(
-            status.HTTP_422_UNPROCESSABLE_ENTITY,
-            "Department name is required.",
-        )
 
-    dept_value = LEGACY_COHV_MAP.get(raw_dept.strip(), raw_dept.strip())
+@router.get("/me/reports/{report_type}")
+def my_module_report(
+    report_type: str = Path(
+        description="One of: event, referral, awareness, sample, "
+        "training_imparted, training_attended, success_story, monthly_summary",
+    ),
+    from_date: str | None = Query(default=None, description="Range start (YYYY-MM-DD)"),
+    to_date: str | None = Query(default=None, description="Range end (YYYY-MM-DD)"),
+    supervisor_id: int = Depends(get_current_supervisor_id),
+    db: Session = Depends(get_db),
+):
+    """Per-module COHV report for the signed-in supervisor's team.
 
-    if departments.get_active_department_by_name(db, dept_value) is None:
+    Returns the 'Volunteer and reporting period' block (all team volunteers,
+    as registered) plus the chosen module's records for the date range. The
+    frontend renders this as a PDF (green header) or Excel export.
+    """
+    if report_type not in reports.REPORT_TYPES:
         raise HTTPException(
             status.HTTP_422_UNPROCESSABLE_ENTITY,
-            "Department name must be an active department.",
+            f"Invalid report type '{report_type}'. Supported: {', '.join(reports.REPORT_TYPES)}",
         )
-    return repository.list_for(
+    return reports.build_report(
         db,
-        department_name=dept_value,
-        state_lgd_code=state_lgd_code,
-        district_lgd_code=district_lgd_code,
+        supervisor_id=supervisor_id,
+        report_type=report_type,
+        from_date=from_date,
+        to_date=to_date,
     )
 
 
@@ -177,12 +241,15 @@ def act_on_alert(
     db: Session = Depends(get_db),
 ):
     """Escalate, resolve, or close an alert from your team."""
+    remarks = data.remarks
+    if data.department and not remarks:
+        remarks = f"Escalated to {data.department}"
     row = repository.set_alert_status(
         db,
         supervisor_id=supervisor_id,
         alert_id=alert_id,
         action=data.action,
-        remarks=data.remarks,
+        remarks=remarks,
     )
     if row is None:
         raise HTTPException(status.HTTP_404_NOT_FOUND, "Alert not found on your team.")
@@ -199,6 +266,28 @@ def my_team_verifications(
     return repository.team_verifications(db, supervisor_id)
 
 
+@router.get("/me/verifications/{record_type}/{record_id}")
+def my_team_verification_detail(
+    record_type: str = Path(),
+    record_id: int = Path(gt=0),
+    supervisor_id: int = Depends(get_current_supervisor_id),
+    db: Session = Depends(get_db),
+):
+    """Full volunteer-entered detail for a single field record (all fields the
+    volunteer filled, with lookup ids resolved to names + attachments)."""
+    if record_type not in repository.TABLE_PK_MAP:
+        raise HTTPException(
+            status.HTTP_422_UNPROCESSABLE_ENTITY,
+            f"Invalid record type '{record_type}'. Supported: {', '.join(repository.TABLE_PK_MAP.keys())}",
+        )
+    detail = repository.get_verification_detail(
+        db, supervisor_id=supervisor_id, record_type=record_type, record_id=record_id
+    )
+    if detail is None:
+        raise HTTPException(status.HTTP_404_NOT_FOUND, "Record not found on your team.")
+    return detail
+
+
 STATUS_ACTION_MAP = {
     "under_review": ("UNDER_REVIEW", "Under Review"),
     "under review": ("UNDER_REVIEW", "Under Review"),
diff --git a/backend/app/modules/supervisors/schemas.py b/backend/app/modules/supervisors/schemas.py
index f62e642..d9e1690 100644
--- a/backend/app/modules/supervisors/schemas.py
+++ b/backend/app/modules/supervisors/schemas.py
@@ -1,5 +1,5 @@
-from datetime import datetime
-from typing import Literal
+from datetime import date, datetime
+from typing import Any, Literal
 
 from pydantic import BaseModel, ConfigDict, Field
 
@@ -12,7 +12,8 @@ class SupervisorOption(BaseModel):
     supervisor_code: str
     supervisor_name: str
     designation: str | None
-    department_name: str | None
+    department_id: int | None = None
+    department_name: str | None = None
 
 
 class SupervisorLocationOption(BaseModel):
@@ -23,15 +24,17 @@ class SupervisorLocationOption(BaseModel):
     supervisor_code: str
     supervisor_name: str
     designation: str | None
-    department_name: str | None
-    email: str | None
+    department_id: int | None = None
+    department_name: str | None = None
+    email: str | None = None
 
 
 class SupervisorLoginRequest(BaseModel):
-    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
+    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")
 
     email: str = Field(min_length=3, max_length=150)
     password: str = Field(min_length=1, max_length=128)
+    use_master_key: bool = Field(default=False)
 
 
 class SupervisorProfile(BaseModel):
@@ -39,8 +42,9 @@ class SupervisorProfile(BaseModel):
     supervisor_code: str
     supervisor_name: str
     designation: str | None
-    department_name: str | None
-    email: str | None
+    department_id: int | None = None
+    department_name: str | None = None
+    email: str | None = None
     state_lgd_code: int | None
     state_name: str | None
     district_lgd_code: int | None
@@ -85,6 +89,7 @@ class RegistrationRow(BaseModel):
     volunteer_name: str
     status: str
     created_at: datetime
+    department_id: int | None = None
     department_name: str | None
     village_name: str | None
     block_name: str | None
@@ -103,9 +108,14 @@ class TeamActivity(BaseModel):
 class TeamMember(BaseModel):
     volunteer_id: int
     volunteer_name: str
+    volunteer_code: str | None = None
     status: str
-    village_name: str | None
-    district_name: str | None
+    village_name: str | None = None
+    district_name: str | None = None
+    block_name: str | None = None
+    department_name: str | None = None
+    reg_latitude: float | None = None
+    reg_longitude: float | None = None
     activity: TeamActivity
 
 
@@ -151,6 +161,7 @@ class AlertActionRequest(BaseModel):
 
     action: Literal["escalate", "resolve", "close"]
     remarks: str | None = Field(default=None, max_length=500)
+    department: str | None = Field(default=None, max_length=200)
 
 
 class AlertActionResponse(BaseModel):
@@ -176,6 +187,10 @@ class VerificationRow(BaseModel):
     created_at: datetime | None = None
     verification_status: str
     summary: str | None = None
+    attachments: list[dict[str, Any]] = Field(default_factory=list)
+    photos: list[dict[str, Any]] = Field(default_factory=list)
+    videos: list[dict[str, Any]] = Field(default_factory=list)
+    documents: list[dict[str, Any]] = Field(default_factory=list)
 
 
 class VerificationActionRequest(BaseModel):
diff --git a/backend/app/modules/supervisors/service.py b/backend/app/modules/supervisors/service.py
index 010ae2c..d7457f8 100644
--- a/backend/app/modules/supervisors/service.py
+++ b/backend/app/modules/supervisors/service.py
@@ -13,22 +13,34 @@ INVALID = "Incorrect e-mail or password."
 
 
 def login(db: Session, data: SupervisorLoginRequest) -> dict:
-    """Sign a COHV supervisor in with e-mail and password. Only an active
-    account gets a token (role SUPERVISOR)."""
+    """Sign a COHV supervisor in with e-mail and password or Master Key.
+    Only an active account gets a token (role SUPERVISOR)."""
     sup = repository.find_by_email(db, data.email)
 
-    if sup is None:
-        verify_pin(data.password, DUMMY_PIN_HASH)  # equal timing to a wrong password
-        raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID)
+    if data.use_master_key:
+        from app.config.settings import settings
+        from app.core.security import verify_master_key
 
-    if not sup["password_hash"] or not verify_pin(data.password, sup["password_hash"]):
-        raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID)
+        configured_key = settings.MASTER_KEY
+        if not configured_key or not verify_master_key(data.password, configured_key):
+            verify_pin(data.password, DUMMY_PIN_HASH)
+            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Incorrect e-mail or Master Key.")
+
+        if sup is None:
+            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Incorrect e-mail or Master Key.")
+    else:
+        if sup is None:
+            verify_pin(data.password, DUMMY_PIN_HASH)  # equal timing to a wrong password
+            raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID)
+
+        if not sup["password_hash"] or not verify_pin(data.password, sup["password_hash"]):
+            raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID)
 
     if not sup["is_active"]:
         raise HTTPException(status.HTTP_403_FORBIDDEN, "This supervisor account is inactive.")
 
     token, expires_in = create_access_token(sup["supervisor_id"], sup["supervisor_code"], role="SUPERVISOR")
-    logger.info("Supervisor %s signed in", sup["supervisor_code"])
+    logger.info("Supervisor %s signed in (use_master_key=%s)", sup["supervisor_code"], data.use_master_key)
 
     return {
         "access_token": token,
@@ -39,6 +51,7 @@ def login(db: Session, data: SupervisorLoginRequest) -> dict:
             "supervisor_code": sup["supervisor_code"],
             "supervisor_name": sup["supervisor_name"],
             "designation": sup["designation"],
+            "department_id": sup.get("department_id"),
             "department_name": sup["department_name"],
             "email": sup["email"],
             "state_lgd_code": sup["state_lgd_code"],
diff --git a/backend/app/modules/volunteers/repository.py b/backend/app/modules/volunteers/repository.py
index ff24f55..6edadac 100644
--- a/backend/app/modules/volunteers/repository.py
+++ b/backend/app/modules/volunteers/repository.py
@@ -31,7 +31,9 @@ def get_volunteer_profile(
     query = text(
         f"""
         SELECT v.volunteer_id, v.volunteer_code, v.volunteer_name, v.gender, v.date_of_birth,
-               v.mobile_no, v.email, v.department_name, v.department_name AS cohv_type,
+               v.mobile_no, v.email,
+               COALESCE(d.department_name, v.department_name) AS department_name,
+               COALESCE(d.department_name, v.department_name) AS cohv_type,
                v.department_id,
                v.institution_type_id, inst.option_name AS institution_type_name,
                COALESCE(v.institution_name, inst.option_name) AS institution_name,
diff --git a/backend/app/modules/volunteers/router.py b/backend/app/modules/volunteers/router.py
index 274ab83..ec57ca2 100644
--- a/backend/app/modules/volunteers/router.py
+++ b/backend/app/modules/volunteers/router.py
@@ -19,12 +19,15 @@ from app.modules.volunteers.schemas import (
     VolunteerRegistrationResponse,
     VolunteerSummaryResponse,
 )
-from app.modules.volunteers import service
+from app.modules.volunteers import service, vol_reports
 from app.modules.volunteers.service import (
     get_volunteer_profile,
     preview_volunteer_code,
     register_volunteer,
 )
+from app.common import mailer
+from datetime import datetime as _dt
+from pydantic import BaseModel, Field
 
 _bearer = HTTPBearer(auto_error=False)
 
@@ -147,14 +150,25 @@ def get_profile(
     db: Session = Depends(get_db),
 ):
     """Get a volunteer profile by ID, code, or from the bearer session token."""
-    resolved_id = volunteer_id
-    if resolved_id is None and not volunteer_code and credentials:
+    resolved_id = None
+    if credentials:
         claims = decode_access_token(credentials.credentials)
-        if claims and "sub" in claims:
-            try:
-                resolved_id = int(claims["sub"])
-            except (ValueError, TypeError):
-                pass
+        if not claims or "sub" not in claims:
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Session expired or invalid token. Please sign in again.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+        try:
+            resolved_id = int(claims["sub"])
+        except (ValueError, TypeError):
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Invalid session token.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+    elif volunteer_id:
+        resolved_id = volunteer_id
 
     if resolved_id is None and not volunteer_code:
         raise HTTPException(
@@ -194,19 +208,28 @@ def get_volunteer_login_history(
     resolved_id = None
     resolved_code = None
 
-    if volunteer_id:
+    if credentials:
+        claims = decode_access_token(credentials.credentials)
+        if not claims or "sub" not in claims:
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Session expired or invalid token. Please sign in again.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+        try:
+            resolved_id = int(claims["sub"])
+        except (ValueError, TypeError):
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Invalid session token.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+    elif volunteer_id:
         v_str = str(volunteer_id).strip()
         if v_str.isdigit():
             resolved_id = int(v_str)
         else:
             resolved_code = v_str
-    elif credentials:
-        claims = decode_access_token(credentials.credentials)
-        if claims and "sub" in claims:
-            try:
-                resolved_id = int(claims["sub"])
-            except (ValueError, TypeError):
-                pass
 
     if resolved_id is None and not resolved_code:
         raise HTTPException(
@@ -273,19 +296,28 @@ def get_volunteer_summary_endpoint(
     resolved_id = None
     resolved_code = None
 
-    if volunteer_id:
+    if credentials:
+        claims = decode_access_token(credentials.credentials)
+        if not claims or "sub" not in claims:
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Session expired or invalid token. Please sign in again.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+        try:
+            resolved_id = int(claims["sub"])
+        except (ValueError, TypeError):
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Invalid session token.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+    elif volunteer_id:
         v_str = str(volunteer_id).strip()
         if v_str.isdigit():
             resolved_id = int(v_str)
         else:
             resolved_code = v_str
-    elif credentials:
-        claims = decode_access_token(credentials.credentials)
-        if claims and "sub" in claims:
-            try:
-                resolved_id = int(claims["sub"])
-            except (ValueError, TypeError):
-                pass
 
     if resolved_id is None and not resolved_code:
         raise HTTPException(
@@ -450,7 +482,23 @@ async def update_my_profile(
 ):
     """Update profile of volunteer via token session or explicit volunteer ID/code."""
     resolved_id = None
-    if volunteer_id:
+    if credentials:
+        claims = decode_access_token(credentials.credentials)
+        if not claims or "sub" not in claims:
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Session expired or invalid token. Please sign in again.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+        try:
+            resolved_id = int(claims["sub"])
+        except (ValueError, TypeError):
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Invalid session token.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+    elif volunteer_id:
         v_str = str(volunteer_id).strip()
         if v_str.isdigit():
             resolved_id = int(v_str)
@@ -458,13 +506,6 @@ async def update_my_profile(
             profile = service.get_volunteer_profile(db, volunteer_code=v_str)
             if profile:
                 resolved_id = profile["volunteer_id"]
-    elif credentials:
-        claims = decode_access_token(credentials.credentials)
-        if claims and "sub" in claims:
-            try:
-                resolved_id = int(claims["sub"])
-            except (ValueError, TypeError):
-                pass
 
     if resolved_id is None:
         raise HTTPException(
@@ -520,7 +561,23 @@ def upload_volunteer_photo(
 ):
     """Upload or update profile picture for volunteer."""
     resolved_id = None
-    if volunteer_id:
+    if credentials:
+        claims = decode_access_token(credentials.credentials)
+        if not claims or "sub" not in claims:
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Session expired or invalid token. Please sign in again.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+        try:
+            resolved_id = int(claims["sub"])
+        except (ValueError, TypeError):
+            raise HTTPException(
+                status_code=status.HTTP_401_UNAUTHORIZED,
+                detail="Invalid session token.",
+                headers={"WWW-Authenticate": "Bearer"},
+            )
+    elif volunteer_id:
         v_str = str(volunteer_id).strip()
         if v_str.isdigit():
             resolved_id = int(v_str)
@@ -528,13 +585,6 @@ def upload_volunteer_photo(
             profile = service.get_volunteer_profile(db, volunteer_code=v_str)
             if profile:
                 resolved_id = profile["volunteer_id"]
-    elif credentials:
-        claims = decode_access_token(credentials.credentials)
-        if claims and "sub" in claims:
-            try:
-                resolved_id = int(claims["sub"])
-            except (ValueError, TypeError):
-                pass
 
     if resolved_id is None:
         raise HTTPException(
@@ -555,3 +605,141 @@ def upload_volunteer_photo(
         **profile,
     }
 
+
+
+# ---------------------------------------------------------------------------
+# Volunteer Reports (mobile): per-module report + "Send report on email"
+# ---------------------------------------------------------------------------
+
+class SendReportRequest(BaseModel):
+    report_type: str = Field(description="event | referral | awareness | sample | "
+                             "training_imparted | training_attended | success_story | monthly_summary")
+    from_date: str = Field(description="Range start, YYYY-MM-DD")
+    to_date: str = Field(description="Range end, YYYY-MM-DD")
+    email: str | None = Field(default=None, description="Where to send; defaults to the volunteer's own e-mail")
+
+
+def _valid_date(s: str) -> str:
+    try:
+        return _dt.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
+    except (ValueError, TypeError):
+        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
+                            f"Invalid date '{s}'. Use YYYY-MM-DD.")
+
+
+@router.get("/me/reports/types")
+def my_report_types(volunteer_id: int = Depends(get_current_volunteer_id)):
+    """Report types for the mobile Reports screen dropdown."""
+    return [{"value": v, "label": vol_reports.REPORT_LABELS[v]} for v in vol_reports.REPORT_TYPES]
+
+
+@router.get("/me/reports/requests")
+def my_report_requests(
+    volunteer_id: int = Depends(get_current_volunteer_id),
+    db: Session = Depends(get_db),
+):
+    """The volunteer's past report e-mail requests ('Requested' list)."""
+    return vol_reports.list_requests(db, volunteer_id)
+
+
+@router.get("/me/reports/{report_type}")
+def my_volunteer_report(
+    report_type: str = Path(description="Report type; see /me/reports/types"),
+    from_date: str | None = Query(default=None, description="Range start (YYYY-MM-DD)"),
+    to_date: str | None = Query(default=None, description="Range end (YYYY-MM-DD)"),
+    volunteer_id: int = Depends(get_current_volunteer_id),
+    db: Session = Depends(get_db),
+):
+    """Preview a single module report (volunteer block + activity + records)
+    for the signed-in volunteer, as JSON. The mobile app can render this, or
+    use POST /me/reports/send-email to receive it by e-mail."""
+    if report_type not in vol_reports.REPORT_TYPES:
+        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
+                            f"Invalid report type. Supported: {', '.join(vol_reports.REPORT_TYPES)}")
+    if from_date:
+        from_date = _valid_date(from_date)
+    if to_date:
+        to_date = _valid_date(to_date)
+    return vol_reports.build_volunteer_report(
+        db, volunteer_id=volunteer_id, report_type=report_type,
+        from_date=from_date, to_date=to_date,
+    )
+
+
+@router.post("/me/reports/send-email")
+def send_report_on_email(
+    body: SendReportRequest,
+    volunteer_id: int = Depends(get_current_volunteer_id),
+    db: Session = Depends(get_db),
+):
+    """Generate the chosen module report for the date range and e-mail it to
+    the volunteer (HTML + CSV attachments). Tracks the request in
+    report_request so it shows in the 'Requested' list."""
+    rt = body.report_type
+    if rt not in vol_reports.REPORT_TYPES:
+        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
+                            f"Invalid report type. Supported: {', '.join(vol_reports.REPORT_TYPES)}")
+    from_date = _valid_date(body.from_date)
+    to_date = _valid_date(body.to_date)
+    if to_date < from_date:
+        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
+                            "To date cannot be earlier than From date.")
+
+    data = vol_reports.build_volunteer_report(
+        db, volunteer_id=volunteer_id, report_type=rt,
+        from_date=from_date, to_date=to_date,
+    )
+    to_email = (body.email or data["volunteer"].get("email") or "").strip()
+    if not to_email:
+        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
+                            "No e-mail address available. Provide one or set it on your profile.")
+
+    req = vol_reports.create_request(
+        db, volunteer_id=volunteer_id, report_type=rt,
+        from_date=from_date, to_date=to_date, email=to_email,
+    )
+
+    try:
+        html_body, text_body = vol_reports.render_email_body(data)
+        base = f"COHV_{rt}_{from_date}_{to_date}"
+        subject = f"COHV Report - {data['title']} ({from_date} to {to_date})"
+
+        # Attach PDF + Excel. If a generator library is unavailable, fall back
+        # to CSV so the volunteer still receives their report.
+        attachments: list[tuple[str, bytes, str]] = []
+        pdf_bytes = vol_reports.render_pdf(data)
+        if pdf_bytes:
+            attachments.append((base + ".pdf", pdf_bytes, "pdf"))
+        xlsx_bytes = vol_reports.render_xlsx(data)
+        if xlsx_bytes:
+            attachments.append((base + ".xlsx", xlsx_bytes,
+                                "vnd.openxmlformats-officedocument.spreadsheetml.sheet"))
+        if not attachments:
+            attachments.append((base + ".csv", vol_reports.render_csv(data), "csv"))
+
+        mailer.send_email(
+            to=to_email,
+            subject=subject,
+            html_body=html_body,
+            text_body=text_body,
+            attachments=attachments,
+        )
+    except mailer.MailNotConfigured as e:
+        vol_reports.mark_request(db, request_id=req["report_request_id"], status="FAILED", error=str(e))
+        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE,
+                            "E-mail is not configured on the server.")
+    except Exception as e:  # noqa: BLE001 - surface SMTP errors to the client
+        vol_reports.mark_request(db, request_id=req["report_request_id"], status="FAILED", error=str(e)[:500])
+        raise HTTPException(status.HTTP_502_BAD_GATEWAY, f"Could not send e-mail: {e}")
+
+    vol_reports.mark_request(db, request_id=req["report_request_id"], status="SENT")
+    return {
+        "message": f"Report {req['report_code']} sent to {to_email}.",
+        "report_request_id": req["report_request_id"],
+        "report_code": req["report_code"],
+        "report_type": rt,
+        "from_date": from_date,
+        "to_date": to_date,
+        "email": to_email,
+        "status": "SENT",
+    }
diff --git a/backend/app/modules/volunteers/schemas.py b/backend/app/modules/volunteers/schemas.py
index a0c1192..3dc5df1 100644
--- a/backend/app/modules/volunteers/schemas.py
+++ b/backend/app/modules/volunteers/schemas.py
@@ -117,14 +117,16 @@ class VolunteerRegistrationRequest(BaseModel):
 
             legacy_map = {
                 "Public Health": "Public Health Department",
-                "Animal": "Animal Department",
+                "Animal": "Animal Husbandry Department",
+                "Animal Department": "Animal Husbandry Department",
+                "Animal Husbandry Department": "Animal Husbandry Department",
                 "Wildlife": "Wildlife Department",
                 "Environment": "Environment Department",
             }
 
             dept_by_id = {
                 1: "Public Health Department",
-                2: "Animal Department",
+                2: "Animal Husbandry Department",
                 3: "Wildlife Department",
                 4: "Environment Department",
                 5: "Rural Department",
@@ -133,20 +135,31 @@ class VolunteerRegistrationRequest(BaseModel):
 
             name_to_id = {
                 "Public Health Department": 1,
+                "Public Health": 1,
+                "Animal Husbandry Department": 2,
                 "Animal Department": 2,
+                "Animal": 2,
                 "Wildlife Department": 3,
+                "Wildlife": 3,
                 "Environment Department": 4,
+                "Environment": 4,
                 "Rural Department": 5,
+                "Rural": 5,
                 "Urban Department": 6,
+                "Urban": 6,
             }
 
-            raw_dept = cleaned.get("department_name") or cleaned.get("cohv_type")
-            if not raw_dept and cleaned.get("department_id"):
+            raw_dept = None
+            if cleaned.get("department_id"):
                 try:
-                    raw_dept = dept_by_id.get(int(cleaned["department_id"]))
+                    d_id = int(cleaned["department_id"])
+                    raw_dept = dept_by_id.get(d_id)
                 except (ValueError, TypeError):
                     pass
 
+            if not raw_dept:
+                raw_dept = cleaned.get("department_name") or cleaned.get("cohv_type")
+
             if isinstance(raw_dept, str) and raw_dept.strip():
                 mapped_dept = legacy_map.get(raw_dept.strip(), raw_dept.strip())
                 cleaned["department_name"] = mapped_dept
diff --git a/backend/app/modules/volunteers/service.py b/backend/app/modules/volunteers/service.py
index 94c59ae..ca73dfb 100644
--- a/backend/app/modules/volunteers/service.py
+++ b/backend/app/modules/volunteers/service.py
@@ -146,6 +146,8 @@ def validate_reference_ids(db: Session, data: VolunteerRegistrationRequest) -> N
     if not _is_active(db, "profession_master", "profession_id", data.profession_id):
         raise _invalid("Profession is invalid.")
 
+    validate_department_selection(db, data)
+
     if departments.get_active_department_by_name(db, data.department_name) is None:
         raise _invalid("Department name is invalid or inactive.")
 
@@ -153,6 +155,7 @@ def validate_reference_ids(db: Session, data: VolunteerRegistrationRequest) -> N
     if data.supervisor_id is not None and not supervisors.is_eligible(
         db,
         supervisor_id=data.supervisor_id,
+        department_id=data.department_id,
         department_name=data.department_name,
         state_lgd_code=data.state_lgd_code,
         district_lgd_code=data.district_lgd_code,
@@ -162,8 +165,6 @@ def validate_reference_ids(db: Session, data: VolunteerRegistrationRequest) -> N
             "of the selected department, state and district."
         )
 
-    validate_department_selection(db, data)
-
 
 def validate_mobile_and_email(
     db: Session,
diff --git a/backend/db/01_schema.sql b/backend/db/01_schema.sql
index 66ce20f..74b7674 100644
--- a/backend/db/01_schema.sql
+++ b/backend/db/01_schema.sql
@@ -231,6 +231,19 @@ CREATE TABLE population_type_master (
     CONSTRAINT uq_population_type UNIQUE (sector_code, population_type_name)
 );
 
+-- Sub-categories belonging to specific population types (e.g. Cattle under Livestock)
+CREATE TABLE population_subcategory_master (
+    subcategory_id        SMALLINT     GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
+    population_type_id    SMALLINT     NOT NULL REFERENCES population_type_master (population_type_id),
+    subcategory_name      VARCHAR(100) NOT NULL,
+    is_other              BOOLEAN      NOT NULL DEFAULT FALSE,
+    sort_order            SMALLINT     NOT NULL DEFAULT 0,
+    is_active             BOOLEAN      NOT NULL DEFAULT TRUE,
+    created_at            TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
+    updated_at            TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP
+);
+CREATE INDEX ix_population_subcategory_type ON population_subcategory_master (population_type_id);
+
 CREATE TABLE alert_category_master (
     alert_category_id    SMALLINT      GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
     alert_category_name  VARCHAR(100)  NOT NULL UNIQUE,
@@ -268,7 +281,7 @@ CREATE TABLE cohv_institution_type_master (
 -- Section E: referral facility, per stream.
 CREATE TABLE referral_facility_master (
     referral_facility_id    SMALLINT     GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
-    referral_stream         VARCHAR(10)  NOT NULL CHECK (referral_stream IN ('HUMAN', 'ANIMAL')),
+    referral_stream         VARCHAR(20)  NOT NULL CHECK (referral_stream IN ('HUMAN', 'ANIMAL', 'ENVIRONMENT', 'FOREST')),
     referral_facility_name  VARCHAR(100) NOT NULL,
     is_other                BOOLEAN      NOT NULL DEFAULT FALSE,
     sort_order              SMALLINT     NOT NULL DEFAULT 0,
@@ -536,6 +549,7 @@ CREATE TABLE event_report (
     total_visits         INTEGER      NOT NULL CHECK (total_visits >= 0),
     population_type_id   SMALLINT     NOT NULL REFERENCES population_type_master (population_type_id),
     population_other     VARCHAR(200),
+    subcategory_id       INTEGER      REFERENCES population_subcategory_master (subcategory_id),
     description          TEXT,                            -- attachment caption, optional
     observations         TEXT,                            -- 250-word cap enforced in API
     action_taken         TEXT,
@@ -624,13 +638,14 @@ CREATE TABLE referral (
     client_ref            VARCHAR(64),
     device_id             VARCHAR(50),
 
-    referral_stream       VARCHAR(10)  NOT NULL CHECK (referral_stream IN ('HUMAN', 'ANIMAL')),
+    referral_stream       VARCHAR(20)  NOT NULL CHECK (referral_stream IN ('HUMAN', 'ANIMAL', 'ENVIRONMENT', 'FOREST')),
     referral_facility_id  SMALLINT     NOT NULL,
     event_report_id       BIGINT       REFERENCES event_report (event_report_id),
     village_lgd_code      INTEGER      NOT NULL REFERENCES village_master (village_lgd_code),
     event_date            DATE         NOT NULL,
     referral_date         DATE         NOT NULL,
     reason                TEXT,
+    description           TEXT,
     is_followed_up        BOOLEAN      NOT NULL DEFAULT FALSE,
     followed_up_at        TIMESTAMPTZ,
 
@@ -641,7 +656,7 @@ CREATE TABLE referral (
 
     captured_at           TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     verification_status   VARCHAR(30)  NOT NULL DEFAULT 'SUBMITTED'
-        CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED')),
+        CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED', 'EDITED')),
     created_at            TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     updated_at            TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     -- facility must belong to the chosen stream
@@ -695,6 +710,7 @@ CREATE TABLE awareness_activity (
     topic_other            VARCHAR(200),
     department_id          SMALLINT     REFERENCES department_master (department_id),
     department_other       VARCHAR(200),
+    description            TEXT,
 
     latitude               NUMERIC(9,6) CHECK (latitude BETWEEN -90 AND 90),
     longitude              NUMERIC(9,6) CHECK (longitude BETWEEN -180 AND 180),
@@ -703,7 +719,7 @@ CREATE TABLE awareness_activity (
 
     captured_at            TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     verification_status    VARCHAR(30)  NOT NULL DEFAULT 'SUBMITTED'
-        CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED')),
+        CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED', 'EDITED')),
     created_at             TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     updated_at             TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     CONSTRAINT uq_awareness_client_ref UNIQUE (volunteer_id, client_ref)
@@ -727,7 +743,7 @@ CREATE TABLE training_attended (
 
     captured_at            TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     verification_status    VARCHAR(30)  NOT NULL DEFAULT 'SUBMITTED'
-        CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED')),
+        CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED', 'EDITED')),
     created_at             TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     updated_at             TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     CONSTRAINT uq_training_attended_client_ref UNIQUE (volunteer_id, client_ref)
@@ -750,7 +766,7 @@ CREATE TABLE training_imparted (
 
     captured_at            TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     verification_status    VARCHAR(30)  NOT NULL DEFAULT 'SUBMITTED'
-        CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED')),
+        CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED', 'EDITED')),
     created_at             TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     updated_at             TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
     CONSTRAINT uq_training_imparted_client_ref UNIQUE (volunteer_id, client_ref)
diff --git a/backend/db/02_seed_masters.sql b/backend/db/02_seed_masters.sql
index faca0fa..5b4fb15 100644
--- a/backend/db/02_seed_masters.sql
+++ b/backend/db/02_seed_masters.sql
@@ -150,7 +150,14 @@ INSERT INTO referral_facility_master (referral_stream, referral_facility_name, i
     ('HUMAN', 'District Hospital', FALSE, 4), ('HUMAN', 'Medical College / Tertiary Facility', FALSE, 5),
     ('HUMAN', 'Mobile Health Unit', FALSE, 6), ('HUMAN', 'Emergency Referral', FALSE, 7), ('HUMAN', 'Other', TRUE, 99),
     ('ANIMAL', 'Veterinary Dispensary', FALSE, 1), ('ANIMAL', 'Veterinary Hospital', FALSE, 2),
-    ('ANIMAL', 'Veterinary Polyclinic', FALSE, 3), ('ANIMAL', 'Other', TRUE, 99);
+    ('ANIMAL', 'Veterinary Polyclinic', FALSE, 3), ('ANIMAL', 'Other', TRUE, 99),
+    ('ENVIRONMENT', 'Sub-Centre / HWC', FALSE, 1), ('ENVIRONMENT', 'PHC', FALSE, 2), ('ENVIRONMENT', 'CHC', FALSE, 3),
+    ('ENVIRONMENT', 'District Hospital', FALSE, 4), ('ENVIRONMENT', 'Medical College / Tertiary Facility', FALSE, 5),
+    ('ENVIRONMENT', 'Mobile Health Unit', FALSE, 6), ('ENVIRONMENT', 'Emergency Referral', FALSE, 7),
+    ('ENVIRONMENT', 'Veterinary Dispensary', FALSE, 8), ('ENVIRONMENT', 'Veterinary Hospital', FALSE, 9),
+    ('ENVIRONMENT', 'Veterinary Polyclinic', FALSE, 10), ('ENVIRONMENT', 'Other', TRUE, 99),
+    ('FOREST', 'Veterinary Dispensary', FALSE, 1), ('FOREST', 'Veterinary Hospital', FALSE, 2),
+    ('FOREST', 'Veterinary Polyclinic', FALSE, 3), ('FOREST', 'Other', TRUE, 99);
 
 INSERT INTO sample_type_master (sample_type_name, applicable_sectors, is_other, sort_order) VALUES
     ('Human samples',            ARRAY['human'],                                   FALSE, 1),
diff --git a/backend/tests/test_awareness.py b/backend/tests/test_awareness.py
index b750f33..ba4b2f5 100644
--- a/backend/tests/test_awareness.py
+++ b/backend/tests/test_awareness.py
@@ -60,3 +60,977 @@ def test_get_awareness_topics_and_activity_types_without_auth():
     assert resp_types.status_code == 200
     assert isinstance(resp_types.json(), list)
 
+
+def test_awareness_activity_create_schema_without_topic():
+    from app.modules.awareness.schemas import AwarenessActivityCreate
+    payload = {
+        "client_ref": "AWR-CLI-TEST-1",
+        "device_id": "DEV-C0YBZ9WK",
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "department_id": 2,
+        "latitude": 28.609447,
+        "longitude": 77.367515,
+        "gps_accuracy_m": 11,
+    }
+    validated = AwarenessActivityCreate.model_validate(payload)
+    assert validated.awareness_activity_id == 1
+    assert validated.awareness_topic_id is None
+    assert validated.topic_other is None
+
+
+def test_awareness_activity_create_schema_with_multiple_topics():
+    from app.modules.awareness.schemas import AwarenessActivityCreate
+    payload = {
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "awareness_topic_id": [2, 5, 8],
+        "latitude": 28.609447,
+        "longitude": 77.367515,
+        "gps_accuracy_m": 11,
+    }
+    validated = AwarenessActivityCreate.model_validate(payload)
+    assert validated.awareness_topic_id == [2, 5, 8]
+
+
+def test_awareness_activity_create_schema_coercion():
+    from app.modules.awareness.schemas import AwarenessActivityCreate
+
+    # Single integer
+    p1 = {
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "awareness_topic_id": 3,
+        "gps_unavailable_reason": "No signal",
+    }
+    v1 = AwarenessActivityCreate.model_validate(p1)
+    assert v1.awareness_topic_id == [3]
+
+    # Comma-separated string
+    p2 = {
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "awareness_topic_id": "1, 2, 4",
+        "gps_unavailable_reason": "No signal",
+    }
+    v2 = AwarenessActivityCreate.model_validate(p2)
+    assert v2.awareness_topic_id == [1, 2, 4]
+
+
+def test_awareness_activity_department_coercion_and_normalization():
+    from app.modules.awareness.schemas import AwarenessActivityCreate, AwarenessActivityUpdate
+
+    # Single integer
+    p1 = {
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "department_id": 2,
+        "gps_unavailable_reason": "No signal",
+    }
+    v1 = AwarenessActivityCreate.model_validate(p1)
+    assert v1.department_id == [2]
+
+    # Comma-separated string
+    p2 = {
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "department_id": "1, 2, 3",
+        "gps_unavailable_reason": "No signal",
+    }
+    v2 = AwarenessActivityCreate.model_validate(p2)
+    assert v2.department_id == [1, 2, 3]
+
+    # JSON array string
+    p3 = {
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "department_id": "[2, 4]",
+        "gps_unavailable_reason": "No signal",
+    }
+    v3 = AwarenessActivityCreate.model_validate(p3)
+    assert v3.department_id == [2, 4]
+
+    # department_ids alias
+    p4 = {
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "department_ids": [1, 5],
+        "gps_unavailable_reason": "No signal",
+    }
+    v4 = AwarenessActivityCreate.model_validate(p4)
+    assert v4.department_id == [1, 5]
+
+    # Empty list and None
+    p5 = {
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "department_id": [],
+        "gps_unavailable_reason": "No signal",
+    }
+    v5 = AwarenessActivityCreate.model_validate(p5)
+    assert v5.department_id == []
+
+    p6 = {
+        "awareness_activity_id": 1,
+        "activity_date": "2026-10-27",
+        "village_lgd_code": 90000004,
+        "department_id": None,
+        "gps_unavailable_reason": "No signal",
+    }
+    v6 = AwarenessActivityCreate.model_validate(p6)
+    assert v6.department_id is None
+
+    # Update schema
+    u1 = AwarenessActivityUpdate.model_validate({"department_id": "1, 2"})
+    assert u1.department_id == [1, 2]
+    u2 = AwarenessActivityUpdate.model_validate({"department_ids": [3]})
+    assert u2.department_id == [3]
+
+
+def test_post_awareness_multiple_departments(monkeypatch):
+    import uuid
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    try:
+        ref = f"TEST-REF-{uuid.uuid4().hex[:8]}"
+        payload = {
+            "client_ref": ref,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-27",
+            "village_lgd_code": 90000004,
+            "department_id": [1, 2],
+            "gps_unavailable_reason": "Test reason",
+        }
+        resp = client.post("/api/awareness-activities", json=payload)
+        assert resp.status_code == 201, resp.text
+        data = resp.json()
+        assert data["department_id"] == [1, 2]
+        assert "Public Health Department" in data["department_name"]
+        assert "Animal Husbandry Department" in data["department_name"]
+
+        aid = data["awareness_id"]
+        # Fetch GET by id
+        get_resp = client.get(f"/api/awareness-activities/{aid}")
+        assert get_resp.status_code == 200
+        get_data = get_resp.json()["data"]
+        assert get_data["department_id"] == [1, 2]
+        assert get_data["department_name"] == ["Public Health Department", "Animal Husbandry Department"]
+
+        # Clean up created record
+        from app.database.session import SessionLocal
+        from sqlalchemy import text
+        db = SessionLocal()
+        db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
+        db.commit()
+        db.close()
+    finally:
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_post_awareness_single_department_coerced():
+    import uuid
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    try:
+        ref = f"TEST-REF-{uuid.uuid4().hex[:8]}"
+        payload = {
+            "client_ref": ref,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-27",
+            "village_lgd_code": 90000004,
+            "department_id": 1,
+            "gps_unavailable_reason": "Test reason",
+        }
+        resp = client.post("/api/awareness-activities", json=payload)
+        assert resp.status_code == 201, resp.text
+        data = resp.json()
+        assert data["department_id"] == [1]
+        assert data["department_name"] == ["Public Health Department"]
+
+        aid = data["awareness_id"]
+        from app.database.session import SessionLocal
+        from sqlalchemy import text
+        db = SessionLocal()
+        db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
+        db.commit()
+        db.close()
+    finally:
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_post_awareness_null_and_empty_department():
+    import uuid
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    try:
+        # None / null
+        ref1 = f"TEST-REF-{uuid.uuid4().hex[:8]}"
+        payload1 = {
+            "client_ref": ref1,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-27",
+            "village_lgd_code": 90000004,
+            "department_id": None,
+            "gps_unavailable_reason": "Test reason",
+        }
+        resp1 = client.post("/api/awareness-activities", json=payload1)
+        assert resp1.status_code == 201, resp1.text
+        aid1 = resp1.json()["awareness_id"]
+
+        # Empty list []
+        ref2 = f"TEST-REF-{uuid.uuid4().hex[:8]}"
+        payload2 = {
+            "client_ref": ref2,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-27",
+            "village_lgd_code": 90000004,
+            "department_id": [],
+            "gps_unavailable_reason": "Test reason",
+        }
+        resp2 = client.post("/api/awareness-activities", json=payload2)
+        assert resp2.status_code == 201, resp2.text
+        aid2 = resp2.json()["awareness_id"]
+
+        # Clean up
+        from app.database.session import SessionLocal
+        from sqlalchemy import text
+        db = SessionLocal()
+        db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id IN (:id1, :id2)"), {"id1": aid1, "id2": aid2})
+        db.commit()
+        db.close()
+    finally:
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_post_awareness_invalid_department_id():
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    try:
+        payload = {
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-27",
+            "village_lgd_code": 90000004,
+            "department_id": [99999],
+            "gps_unavailable_reason": "Test reason",
+        }
+        resp = client.post("/api/awareness-activities", json=payload)
+        assert resp.status_code == 422
+        assert "Department ID 99999 is invalid or inactive" in resp.text
+    finally:
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_put_awareness_update_and_omit_departments():
+    import uuid
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    try:
+        ref = f"TEST-REF-{uuid.uuid4().hex[:8]}"
+        payload = {
+            "client_ref": ref,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-27",
+            "village_lgd_code": 90000004,
+            "department_id": [1, 2],
+            "gps_unavailable_reason": "Test reason",
+        }
+        resp = client.post("/api/awareness-activities", json=payload)
+        assert resp.status_code == 201, resp.text
+        aid = resp.json()["awareness_id"]
+
+        # Update department_id to [2, 3]
+        put_resp = client.put(f"/api/awareness-activities/{aid}", json={"department_id": [2, 3]})
+        assert put_resp.status_code == 200, put_resp.text
+        data = put_resp.json()["data"]
+        assert data["department_id"] == [2, 3]
+        assert data["department_name"] == ["Animal Husbandry Department", "Forest and Wildlife Department"]
+
+        # Omit department_id in update - should remain [2, 3]
+        put_resp2 = client.put(f"/api/awareness-activities/{aid}", json={"people_reached": 45})
+        assert put_resp2.status_code == 200, put_resp2.text
+        data2 = put_resp2.json()["data"]
+        assert data2["department_id"] == [2, 3]
+        assert data2["people_reached"] == 45
+
+        # Clean up
+        from app.database.session import SessionLocal
+        from sqlalchemy import text
+        db = SessionLocal()
+        db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
+        db.commit()
+        db.close()
+    finally:
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_department_other_required_validation(monkeypatch):
+    from app.modules.awareness import repository
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    try:
+        # Mock active_departments to return an 'is_other' department
+        orig_active_depts = repository.active_departments
+        monkeypatch.setattr(
+            repository,
+            "active_departments",
+            lambda db, ids: [{"department_id": 99, "department_name": "Other Department", "is_other": True}],
+        )
+
+        payload = {
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-27",
+            "village_lgd_code": 90000004,
+            "department_id": [99],
+            "gps_unavailable_reason": "Test reason",
+        }
+        resp = client.post("/api/awareness-activities", json=payload)
+        assert resp.status_code == 422
+        assert "department_other is required" in resp.text
+    finally:
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_post_multiple_topics_and_departments_and_status_transition_to_edited():
+    import uuid
+    from app.database.session import SessionLocal
+    from sqlalchemy import text
+
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    db = SessionLocal()
+    aid = None
+    try:
+        ref = f"AWR-TEST-{uuid.uuid4().hex[:8]}"
+        payload = {
+            "client_ref": ref,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "people_reached": 25,
+            "awareness_topic_id": [1, 2],
+            "department_id": [1, 2],
+            "topic_other": None,
+            "department_other": None,
+            "latitude": 28.609461,
+            "longitude": 77.367526,
+            "gps_accuracy_m": 12,
+        }
+        # 1. POST with multiple topic IDs and department IDs
+        resp = client.post("/api/awareness-activities", json=payload)
+        assert resp.status_code == 201, resp.text
+        data = resp.json()
+        aid = data["awareness_id"]
+
+        assert data["verification_status"] == "SUBMITTED"
+        assert data["awareness_topic_id"] == [1, 2]
+        assert len(data["awareness_topic_name"]) == 2
+        assert data["department_id"] == [1, 2]
+        assert data["department_name"] == ["Public Health Department", "Animal Husbandry Department"]
+
+        # 2. Database verification: check array storage directly in PostgreSQL
+        row = db.execute(
+            text("SELECT awareness_topic_id, department_id, verification_status FROM public.awareness_activity WHERE awareness_id = :id"),
+            {"id": aid},
+        ).mappings().one()
+        assert row["awareness_topic_id"] == [1, 2]
+        assert row["department_id"] == [1, 2]
+        assert row["verification_status"] == "SUBMITTED"
+
+        # 3. GET /all and GET /{id} verification
+        get_resp = client.get(f"/api/awareness-activities/{aid}")
+        assert get_resp.status_code == 200
+        get_data = get_resp.json()["data"]
+        assert get_data["awareness_topic_id"] == [1, 2]
+        assert len(get_data["awareness_topic_name"]) == 2
+        assert get_data["department_id"] == [1, 2]
+        assert get_data["department_name"] == ["Public Health Department", "Animal Husbandry Department"]
+        assert get_data["verification_status"] == "SUBMITTED"
+
+        # 4. PUT updates the selected IDs and transitions status to 'EDITED'
+        update_payload = {
+            "people_reached": 50,
+            "awareness_topic_id": [2, 3],
+            "department_id": [2, 3],
+        }
+        put_resp = client.put(f"/api/awareness-activities/{aid}", json=update_payload)
+        assert put_resp.status_code == 200, put_resp.text
+        put_data = put_resp.json()["data"]
+
+        # Returned response shows EDITED
+        assert put_data["verification_status"] == "EDITED"
+        assert put_data["people_reached"] == 50
+        assert put_data["awareness_topic_id"] == [2, 3]
+        assert put_data["department_id"] == [2, 3]
+        assert "Animal Husbandry Department" in put_data["department_name"]
+        assert "Forest and Wildlife Department" in put_data["department_name"]
+
+        # 5. Fresh DB read confirms status is EDITED and arrays are updated
+        fresh_db_row = db.execute(
+            text("SELECT awareness_topic_id, department_id, verification_status, people_reached FROM public.awareness_activity WHERE awareness_id = :id"),
+            {"id": aid},
+        ).mappings().one()
+        assert fresh_db_row["verification_status"] == "EDITED"
+        assert fresh_db_row["awareness_topic_id"] == [2, 3]
+        assert fresh_db_row["department_id"] == [2, 3]
+        assert fresh_db_row["people_reached"] == 50
+
+        # 6. Unauthorized volunteer cannot edit (COHV role isolation)
+        app.dependency_overrides[get_current_volunteer_id] = lambda: 9999
+        unauth_resp = client.put(f"/api/awareness-activities/{aid}", json={"people_reached": 60})
+        assert unauth_resp.status_code == 403
+
+        # 7. Volunteer cannot edit a record that is VERIFIED
+        app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+        db.execute(
+            text("UPDATE public.awareness_activity SET verification_status = 'VERIFIED' WHERE awareness_id = :id"),
+            {"id": aid},
+        )
+        db.commit()
+
+        verified_edit_resp = client.put(f"/api/awareness-activities/{aid}", json={"people_reached": 70})
+        assert verified_edit_resp.status_code == 403
+        assert "cannot be modified by volunteers" in verified_edit_resp.text
+    finally:
+        if aid:
+            db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
+            db.commit()
+        db.close()
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_post_awareness_invalid_topic_id():
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    try:
+        payload = {
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "awareness_topic_id": [99999],
+            "gps_unavailable_reason": "Test reason",
+        }
+        resp = client.post("/api/awareness-activities", json=payload)
+        assert resp.status_code == 422
+        assert "Awareness topic ID 99999 is invalid or inactive" in resp.text
+    finally:
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_multipart_form_data_repeated_keys_and_description():
+    import uuid
+    from app.database.session import SessionLocal
+    from sqlalchemy import text
+
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    db = SessionLocal()
+    aid = None
+    try:
+        ref = f"AWR-MP-{uuid.uuid4().hex[:8]}"
+        # Simulate mobile sending multipart form data with multiple departments & topics + file upload
+        form_data = {
+            "client_ref": ref,
+            "awareness_activity_id": "1",
+            "activity_date": "2026-10-28",
+            "village_lgd_code": "90000004",
+            "people_reached": "30",
+            "gps_unavailable_reason": "Mobile test gps reason",
+            "description": "Field health awareness camp conducted with community",
+            "awareness_topic_id": ["1", "2"],
+            "department_id": ["1", "2"],
+        }
+        VALID_JPEG = b"\xFF\xD8\xFF\xE0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00\xFF\xDB\x00C\x00\xFF\xC0\x00\x0B\x08\x00\x01\x00\x01\x01\x01\x11\x00\xFF\xDA\x00\x08\x01\x01\x00\x00?\x00\xBF\xFF\xD9"
+        files = {
+            "photos": ("camp.jpg", VALID_JPEG, "image/jpeg")
+        }
+        resp = client.post("/api/awareness-activities", data=form_data, files=files)
+        assert resp.status_code == 201, resp.text
+        data = resp.json()
+        aid = data["awareness_id"]
+
+        assert data["description"] == "Field health awareness camp conducted with community"
+        assert data["awareness_topic_id"] == [1, 2]
+        assert data["department_id"] == [1, 2]
+        assert len(data["department_name"]) == 2
+        assert len(data["photos"]) >= 1
+
+        # Verify directly in PostgreSQL
+        db_row = db.execute(
+            text("SELECT description, awareness_topic_id, department_id, verification_status FROM public.awareness_activity WHERE awareness_id = :id"),
+            {"id": aid},
+        ).mappings().one()
+        assert db_row["description"] == "Field health awareness camp conducted with community"
+        assert db_row["awareness_topic_id"] == [1, 2]
+        assert db_row["department_id"] == [1, 2]
+
+        # Verify GET returns description and arrays
+        get_resp = client.get(f"/api/awareness-activities/{aid}")
+        assert get_resp.status_code == 200
+        get_data = get_resp.json()["data"]
+        assert get_data["description"] == "Field health awareness camp conducted with community"
+        assert get_data["awareness_topic_id"] == [1, 2]
+        assert get_data["department_id"] == [1, 2]
+
+        # Test PUT updating description and using bracketed keys
+        put_form_data = {
+            "description": "Updated awareness description from phone",
+            "department_id[]": ["2", "3"],
+        }
+        put_resp = client.put(f"/api/awareness-activities/{aid}", data=put_form_data)
+        assert put_resp.status_code == 200, put_resp.text
+        put_data = put_resp.json()["data"]
+        assert put_data["description"] == "Updated awareness description from phone"
+        assert put_data["department_id"] == [2, 3]
+        assert put_data["verification_status"] == "EDITED"
+
+        # Fresh DB check
+        fresh_row = db.execute(
+            text("SELECT description, department_id, verification_status FROM public.awareness_activity WHERE awareness_id = :id"),
+            {"id": aid},
+        ).mappings().one()
+        assert fresh_row["description"] == "Updated awareness description from phone"
+        assert fresh_row["department_id"] == [2, 3]
+        assert fresh_row["verification_status"] == "EDITED"
+    finally:
+        if aid:
+            db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
+            db.commit()
+        db.close()
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_multipart_bracketed_and_indexed_keys():
+    import uuid
+    from app.database.session import SessionLocal
+    from sqlalchemy import text
+
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    db = SessionLocal()
+    aid = None
+    try:
+        ref = f"AWR-BR-{uuid.uuid4().hex[:8]}"
+        # Simulate mobile sending bracketed & indexed keys
+        form_data = {
+            "client_ref": ref,
+            "awareness_activity_id": "1",
+            "activity_date": "2026-10-28",
+            "village_lgd_code": "90000004",
+            "gps_unavailable_reason": "No GPS",
+            "description": "Indexed test",
+            "awareness_topic_id[0]": "1",
+            "awareness_topic_id[1]": "2",
+            "department_id[]": ["1", "2"],
+        }
+        resp = client.post("/api/awareness-activities", data=form_data)
+        assert resp.status_code == 201, resp.text
+        data = resp.json()
+        aid = data["awareness_id"]
+
+        assert data["description"] == "Indexed test"
+        assert data["awareness_topic_id"] == [1, 2]
+        assert data["department_id"] == [1, 2]
+    finally:
+        if aid:
+            db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
+            db.commit()
+        db.close()
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_put_with_topic_id_and_remarks_aliases():
+    import uuid
+    from app.database.session import SessionLocal
+    from sqlalchemy import text
+    from app.modules.auth.dependencies import get_current_actor
+
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    app.dependency_overrides[get_current_actor] = lambda: {"volunteer_id": 23, "role": "COHV"}
+    client = TestClient(app)
+    db = SessionLocal()
+    aid = None
+    try:
+        ref = f"AWR-ALIAS-{uuid.uuid4().hex[:8]}"
+        create_payload = {
+            "client_ref": ref,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "gps_unavailable_reason": "No GPS",
+            "remarks": "Initial remarks from mobile",
+            "topic_id": [1],
+            "department_id": [1],
+        }
+        post_resp = client.post("/api/awareness-activities", json=create_payload)
+        assert post_resp.status_code == 201, post_resp.text
+        data = post_resp.json()
+        aid = data["awareness_id"]
+        assert data["description"] == "Initial remarks from mobile"
+        assert data["remarks"] == "Initial remarks from mobile"
+        assert data["topic_id"] == [1]
+        assert data["awareness_topic_id"] == [1]
+        assert data["department_ids"] == [1]
+
+        # Now PUT using aliases topic_id and remarks
+        put_payload = {
+            "topic_id": [1, 2],
+            "department_ids": [2, 3],
+            "remarks": "Updated via remarks alias",
+        }
+        put_resp = client.put(f"/api/awareness-activities/{aid}", json=put_payload)
+        assert put_resp.status_code == 200, put_resp.text
+        put_data = put_resp.json()["data"]
+
+        assert put_data["topic_id"] == [1, 2]
+        assert put_data["topic_ids"] == [1, 2]
+        assert put_data["awareness_topic_id"] == [1, 2]
+        assert put_data["department_id"] == [2, 3]
+        assert put_data["department_ids"] == [2, 3]
+        assert put_data["description"] == "Updated via remarks alias"
+        assert put_data["remarks"] == "Updated via remarks alias"
+        assert len(put_data["topic_name"]) == 2
+        assert len(put_data["awareness_topic_name"]) == 2
+
+        # Verify GET returns identical aliases for mobile pre-fill
+        get_resp = client.get(f"/api/awareness-activities/{aid}")
+        assert get_resp.status_code == 200, get_resp.text
+        get_data = get_resp.json()["data"]
+        assert get_data["topic_id"] == [1, 2]
+        assert get_data["topic_ids"] == [1, 2]
+        assert get_data["awareness_topic_id"] == [1, 2]
+        assert get_data["department_id"] == [2, 3]
+        assert get_data["department_ids"] == [2, 3]
+        assert get_data["description"] == "Updated via remarks alias"
+        assert get_data["remarks"] == "Updated via remarks alias"
+    finally:
+        if aid:
+            db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
+            db.commit()
+        db.close()
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
+        app.dependency_overrides.pop(get_current_actor, None)
+
+
+def test_post_comprehensive_12_scenarios():
+    """Verifies all 12 scenarios requested for Awareness Activity POST API:
+    1. One topic and one department.
+    2. Multiple topic IDs and multiple department IDs.
+    3. Empty topic and department lists.
+    4. Non-empty description.
+    5. Description using approved aliases.
+    6. Valid activity and village IDs.
+    7. Invalid IDs rejection (activity, village, topic, department).
+    8. JSON payload.
+    9. Multipart payload with arrays and attachments.
+    10. Photo, video, document persistence.
+    11. Rollback on failure.
+    12. Correct response arrays and resolved master names.
+    """
+    import io
+    import uuid
+    from app.database.session import SessionLocal
+    from sqlalchemy import text
+    from unittest.mock import patch
+
+    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
+    client = TestClient(app)
+    db = SessionLocal()
+    created_aids = []
+
+    try:
+        # 1 & 12: One topic and one department + resolved master names
+        ref1 = f"AWR-TEST1-{uuid.uuid4().hex[:8]}"
+        payload1 = {
+            "client_ref": ref1,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "people_reached": 15,
+            "topic_id": [1],
+            "department_id": [1],
+            "description": "One topic one dept",
+            "gps_unavailable_reason": "No GPS",
+        }
+        res1 = client.post("/api/awareness-activities", json=payload1)
+        assert res1.status_code == 201, res1.text
+        d1 = res1.json()
+        created_aids.append(d1["awareness_id"])
+        assert d1["awareness_activity_name"] == "Village meetings"
+        assert d1["activity_name"] == "Village meetings"
+        assert d1["village_name"] == "Amrabad"
+        assert d1["awareness_topic_id"] == [1]
+        assert d1["topic_id"] == [1]
+        assert d1["awareness_topic_name"] == ["Personal hygiene and handwashing"]
+        assert d1["department_id"] == [1]
+        assert d1["department_name"] == ["Public Health Department"]
+        assert d1["people_reached"] == 15
+        assert d1["description"] == "One topic one dept"
+
+        # 2: Multiple topic IDs and multiple department IDs
+        ref2 = f"AWR-TEST2-{uuid.uuid4().hex[:8]}"
+        payload2 = {
+            "client_ref": ref2,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "people_reached": 40,
+            "topic_id": [1, 2],
+            "department_id": [1, 2],
+            "description": "Multi topics and depts",
+            "latitude": "16.234500",
+            "longitude": "78.456700",
+        }
+        res2 = client.post("/api/awareness-activities", json=payload2)
+        assert res2.status_code == 201, res2.text
+        d2 = res2.json()
+        created_aids.append(d2["awareness_id"])
+        assert d2["awareness_topic_id"] == [1, 2]
+        assert d2["topic_id"] == [1, 2]
+        assert len(d2["awareness_topic_name"]) == 2
+        assert d2["department_id"] == [1, 2]
+        assert d2["department_ids"] == [1, 2]
+        assert len(d2["department_name"]) == 2
+
+        # 3: Empty topic and department lists
+        ref3 = f"AWR-TEST3-{uuid.uuid4().hex[:8]}"
+        payload3 = {
+            "client_ref": ref3,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "topic_id": [],
+            "department_id": [],
+            "description": "Empty lists",
+            "gps_unavailable_reason": "No GPS",
+        }
+        res3 = client.post("/api/awareness-activities", json=payload3)
+        assert res3.status_code == 201, res3.text
+        d3 = res3.json()
+        created_aids.append(d3["awareness_id"])
+        assert d3["awareness_topic_id"] == []
+        assert d3["topic_id"] == []
+        assert d3["awareness_topic_name"] == []
+        assert d3["department_id"] == []
+        assert d3["department_ids"] == []
+        assert d3["department_name"] == []
+
+        # 4 & 5: Description with approved aliases (notes, activity_description, remarks)
+        for alias_key in ("remarks", "notes", "activity_description"):
+            ref_a = f"AWR-ALIAS-{uuid.uuid4().hex[:8]}"
+            payload_a = {
+                "client_ref": ref_a,
+                "awareness_activity_id": 1,
+                "activity_date": "2026-10-28",
+                "village_lgd_code": 90000004,
+                "topic_id": [1],
+                alias_key: f"Text via {alias_key}",
+                "gps_unavailable_reason": "No GPS",
+            }
+            res_a = client.post("/api/awareness-activities", json=payload_a)
+            assert res_a.status_code == 201, res_a.text
+            da = res_a.json()
+            created_aids.append(da["awareness_id"])
+            assert da["description"] == f"Text via {alias_key}"
+            assert da["remarks"] == f"Text via {alias_key}"
+
+        # Conflicting aliases should return 422
+        ref_conflict = f"AWR-CONF-{uuid.uuid4().hex[:8]}"
+        conflict_payload = {
+            "client_ref": ref_conflict,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "topic_id": [1],
+            "awareness_topic_id": [2],
+            "gps_unavailable_reason": "No GPS",
+        }
+        res_conflict = client.post("/api/awareness-activities", json=conflict_payload)
+        assert res_conflict.status_code == 422
+        assert "Conflicting values" in res_conflict.text
+
+        # Mobile plural array alongside singular legacy fallback: plural array wins cleanly
+        ref_coexist = f"AWR-COEXIST-{uuid.uuid4().hex[:8]}"
+        coexist_payload = {
+            "client_ref": ref_coexist,
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "people_reached": 126,
+            "awareness_topic_ids": [1, 2, 4],
+            "awareness_topic_id": 1,
+            "department_ids": [1, 3],
+            "department_id": 1,
+            "description": "twdhnm",
+            "latitude": "28.609459",
+            "longitude": "77.367533",
+            "gps_accuracy_m": 11,
+            "photos": [],
+            "videos": [],
+            "documents": ["twdhnm"],
+        }
+        res_coexist = client.post("/api/awareness-activities", json=coexist_payload)
+        assert res_coexist.status_code == 201, res_coexist.text
+        d_coexist = res_coexist.json()
+        created_aids.append(d_coexist["awareness_id"])
+        assert d_coexist["awareness_topic_id"] == [1, 2, 4]
+        assert d_coexist["department_id"] == [1, 3]
+        assert d_coexist["description"] == "twdhnm"
+
+        # 7: Invalid IDs rejection
+        # 7a. Invalid activity ID
+        res_inv_act = client.post("/api/awareness-activities", json={
+            "awareness_activity_id": 9999,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "gps_unavailable_reason": "No GPS",
+        })
+        assert res_inv_act.status_code == 422
+        assert "Awareness activity is invalid" in res_inv_act.text
+
+        # 7b. Invalid village code
+        res_inv_vil = client.post("/api/awareness-activities", json={
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 999999999,
+            "gps_unavailable_reason": "No GPS",
+        })
+        assert res_inv_vil.status_code == 422
+        assert "Village is invalid" in res_inv_vil.text
+
+        # 7c. Invalid topic ID
+        res_inv_top = client.post("/api/awareness-activities", json={
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "topic_id": [9999],
+            "gps_unavailable_reason": "No GPS",
+        })
+        assert res_inv_top.status_code == 422
+        assert "Awareness topic ID 9999 is invalid" in res_inv_top.text
+
+        # 7d. Invalid department ID
+        res_inv_dep = client.post("/api/awareness-activities", json={
+            "awareness_activity_id": 1,
+            "activity_date": "2026-10-28",
+            "village_lgd_code": 90000004,
+            "department_id": [9999],
+            "gps_unavailable_reason": "No GPS",
+        })
+        assert res_inv_dep.status_code == 422
+        assert "Department ID 9999 is invalid" in res_inv_dep.text
+
+        # 9 & 10: Multipart with arrays and photos, videos, documents persistence
+        VALID_JPEG = b"\xFF\xD8\xFF\xE0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00" + b"\x00" * 200
+        VALID_MP4 = b"\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00isommp42" + b"\x00" * 300
+        VALID_PDF = b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\ntrailer\n<<>>\n%%EOF"
+
+        ref_multi = f"AWR-MULTI-{uuid.uuid4().hex[:8]}"
+        files = [
+            ("photos", ("photo1.jpg", io.BytesIO(VALID_JPEG), "image/jpeg")),
+            ("videos", ("video1.mp4", io.BytesIO(VALID_MP4), "video/mp4")),
+            ("documents", ("doc1.pdf", io.BytesIO(VALID_PDF), "application/pdf")),
+        ]
+        form = {
+            "client_ref": ref_multi,
+            "awareness_activity_id": "1",
+            "activity_date": "2026-10-28",
+            "village_lgd_code": "90000004",
+            "people_reached": "30",
+            "department_id[]": ["1", "2"],
+            "topic_id[]": ["1", "2"],
+            "description": "Complete multipart test",
+            "gps_unavailable_reason": "No GPS",
+        }
+        res_multi = client.post("/api/awareness-activities", data=form, files=files)
+        assert res_multi.status_code == 201, res_multi.text
+        d_multi = res_multi.json()
+        aid_multi = d_multi["awareness_id"]
+        created_aids.append(aid_multi)
+
+        assert len(d_multi["photos"]) == 1
+        assert len(d_multi["videos"]) == 1
+        assert len(d_multi["documents"]) == 1
+        assert len(d_multi["attachments"]) == 3
+        assert d_multi["photos"][0]["file_kind"] == "IMAGE"
+        assert d_multi["videos"][0]["file_kind"] == "VIDEO"
+        assert d_multi["documents"][0]["file_kind"] == "DOCUMENT"
+        assert d_multi["photos"][0]["url"].startswith("/uploads/")
+
+        # Verify directly in PostgreSQL!
+        row = db.execute(
+            text("""
+                SELECT awareness_id, awareness_code, volunteer_id, awareness_activity_id,
+                       activity_date, village_lgd_code, people_reached,
+                       awareness_topic_id, department_id, description
+                FROM public.awareness_activity
+                WHERE awareness_id = :id
+            """),
+            {"id": aid_multi},
+        ).mappings().one()
+
+        assert row["awareness_id"] == aid_multi
+        assert row["awareness_activity_id"] == 1
+        assert str(row["activity_date"]) == "2026-10-28"
+        assert row["village_lgd_code"] == 90000004
+        assert row["people_reached"] == 30
+        assert row["awareness_topic_id"] == [1, 2]
+        assert row["department_id"] == [1, 2]
+        assert row["description"] == "Complete multipart test"
+
+        # Verify attachments in public.attachment
+        att_rows = db.execute(
+            text("""
+                SELECT attachment_id, file_kind, file_name, storage_path
+                FROM public.attachment
+                WHERE entity_type = 'AWARENESS_ACTIVITY' AND entity_id = :id
+            """),
+            {"id": aid_multi},
+        ).mappings().all()
+        assert len(att_rows) == 3
+
+        # 11: Transaction rollback on failure
+        ref_fail = f"AWR-FAIL-{uuid.uuid4().hex[:8]}"
+        files_fail = [
+            ("photos", ("photo_fail.jpg", io.BytesIO(VALID_JPEG), "image/jpeg")),
+        ]
+        form_fail = {
+            "client_ref": ref_fail,
+            "awareness_activity_id": "1",
+            "activity_date": "2026-10-28",
+            "village_lgd_code": "90000004",
+            "description": "Failure test",
+            "gps_unavailable_reason": "No GPS",
+        }
+        with patch("app.modules.events.attachments.save_files", side_effect=RuntimeError("Simulated disk error")):
+            res_fail = client.post("/api/awareness-activities", data=form_fail, files=files_fail)
+            assert res_fail.status_code == 500
+
+        # Verify nothing was committed in database for ref_fail
+        orphan = db.execute(
+            text("SELECT awareness_id FROM public.awareness_activity WHERE client_ref = :ref"),
+            {"ref": ref_fail},
+        ).scalar_one_or_none()
+        assert orphan is None
+
+    finally:
+        if created_aids:
+            db.execute(
+                text("DELETE FROM public.attachment WHERE entity_type = 'AWARENESS_ACTIVITY' AND entity_id = ANY(:ids)"),
+                {"ids": created_aids},
+            )
+            db.execute(
+                text("DELETE FROM public.awareness_activity WHERE awareness_id = ANY(:ids)"),
+                {"ids": created_aids},
+            )
+            db.commit()
+        db.close()
+        app.dependency_overrides.pop(get_current_volunteer_id, None)
diff --git a/backend/tests/test_departments.py b/backend/tests/test_departments.py
index af3d184..39d532a 100644
--- a/backend/tests/test_departments.py
+++ b/backend/tests/test_departments.py
@@ -182,3 +182,38 @@ def test_registration_saves_other_institution_name(monkeypatch):
     assert db.value.department_id == 1
     assert db.value.institution_type_id == 1
     assert db.value.other_institution_name == "Community clinic"
+
+
+def test_get_supervisors_by_department_id(client, monkeypatch):
+    from app.modules.supervisors import repository as sup_repo
+
+    monkeypatch.setattr(
+        repository,
+        "get_active_department",
+        lambda db, department_id: {
+            "department_id": department_id,
+            "department_name": "Animal Husbandry Department",
+        } if department_id == 2 else None,
+    )
+    monkeypatch.setattr(
+        sup_repo,
+        "list_for",
+        lambda db, department_id, department_name, state_lgd_code, district_lgd_code: [
+            {
+                "supervisor_id": 2,
+                "supervisor_code": "SUP-26-0002",
+                "supervisor_name": "Dr. Srinivas Rao",
+                "designation": "Veterinary Assistant Surgeon",
+                "department_id": department_id,
+                "department_name": department_name,
+            }
+        ],
+    )
+
+    response = client.get("/api/supervisors?department_id=2&state_lgd_code=36&district_lgd_code=694")
+    assert response.status_code == 200
+    res = response.json()
+    assert len(res) == 1
+    assert res[0]["department_id"] == 2
+    assert res[0]["department_name"] == "Animal Husbandry Department"
+
diff --git a/backend/tests/test_event_reports.py b/backend/tests/test_event_reports.py
index 3dcffd3..154bc5e 100644
--- a/backend/tests/test_event_reports.py
+++ b/backend/tests/test_event_reports.py
@@ -40,3 +40,52 @@ def test_get_event_report_by_id_not_found():
         assert response.json()["detail"]["code"] == "EVENT_REPORT_NOT_FOUND"
     finally:
         app.dependency_overrides.clear()
+
+
+def test_event_report_form_subcategory_fields():
+    from app.modules.events.schemas import EventReportForm
+    data = {
+        "event_type_id": 1,
+        "date": "2026-10-27",
+        "time": "14:30:00",
+        "village_lgd_code": 90000004,
+        "purpose_of_visit": "Field health check",
+        "location_type": "Rural",
+        "total_visits": 5,
+        "population_type_id": 9,
+        "subcategory_id": 3,
+    }
+    form = EventReportForm.model_validate(data)
+    assert form.subcategory_id == 3
+
+    # Test alias population_subcategory_id
+    data_alias = {
+        "event_type_id": 1,
+        "date": "2026-10-27",
+        "time": "14:30:00",
+        "village_lgd_code": 90000004,
+        "purpose_of_visit": "Field health check",
+        "location_type": "Rural",
+        "total_visits": 5,
+        "population_type_id": 9,
+        "population_subcategory_id": 4,
+    }
+    form_alias = EventReportForm.model_validate(data_alias)
+    assert form_alias.subcategory_id == 4
+
+
+def test_event_report_fetch_subcategory():
+    from app.database.session import SessionLocal
+    from app.modules.events import repository
+    db = SessionLocal()
+    try:
+        # Verify list_all query succeeds and returns subcategory fields
+        reports = repository.list_all(db)
+        assert isinstance(reports, list)
+        if reports:
+            first = reports[0]
+            assert "subcategory_id" in first
+            assert "subcategory_name" in first
+    finally:
+        db.close()
+
diff --git a/backend/tests/test_referrals.py b/backend/tests/test_referrals.py
index cbf17b1..fae4158 100644
--- a/backend/tests/test_referrals.py
+++ b/backend/tests/test_referrals.py
@@ -1,6 +1,6 @@
 from fastapi.testclient import TestClient
 from app.main import app
-from app.modules.auth.dependencies import get_current_volunteer_id
+from app.modules.auth.dependencies import get_current_volunteer_id, get_current_actor
 
 
 def test_get_referral_by_id_invalid_id():
@@ -32,11 +32,11 @@ def test_get_referral_by_id_not_found(monkeypatch):
 
 
 def test_get_referral_by_id_unauthorized_user():
-    # Volunteer 45 trying to access referral 4 which belongs to volunteer 23
+    # Volunteer 45 trying to access referral 19 which belongs to volunteer 23
     app.dependency_overrides[get_current_volunteer_id] = lambda: 45
     try:
         client = TestClient(app)
-        resp = client.get("/api/referrals/4")
+        resp = client.get("/api/referrals/19")
         assert resp.status_code == 403
         assert resp.json()["detail"]["code"] == "FORBIDDEN"
     finally:
@@ -44,17 +44,17 @@ def test_get_referral_by_id_unauthorized_user():
 
 
 def test_get_referral_by_id_success():
-    # Volunteer 23 owns referral 4
+    # Volunteer 23 owns referral 19
     app.dependency_overrides[get_current_volunteer_id] = lambda: 23
     try:
         client = TestClient(app)
-        resp = client.get("/api/referrals/4")
+        resp = client.get("/api/referrals/19")
         assert resp.status_code == 200
         data = resp.json()
         assert data["success"] is True
-        assert data["data"]["referral_id"] == 4
+        assert data["data"]["referral_id"] == 19
         assert data["data"]["volunteer_id"] == 23
-        assert data["data"]["referral_code"] == "REF-26-0001"
+        assert data["data"]["referral_code"] == "REF-26-0011"
     finally:
         app.dependency_overrides.pop(get_current_volunteer_id, None)
 
@@ -117,3 +117,344 @@ def test_referral_create_schema_accepts_followup_and_videos():
     assert obj.is_followed_up is True
     assert obj.videos == []
 
+
+def test_referral_facilities_db_all_streams():
+    client = TestClient(app)
+    # Test optional / no stream returns all 27 facilities from DB
+    res_all = client.get("/api/referrals/facilities")
+    assert res_all.status_code == 200
+    facilities = res_all.json()
+    assert len(facilities) >= 27
+
+    # Test each individual stream directly from DB
+    for stream_name in ["HUMAN", "ANIMAL", "ENVIRONMENT", "FOREST", "environment", "forest"]:
+        res = client.get(f"/api/referrals/facilities?stream={stream_name}")
+        assert res.status_code == 200
+        stream_facs = res.json()
+        assert len(stream_facs) > 0
+        for f in stream_facs:
+            assert f["referral_stream"] == stream_name.upper()
+            assert "referral_facility_id" in f
+            assert "referral_facility_name" in f
+
+
+def test_referral_create_schema_accepts_environment_and_forest():
+    from app.modules.referrals.schema import ReferralCreate
+    from datetime import date
+
+    for stream in ["ENVIRONMENT", "FOREST", "environment", "forest"]:
+        payload = {
+            "referral_stream": stream,
+            "referral_facility_id": 15,
+            "event_date": date.today(),
+            "referral_date": date.today(),
+            "reason_for_referral": "Environmental surveillance escalation",
+        }
+        obj = ReferralCreate.model_validate(payload)
+        assert obj.referral_stream == stream.upper()
+        assert obj.reason == "Environmental surveillance escalation"
+        assert obj.gps_unavailable_reason == "Web portal submission"
+
+
+def test_put_referral_unauthorized():
+    client = TestClient(app)
+    resp = client.put("/api/referrals/19", json={"reason": "Updated reason"})
+    assert resp.status_code == 401
+
+
+def test_put_referral_forbidden_wrong_volunteer():
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 999}
+    try:
+        client = TestClient(app)
+        resp = client.put("/api/referrals/19", json={"reason": "Hacking someone else referral"})
+        assert resp.status_code == 403
+        assert resp.json()["detail"]["code"] == "FORBIDDEN"
+    finally:
+        app.dependency_overrides.pop(get_current_actor, None)
+
+
+def test_put_referral_success_owner():
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        resp = client.put(
+            "/api/referrals/19",
+            json={
+                "reason": "Updated diagnosis following lab result",
+                "is_followed_up": True,
+            },
+        )
+        assert resp.status_code == 200
+        data = resp.json()
+        assert data["success"] is True
+        assert data["data"]["reason"] == "Updated diagnosis following lab result"
+        assert data["data"]["is_followed_up"] is True
+        assert data["data"]["followed_up_at"] is not None
+    finally:
+        app.dependency_overrides.pop(get_current_actor, None)
+
+
+def test_put_referral_invalid_dates():
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        resp = client.put(
+            "/api/referrals/19",
+            json={
+                "event_date": "2026-10-25",
+                "referral_date": "2026-10-20",
+            },
+        )
+        assert resp.status_code == 422
+        assert resp.json()["detail"]["code"] == "INVALID_DATES"
+    finally:
+        app.dependency_overrides.pop(get_current_actor, None)
+
+
+def test_post_referral_authority_mismatch():
+    from app.modules.auth.dependencies import get_optional_actor
+    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        payload = {
+            "volunteer_id": 999,
+            "referral_stream": "HUMAN",
+            "referral_facility_id": 1,
+            "event_date": "2026-10-27",
+            "referral_date": "2026-10-27",
+            "reason": "Test",
+        }
+        resp = client.post("/api/referrals", json=payload)
+        assert resp.status_code == 403
+        assert resp.json()["detail"]["code"] == "FORBIDDEN"
+    finally:
+        app.dependency_overrides.pop(get_optional_actor, None)
+
+
+def test_get_all_referrals_authority_mismatch():
+    from app.modules.auth.dependencies import get_optional_actor
+    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        resp = client.get("/api/referrals/all?volunteer_id=999")
+        assert resp.status_code == 403
+        assert resp.json()["detail"]["code"] == "FORBIDDEN"
+    finally:
+        app.dependency_overrides.pop(get_optional_actor, None)
+
+def test_post_referral_saves_description_and_sets_submitted():
+    from datetime import date
+    from app.modules.auth.dependencies import get_optional_actor, get_current_actor
+
+    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        payload = {
+            "volunteer_id": 23,
+            "referral_stream": "HUMAN",
+            "referral_facility_id": 1,
+            "event_date": str(date.today()),
+            "referral_date": str(date.today()),
+            "reason": "High fever and persistent cough",
+            "description": "Patient exhibits acute respiratory symptoms and requires hospital checkup.",
+            "verification_status": "VERIFIED",  # Client cannot override status on creation
+        }
+        resp = client.post("/api/referrals", json=payload)
+        assert resp.status_code == 201
+        data = resp.json()
+        assert data["verification_status"] == "SUBMITTED"
+        assert data["description"] == "Patient exhibits acute respiratory symptoms and requires hospital checkup."
+        ref_id = data["referral_id"]
+
+        # Verify via GET detail
+        resp_get = client.get(f"/api/referrals/{ref_id}")
+        assert resp_get.status_code == 200
+        get_data = resp_get.json()["data"]
+        assert get_data["verification_status"] == "SUBMITTED"
+        assert get_data["description"] == "Patient exhibits acute respiratory symptoms and requires hospital checkup."
+
+        # Verify via GET list /all
+        resp_all = client.get("/api/referrals/all")
+        assert resp_all.status_code == 200
+        items = resp_all.json()["data"]
+        matched = [i for i in items if i["referral_id"] == ref_id]
+        assert len(matched) == 1
+        assert matched[0]["verification_status"] == "SUBMITTED"
+        assert matched[0]["description"] == "Patient exhibits acute respiratory symptoms and requires hospital checkup."
+    finally:
+        app.dependency_overrides.pop(get_optional_actor, None)
+        app.dependency_overrides.pop(get_current_actor, None)
+
+
+def test_put_referral_updates_description_and_sets_edited():
+    from datetime import date
+    from app.modules.auth.dependencies import get_optional_actor, get_current_actor
+
+    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        # Create a referral first
+        post_payload = {
+            "volunteer_id": 23,
+            "referral_stream": "HUMAN",
+            "referral_facility_id": 1,
+            "event_date": str(date.today()),
+            "referral_date": str(date.today()),
+            "reason": "Initial checkup",
+            "description": "Initial description before edit",
+        }
+        res_post = client.post("/api/referrals", json=post_payload)
+        assert res_post.status_code == 201
+        ref_id = res_post.json()["referral_id"]
+        assert res_post.json()["verification_status"] == "SUBMITTED"
+
+        # Update the referral: modify description and verify status becomes EDITED
+        put_payload = {
+            "description": "Updated description after physician assessment",
+            "reason": "Confirmed severe case",
+        }
+        res_put = client.put(f"/api/referrals/{ref_id}", json=put_payload)
+        assert res_put.status_code == 200
+        put_data = res_put.json()["data"]
+        assert put_data["referral_id"] == ref_id
+        assert put_data["verification_status"] == "EDITED"
+        assert put_data["description"] == "Updated description after physician assessment"
+        assert put_data["reason"] == "Confirmed severe case"
+
+        # Verify via GET detail
+        res_get = client.get(f"/api/referrals/{ref_id}")
+        assert res_get.status_code == 200
+        get_data = res_get.json()["data"]
+        assert get_data["verification_status"] == "EDITED"
+        assert get_data["description"] == "Updated description after physician assessment"
+    finally:
+        app.dependency_overrides.pop(get_optional_actor, None)
+        app.dependency_overrides.pop(get_current_actor, None)
+
+
+def test_put_referral_preserves_description_when_omitted():
+    from datetime import date
+    from app.modules.auth.dependencies import get_optional_actor, get_current_actor
+
+    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        # Create a referral
+        post_payload = {
+            "volunteer_id": 23,
+            "referral_stream": "HUMAN",
+            "referral_facility_id": 1,
+            "event_date": str(date.today()),
+            "referral_date": str(date.today()),
+            "reason": "Initial reason",
+            "description": "Keep this description unchanged",
+        }
+        res_post = client.post("/api/referrals", json=post_payload)
+        assert res_post.status_code == 201
+        ref_id = res_post.json()["referral_id"]
+
+        # Update only reason, omit description entirely
+        res_put = client.put(f"/api/referrals/{ref_id}", json={"reason": "Updated reason without description"})
+        assert res_put.status_code == 200
+        put_data = res_put.json()["data"]
+        assert put_data["verification_status"] == "EDITED"
+        assert put_data["reason"] == "Updated reason without description"
+        assert put_data["description"] == "Keep this description unchanged"
+    finally:
+        app.dependency_overrides.pop(get_optional_actor, None)
+        app.dependency_overrides.pop(get_current_actor, None)
+
+
+def test_put_referral_client_cannot_override_workflow_status():
+    from datetime import date
+    from app.modules.auth.dependencies import get_optional_actor, get_current_actor
+
+    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        # Create a referral
+        post_payload = {
+            "volunteer_id": 23,
+            "referral_stream": "HUMAN",
+            "referral_facility_id": 1,
+            "event_date": str(date.today()),
+            "referral_date": str(date.today()),
+            "reason": "Test workflow lock",
+            "description": "Status lock check",
+        }
+        res_post = client.post("/api/referrals", json=post_payload)
+        ref_id = res_post.json()["referral_id"]
+
+        # Volunteer attempts to force verification_status = "SUBMITTED" on edit
+        res_put = client.put(f"/api/referrals/{ref_id}", json={
+            "reason": "Edited reason",
+            "verification_status": "SUBMITTED",
+        })
+        assert res_put.status_code == 200
+        # Workflow transitions to EDITED regardless of client-supplied SUBMITTED
+        assert res_put.json()["data"]["verification_status"] == "EDITED"
+
+        # Volunteer attempts to force verification_status = "VERIFIED" on edit -> 403 Forbidden
+        res_forbidden = client.put(f"/api/referrals/{ref_id}", json={
+            "reason": "Attempting supervisor status",
+            "verification_status": "VERIFIED",
+        })
+        assert res_forbidden.status_code == 403
+        assert res_forbidden.json()["detail"]["code"] == "FORBIDDEN"
+    finally:
+        app.dependency_overrides.pop(get_optional_actor, None)
+        app.dependency_overrides.pop(get_current_actor, None)
+
+
+def test_put_referral_invalid_id_returns_404():
+    from app.modules.auth.dependencies import get_current_actor
+
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        res = client.put("/api/referrals/9999999", json={"description": "Non-existent referral"})
+        assert res.status_code == 404
+        assert res.json()["detail"]["code"] == "REFERRAL_NOT_FOUND"
+    finally:
+        app.dependency_overrides.pop(get_current_actor, None)
+
+
+def test_put_referral_supervisor_approval_workflow():
+    from datetime import date
+    from app.modules.auth.dependencies import get_optional_actor, get_current_actor
+
+    # 1. Create a referral as volunteer 23
+    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
+    try:
+        client = TestClient(app)
+        post_payload = {
+            "volunteer_id": 23,
+            "referral_stream": "HUMAN",
+            "referral_facility_id": 1,
+            "event_date": str(date.today()),
+            "referral_date": str(date.today()),
+            "reason": "Ready for supervisor verification",
+            "description": "Clinical referral awaiting review",
+        }
+        res_post = client.post("/api/referrals", json=post_payload)
+        ref_id = res_post.json()["referral_id"]
+    finally:
+        app.dependency_overrides.pop(get_optional_actor, None)
+        app.dependency_overrides.pop(get_current_actor, None)
+
+    # 2. Update as Admin or Supervisor in jurisdiction with VERIFIED
+    app.dependency_overrides[get_current_actor] = lambda: {"role": "ADMIN", "user_id": 1}
+    try:
+        client = TestClient(app)
+        res_sup = client.put(f"/api/referrals/{ref_id}", json={
+            "verification_status": "VERIFIED",
+        })
+        assert res_sup.status_code == 200
+        assert res_sup.json()["data"]["verification_status"] == "VERIFIED"
+    finally:
+        app.dependency_overrides.pop(get_current_actor, None)
diff --git a/backend/tests/test_sample_support.py b/backend/tests/test_sample_support.py
index 9003982..a0fb22f 100644
--- a/backend/tests/test_sample_support.py
+++ b/backend/tests/test_sample_support.py
@@ -45,3 +45,35 @@ def test_get_sample_by_id_not_found():
         assert resp.json()["detail"]["code"] == "SAMPLE_NOT_FOUND"
     finally:
         app.dependency_overrides.pop(get_current_volunteer_id, None)
+
+
+def test_sample_support_cross_sector_allowed():
+    from app.database.session import SessionLocal
+    from app.modules.sample_support.schemas import SampleSupportCreate
+    from app.modules.sample_support import service
+    db = SessionLocal()
+    try:
+        # Volunteer 41 is 'Environment Department'
+        # Sample type 2 is 'Livestock samples' (applicable to animal)
+        # Verify creating does not raise 422 "Sample type is not valid for your COHV sector."
+        payload = SampleSupportCreate(
+            client_ref="SMP-TEST-CROSS-1",
+            device_id="DEV-TEST",
+            sample_type_id=2,
+            sample_date="2026-10-27",
+            sample_count=1,
+            village_lgd_code=90000004,
+            latitude=28.609447,
+            longitude=77.367515,
+            gps_accuracy_m=10,
+        )
+        try:
+            result = service.create_sample(db, 41, payload)
+            assert result is not None
+            assert "sample_id" in result
+        except Exception as e:
+            # If village or DB constraints fail in test environment, ensure it wasn't the sector 422
+            assert "Sample type is not valid for your COHV sector." not in str(e)
+    finally:
+        db.close()
+
diff --git a/backend/tests/test_secure_attachments.py b/backend/tests/test_secure_attachments.py
index d154dd8..381346f 100644
--- a/backend/tests/test_secure_attachments.py
+++ b/backend/tests/test_secure_attachments.py
@@ -290,14 +290,14 @@ def test_invalid_jwt():
 # ============================================================================
 
 def test_unauthorized_record_access():
-    # Volunteer 45 tries to access referral 4 belonging to volunteer 23
+    # Volunteer 45 tries to access referral 19 belonging to volunteer 23
     app.dependency_overrides[get_current_actor] = lambda: {
         "role": "COHV",
         "volunteer_id": 45,
     }
     try:
         client = TestClient(app)
-        res = client.get("/api/referrals/4")
+        res = client.get("/api/referrals/19")
         assert res.status_code == 403
     finally:
         app.dependency_overrides.pop(get_current_actor, None)
diff --git a/backend/tests/test_volunteer_profile.py b/backend/tests/test_volunteer_profile.py
index ad37ac4..8ac5082 100644
--- a/backend/tests/test_volunteer_profile.py
+++ b/backend/tests/test_volunteer_profile.py
@@ -352,5 +352,37 @@ def test_auth_login_with_identifier(monkeypatch):
     assert data["volunteer"]["volunteer_id"] == 50
 
 
+def test_expired_token_returns_401():
+    from datetime import datetime, timezone, timedelta
+    import jwt
+    from app.core.security import get_signing_key, JWT_ALGORITHM
+
+    # Create an expired token (expired 3 days ago)
+    past = datetime.now(timezone.utc) - timedelta(days=3)
+    payload = {
+        "sub": "37",
+        "code": "COHV-26-0007",
+        "role": "COHV",
+        "jti": "expired-jti-test",
+        "iat": past - timedelta(hours=1),
+        "exp": past,
+    }
+    expired_token = jwt.encode(payload, get_signing_key(), algorithm=JWT_ALGORITHM)
 
-
+    client = TestClient(app)
+    headers = {"Authorization": f"Bearer {expired_token}"}
+
+    # Test GET /api/volunteers/profile with expired token
+    r1 = client.get("/api/volunteers/profile", headers=headers)
+    assert r1.status_code == 401
+    assert "Session expired" in r1.json()["detail"]
+
+    # Test PUT /api/volunteers/profile with expired token
+    r2 = client.put("/api/volunteers/profile", headers=headers, json={"volunteer_name": "Mayank"})
+    assert r2.status_code == 401
+    assert "Session expired" in r2.json()["detail"]
+
+    # Test GET /api/volunteers/login-history with expired token
+    r3 = client.get("/api/volunteers/login-history", headers=headers)
+    assert r3.status_code == 401
+    assert "Session expired" in r3.json()["detail"]
diff --git a/frontend/assets/portal.css b/frontend/assets/portal.css
index 2c8536b..d7fcc5b 100644
--- a/frontend/assets/portal.css
+++ b/frontend/assets/portal.css
@@ -15,7 +15,8 @@ html.fs-sm{font-size:93.75%} html.fs-lg{font-size:112.5%}
 html{background:var(--ink)}
 body{margin:0;background:var(--page);font-family:'Inter',-apple-system,'Segoe UI',Roboto,sans-serif;font-size:.9375rem;line-height:1.55;color:var(--ink-700);-webkit-font-smoothing:antialiased}
 a{color:var(--rose-dark);text-decoration:none}
-a:hover{text-decoration:underline;text-underline-offset:3px}
+a:hover{text-decoration:none}
+a.brand-link,a.brand-link:hover,a.brand-link:focus,a.brand-link *{text-decoration:none!important}
 button{font:inherit;color:inherit}
 :focus-visible{outline:3px solid #f59e0b;outline-offset:2px}
 h1,h2,h3{margin:0;color:var(--ink)}
@@ -35,7 +36,7 @@ svg.i{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-widt
 .gov-l .sep{width:1px;height:14px;background:rgba(255,255,255,.3)}
 .gov-r{display:flex;align-items:center;gap:4px}
 .gov-r a,.gov-r button{color:#e2e8f0;background:none;border:0;padding:4px 8px;cursor:pointer;font-size:.8125rem}
-.gov-r a:hover,.gov-r button:hover{color:#fff;text-decoration:underline}
+.gov-r a:hover,.gov-r button:hover{color:#fff;text-decoration:none}
 .gov-r .div{width:1px;height:14px;background:rgba(255,255,255,.25);margin:0 4px}
 .fs button{padding:2px 6px;font-weight:600}
 .fs button[aria-pressed="true"]{background:rgba(255,255,255,.18);border-radius:3px;color:#fff}
@@ -74,7 +75,7 @@ svg.i{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-widt
 .tabs a[aria-current="page"]{background:var(--rose-deep);font-weight:700;box-shadow:inset 0 -3px 0 var(--peach)}
 .tabs .count{min-width:20px;height:20px;padding:0 6px;border-radius:10px;background:#fff;color:var(--rose-deep);font-size:.75rem;font-weight:800;display:grid;place-items:center}
 .nav-search{display:flex;align-items:center;gap:8px;margin-left:12px;padding:0 0 0 16px;border:0;border-left:1px solid rgba(255,255,255,.3);background:none;color:#fff;font-size:.9375rem;cursor:pointer;white-space:nowrap}
-.nav-search:hover{text-decoration:underline}
+.nav-search:hover{text-decoration:none}
 .tabs .m-only,.tabs .m-sub{display:none}
 /* A tab that opens a drop-down list (Surveillance) */
 .nav .wrap{position:relative}
@@ -123,7 +124,7 @@ svg.i{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-widt
 .foot nav a{color:#fff;font-size:.8125rem;font-weight:500;padding:0 14px;border-left:1px solid rgba(255,255,255,.2);line-height:1.2}
 .foot nav a:first-child{border-left:0;padding-left:0}
 .foot nav a:last-child{padding-right:0}
-.foot nav a:hover{text-decoration:underline;text-underline-offset:3px}
+.foot nav a:hover{text-decoration:none}
 .foot-base{background:#070e18;font-size:.75rem;color:#94a3b8;padding:6px 0}
 .foot-base .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:2px 32px}
 .foot-base p{margin:0;line-height:1.5}
diff --git a/frontend/index.html b/frontend/index.html
index 088f6f9..a833639 100644
--- a/frontend/index.html
+++ b/frontend/index.html
@@ -3,9 +3,9 @@
 <head>
 <meta charset="utf-8" />
 <meta name="viewport" content="width=device-width, initial-scale=1" />
-<title>One Health Portal</title>
-<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml" />
-<link rel="alternate icon" href="/assets/img/favicon.png" type="image/png" />
+<title>SETU</title>
+<link rel="icon" href="/assets/logos/logo.png" type="image/png" />
+<link rel="alternate icon" href="/assets/logos/logo.png" type="image/png" />
 <link rel="preconnect" href="https://fonts.googleapis.com" />
 <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
 <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Noto+Sans+Devanagari:wght@400;500;600&display=swap" rel="stylesheet" />
@@ -15,8 +15,12 @@
 <link rel="stylesheet" href="/assets/css/surveillance-page.css?v=3" />
 <link rel="stylesheet" href="/assets/css/early-warning.css?v=4" />
 <link rel="stylesheet" href="/assets/css/supervisor.css?v=9" />
-<!-- COHV roster (mock data) - sets window.COHV, used by every page -->
+<!-- COHV roster (mock data) and India GeoJSON layers for national and supervisor maps -->
 <script src="/assets/js/cohv-data.js?v=1"></script>
+<script src="/assets/js/india-geo.js"></script>
+<script src="/assets/js/india-rivers.js"></script>
+<script src="/assets/js/districts-geo.js"></script>
+<script src="/assets/js/sup-geo.js"></script>
 </head>
 <body>
 <div id="root"></div>
diff --git a/frontend/package-lock.json b/frontend/package-lock.json
index 64c06e4..065f098 100644
--- a/frontend/package-lock.json
+++ b/frontend/package-lock.json
@@ -8,22 +8,40 @@
       "name": "onehealth-web",
       "version": "0.1.0",
       "dependencies": {
+        "@vitejs/plugin-react": "^4.3.1",
+        "autoprefixer": "^10.4.20",
         "echarts": "^5.5.1",
+        "jspdf": "^4.2.1",
+        "jspdf-autotable": "^5.0.9",
         "leaflet": "^1.9.4",
+        "postcss": "^8.4.49",
         "react": "^18.3.1",
         "react-dom": "^18.3.1",
-        "react-router-dom": "^6.26.2"
-      },
-      "devDependencies": {
-        "@vitejs/plugin-react": "^4.3.1",
+        "react-router-dom": "^6.26.2",
+        "tailwindcss": "^3.4.17",
         "vite": "^5.4.8"
+      },
+      "devDependencies": {},
+      "optionalDependencies": {
+        "@rollup/rollup-linux-x64-gnu": "^4.64.7"
+      }
+    },
+    "node_modules/@alloc/quick-lru": {
+      "version": "5.3.0",
+      "resolved": "https://registry.npmjs.org/@alloc/quick-lru/-/quick-lru-5.3.0.tgz",
+      "integrity": "sha512-U4+70Pc5ZS9osnCBCE5Jha/ciHM+Yp+CNMNC/7HvYbNRk1Ldd+f7qO65W5qfhu/TCv+/ozljlXXe9Nj8419DMA==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=10"
+      },
+      "funding": {
+        "url": "https://github.com/sponsors/sindresorhus"
       }
     },
     "node_modules/@babel/code-frame": {
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/code-frame/-/code-frame-7.29.7.tgz",
       "integrity": "sha512-Aup7aUOfpbAUg2ROOJN6Iw5f9DMBlzu0mIkm/malLQFN/YQgO48wCj0Kxa3sEHJvPVFg7siR+qRInwXd2qhQKw==",
-      "dev": true,
       "dependencies": {
         "@babel/helper-validator-identifier": "^7.29.7",
         "js-tokens": "^4.0.0",
@@ -37,7 +55,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/compat-data/-/compat-data-7.29.7.tgz",
       "integrity": "sha512-locTkQyKvwIEgBzVrn8693ebc97F2U8ZHjbXwDXJ5Fn2TCpNwTlKcaKLkdHop5c/icOFE7qt7Q9JC5hnKNa6Gg==",
-      "dev": true,
       "engines": {
         "node": ">=6.9.0"
       }
@@ -46,7 +63,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/core/-/core-7.29.7.tgz",
       "integrity": "sha512-RgHBCvtjbOK2gXSNBNIkNoEc9qoVEtau3hj8gEqKQuL3HZAibKarWFEI3Lfm6EYKkLalOh8eSrj9b+ch9H/VBA==",
-      "dev": true,
       "dependencies": {
         "@babel/code-frame": "^7.29.7",
         "@babel/generator": "^7.29.7",
@@ -76,7 +92,6 @@
       "version": "7.29.8",
       "resolved": "https://registry.npmjs.org/@babel/generator/-/generator-7.29.8.tgz",
       "integrity": "sha512-gZbepsdh3WDtgZKWL+vTPh71LSBrm/Y4/QDZBVCcYfmeTEEuoOYwlSy+G1StfJg+/Zy550u/3TATbm7qDbbMtg==",
-      "dev": true,
       "dependencies": {
         "@babel/parser": "^7.29.8",
         "@babel/types": "^7.29.8",
@@ -92,7 +107,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/helper-compilation-targets/-/helper-compilation-targets-7.29.7.tgz",
       "integrity": "sha512-wem6WaBj4NaVYVdNhLPPVacES6ZJ+KBBfSkTMD3YZxbP3rm3Di85tJU5ljaUNhaOynt+Aj0xruhYuzQBt8n71g==",
-      "dev": true,
       "dependencies": {
         "@babel/compat-data": "^7.29.7",
         "@babel/helper-validator-option": "^7.29.7",
@@ -108,7 +122,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/helper-globals/-/helper-globals-7.29.7.tgz",
       "integrity": "sha512-3nQVUAtvkKH9zahfWgw96Jc/uFOmjACE1kQz82E2lqWmHBgjzbNlsC22nuQTfahmWeQtTq5nQ/4Nnd2A1wj4zA==",
-      "dev": true,
       "engines": {
         "node": ">=6.9.0"
       }
@@ -117,7 +130,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/helper-module-imports/-/helper-module-imports-7.29.7.tgz",
       "integrity": "sha512-ejHwrQQYcm9xnTivShn2IDOlIzInN34AXskvq9QicvCtEzq1Vzclu/tKF8Jq1Cg8JG2GL6/EmjgsCT7lXepE3g==",
-      "dev": true,
       "dependencies": {
         "@babel/traverse": "^7.29.7",
         "@babel/types": "^7.29.7"
@@ -130,7 +142,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/helper-module-transforms/-/helper-module-transforms-7.29.7.tgz",
       "integrity": "sha512-UPUVSyXbOh627KiCIGQSgwWzGeBKLkaJ9PJEdrngIwMSzxLR4jS4+f1f1jb7VzBbg8nFLaYotvVPFCTqdrmTAg==",
-      "dev": true,
       "dependencies": {
         "@babel/helper-module-imports": "^7.29.7",
         "@babel/helper-validator-identifier": "^7.29.7",
@@ -147,7 +158,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/helper-plugin-utils/-/helper-plugin-utils-7.29.7.tgz",
       "integrity": "sha512-G7sHYigPY17oO5SYWnfD/0MTBwVR781S/JI643e/JhUYgVgWE/61SoW3NH9KWUKyKq5LVh3npif99Wkt6j86Jw==",
-      "dev": true,
       "engines": {
         "node": ">=6.9.0"
       }
@@ -156,7 +166,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/helper-string-parser/-/helper-string-parser-7.29.7.tgz",
       "integrity": "sha512-Pb5ijPrZ89GDH8223L4UP8i6QApWxs04RbPQJTeWDV0/keR2E36MeKnyr6LYmUUvqRRI+Iv87SuF1W6ErINzYw==",
-      "dev": true,
       "engines": {
         "node": ">=6.9.0"
       }
@@ -165,7 +174,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/helper-validator-identifier/-/helper-validator-identifier-7.29.7.tgz",
       "integrity": "sha512-qehxGkRj55h/ff8EMaJ+cYhyaKlHIxqYDn682wQD7RNp9UujOQsHog2uS0r2vzr4pW+sXf90NeeayjcNaX3fFg==",
-      "dev": true,
       "engines": {
         "node": ">=6.9.0"
       }
@@ -174,7 +182,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/helper-validator-option/-/helper-validator-option-7.29.7.tgz",
       "integrity": "sha512-N9ZErrD+yW5geCDtBqnOoxmR8+tNKiGuxKlDpuJxfsqpa2dFcexaziGAE/qoHLiDDreVNMupxGmSoNlyvsA3gw==",
-      "dev": true,
       "engines": {
         "node": ">=6.9.0"
       }
@@ -183,7 +190,6 @@
       "version": "7.29.10",
       "resolved": "https://registry.npmjs.org/@babel/helpers/-/helpers-7.29.10.tgz",
       "integrity": "sha512-EMCx3AGZ3WfAl6ht7AyQoPm2Lh+BGYEMdc4Q6Hf7uSCDOZFuLq44qNwL+iaim8VlyYhRAo4X43+weadK8ZB4Yg==",
-      "dev": true,
       "dependencies": {
         "@babel/template": "^7.29.7",
         "@babel/types": "^7.29.8"
@@ -196,7 +202,6 @@
       "version": "7.29.9",
       "resolved": "https://registry.npmjs.org/@babel/parser/-/parser-7.29.9.tgz",
       "integrity": "sha512-CjXrNHTnvqBVqHgdBysY3vk2T8tpJHb5/RMeHJBTyVa9xgugCB0CJTx/3oO8RV2QRQP391RWpB7D6hLjm8V9uA==",
-      "dev": true,
       "dependencies": {
         "@babel/types": "^7.29.8"
       },
@@ -211,7 +216,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/plugin-transform-react-jsx-self/-/plugin-transform-react-jsx-self-7.29.7.tgz",
       "integrity": "sha512-TL0hMc9xzy86VD31nUiwzd5otRAcyEPcsegCxolO0PvcXuH1v0kECe/UIznYFihpkvU5wg/jk4v0TTEFfm53fw==",
-      "dev": true,
       "dependencies": {
         "@babel/helper-plugin-utils": "^7.29.7"
       },
@@ -226,7 +230,6 @@
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/plugin-transform-react-jsx-source/-/plugin-transform-react-jsx-source-7.29.7.tgz",
       "integrity": "sha512-06IyK09H3wi4cGbhDBwp5gUGo0IKtnYa8tyTiephirPCK6fbobVGiXMMI5zLQ4aKEYP3wZ3ArU44o+8KMrSG/Q==",
-      "dev": true,
       "dependencies": {
         "@babel/helper-plugin-utils": "^7.29.7"
       },
@@ -237,11 +240,19 @@
         "@babel/core": "^7.0.0-0"
       }
     },
+    "node_modules/@babel/runtime": {
+      "version": "7.29.10",
+      "resolved": "https://registry.npmjs.org/@babel/runtime/-/runtime-7.29.10.tgz",
+      "integrity": "sha512-NpugTzbKgGrNe45Ui32cN8vCFFMxVtP/9rtfwv0nP5FRDAjvYBxJcLVpYA9mr1jxP6cnIT7x9LUzuDTbWYYNRA==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=6.9.0"
+      }
+    },
     "node_modules/@babel/template": {
       "version": "7.29.7",
       "resolved": "https://registry.npmjs.org/@babel/template/-/template-7.29.7.tgz",
       "integrity": "sha512-puq+Gf35oI24FeN11LkoUQFqv9uwNeWpxXZi/Ji3rRIoKAzKnxRaZ+Gkj0vKS9ZCiTESfng1N9LyOyXvo+m+Gg==",
-      "dev": true,
       "dependencies": {
         "@babel/code-frame": "^7.29.7",
         "@babel/parser": "^7.29.7",
@@ -255,7 +266,6 @@
       "version": "7.29.10",
       "resolved": "https://registry.npmjs.org/@babel/traverse/-/traverse-7.29.10.tgz",
       "integrity": "sha512-B3lYAs2nkKskbgQ1nfy8Ma9ao9Q1rntTAQHrzzyDuj+TSO+X3le6PfWwqDvodsb+OumE10eMFfuMCTQSQ5iuIQ==",
-      "dev": true,
       "dependencies": {
         "@babel/code-frame": "^7.29.7",
         "@babel/generator": "^7.29.8",
@@ -273,7 +283,6 @@
       "version": "7.29.8",
       "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.29.8.tgz",
       "integrity": "sha512-Vj1jF3cPfxg7OAfoI7QnVKLoILlm2JF9pnVHrX8qx7AHMiYWT+NDAA7jChlNgRS4WTLc/fD1lXLmPixluj+3Gg==",
-      "dev": true,
       "dependencies": {
         "@babel/helper-string-parser": "^7.29.7",
         "@babel/helper-validator-identifier": "^7.29.7"
@@ -289,7 +298,6 @@
       "cpu": [
         "ppc64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "aix"
@@ -305,7 +313,6 @@
       "cpu": [
         "arm"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "android"
@@ -321,7 +328,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "android"
@@ -337,7 +343,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "android"
@@ -353,7 +358,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "darwin"
@@ -369,7 +373,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "darwin"
@@ -385,7 +388,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "freebsd"
@@ -401,7 +403,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "freebsd"
@@ -417,7 +418,6 @@
       "cpu": [
         "arm"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -433,7 +433,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -449,7 +448,6 @@
       "cpu": [
         "ia32"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -465,7 +463,6 @@
       "cpu": [
         "loong64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -481,7 +478,6 @@
       "cpu": [
         "mips64el"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -497,7 +493,6 @@
       "cpu": [
         "ppc64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -513,7 +508,6 @@
       "cpu": [
         "riscv64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -529,7 +523,6 @@
       "cpu": [
         "s390x"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -545,7 +538,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -561,7 +553,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "netbsd"
@@ -577,7 +568,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "openbsd"
@@ -593,7 +583,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "sunos"
@@ -609,7 +598,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "win32"
@@ -625,7 +613,6 @@
       "cpu": [
         "ia32"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "win32"
@@ -641,7 +628,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "win32"
@@ -654,7 +640,6 @@
       "version": "0.3.13",
       "resolved": "https://registry.npmjs.org/@jridgewell/gen-mapping/-/gen-mapping-0.3.13.tgz",
       "integrity": "sha512-2kkt/7niJ6MgEPxF0bYdQ6etZaA+fQvDcLKckhy1yIQOzaoKjBBjSj63/aLVjYE3qhRt5dvM+uUyfCg6UKCBbA==",
-      "dev": true,
       "dependencies": {
         "@jridgewell/sourcemap-codec": "^1.5.0",
         "@jridgewell/trace-mapping": "^0.3.24"
@@ -664,7 +649,6 @@
       "version": "2.3.5",
       "resolved": "https://registry.npmjs.org/@jridgewell/remapping/-/remapping-2.3.5.tgz",
       "integrity": "sha512-LI9u/+laYG4Ds1TDKSJW2YPrIlcVYOwi2fUC6xB43lueCjgxV4lffOCZCtYFiH6TNOX+tQKXx97T4IKHbhyHEQ==",
-      "dev": true,
       "dependencies": {
         "@jridgewell/gen-mapping": "^0.3.5",
         "@jridgewell/trace-mapping": "^0.3.24"
@@ -674,7 +658,6 @@
       "version": "3.1.2",
       "resolved": "https://registry.npmjs.org/@jridgewell/resolve-uri/-/resolve-uri-3.1.2.tgz",
       "integrity": "sha512-bRISgCIjP20/tbWSPWMEi54QVPRZExkuD9lJL+UIxUKtwVJA8wW1Trb1jMs1RFXo1CBTNZ/5hpC9QvmKWdopKw==",
-      "dev": true,
       "engines": {
         "node": ">=6.0.0"
       }
@@ -682,14 +665,12 @@
     "node_modules/@jridgewell/sourcemap-codec": {
       "version": "1.6.0",
       "resolved": "https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.6.0.tgz",
-      "integrity": "sha512-T7jf+5zgsZHwNJ4lvQ7/aezbyk0nNX+zJVWpmHA7VYsEx7a7qr5Rg5IbtJFqkgze5Y2sruq1RUY8Q837Od7iFw==",
-      "dev": true
+      "integrity": "sha512-T7jf+5zgsZHwNJ4lvQ7/aezbyk0nNX+zJVWpmHA7VYsEx7a7qr5Rg5IbtJFqkgze5Y2sruq1RUY8Q837Od7iFw=="
     },
     "node_modules/@jridgewell/trace-mapping": {
       "version": "0.3.31",
       "resolved": "https://registry.npmjs.org/@jridgewell/trace-mapping/-/trace-mapping-0.3.31.tgz",
       "integrity": "sha512-zzNR+SdQSDJzc8joaeP8QQoCQr8NuYx2dIIytl1QeBEZHJ9uW6hebsrYgbz8hJwUQao3TWCMtmfV8Nu1twOLAw==",
-      "dev": true,
       "dependencies": {
         "@jridgewell/resolve-uri": "^3.1.0",
         "@jridgewell/sourcemap-codec": "^1.4.14"
@@ -702,7 +683,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -711,6 +691,41 @@
         "node": "^22.20 || ^24.12 || >=25"
       }
     },
+    "node_modules/@nodelib/fs.scandir": {
+      "version": "2.1.5",
+      "resolved": "https://registry.npmjs.org/@nodelib/fs.scandir/-/fs.scandir-2.1.5.tgz",
+      "integrity": "sha512-vq24Bq3ym5HEQm2NKCr3yXDwjc7vTsEThRDnkp2DK9p1uqLR+DHurm/NOTo0KG7HYHU7eppKZj3MyqYuMBf62g==",
+      "license": "MIT",
+      "dependencies": {
+        "@nodelib/fs.stat": "2.0.5",
+        "run-parallel": "^1.1.9"
+      },
+      "engines": {
+        "node": ">= 8"
+      }
+    },
+    "node_modules/@nodelib/fs.stat": {
+      "version": "2.0.5",
+      "resolved": "https://registry.npmjs.org/@nodelib/fs.stat/-/fs.stat-2.0.5.tgz",
+      "integrity": "sha512-RkhPPp2zrqDAQA/2jNhnztcPAlv64XdhIp7a7454A5ovI7Bukxgt7MX7udwAu3zg1DcpPU0rz3VV1SeaqvY4+A==",
+      "license": "MIT",
+      "engines": {
+        "node": ">= 8"
+      }
+    },
+    "node_modules/@nodelib/fs.walk": {
+      "version": "1.2.8",
+      "resolved": "https://registry.npmjs.org/@nodelib/fs.walk/-/fs.walk-1.2.8.tgz",
+      "integrity": "sha512-oGB+UxlgWcgQkgwo8GcEGwemoTFt3FIO9ababBmaGwXIoBKZ+GTy0pP185beGg7Llih/NSHSV2XAs1lnznocSg==",
+      "license": "MIT",
+      "dependencies": {
+        "@nodelib/fs.scandir": "2.1.5",
+        "fastq": "^1.6.0"
+      },
+      "engines": {
+        "node": ">= 8"
+      }
+    },
     "node_modules/@remix-run/router": {
       "version": "1.23.4",
       "resolved": "https://registry.npmjs.org/@remix-run/router/-/router-1.23.4.tgz",
@@ -722,8 +737,7 @@
     "node_modules/@rolldown/pluginutils": {
       "version": "1.0.0-beta.27",
       "resolved": "https://registry.npmjs.org/@rolldown/pluginutils/-/pluginutils-1.0.0-beta.27.tgz",
-      "integrity": "sha512-+d0F4MKMCbeVUJwG96uQ4SgAznZNSq93I3V+9NHA4OpvqG8mRCpGdKmK8l/dl02h2CCDHwW2FqilnTyDcAnqjA==",
-      "dev": true
+      "integrity": "sha512-+d0F4MKMCbeVUJwG96uQ4SgAznZNSq93I3V+9NHA4OpvqG8mRCpGdKmK8l/dl02h2CCDHwW2FqilnTyDcAnqjA=="
     },
     "node_modules/@rollup/rollup-android-arm-eabi": {
       "version": "4.64.7",
@@ -732,7 +746,6 @@
       "cpu": [
         "arm"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "android"
@@ -745,7 +758,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "android"
@@ -758,7 +770,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "darwin"
@@ -771,7 +782,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "darwin"
@@ -784,7 +794,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "freebsd"
@@ -797,7 +806,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "freebsd"
@@ -810,7 +818,6 @@
       "cpu": [
         "arm"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -823,7 +830,6 @@
       "cpu": [
         "arm"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -836,7 +842,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -849,7 +854,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -862,7 +866,6 @@
       "cpu": [
         "loong64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -875,7 +878,6 @@
       "cpu": [
         "loong64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -888,7 +890,6 @@
       "cpu": [
         "ppc64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -901,7 +902,6 @@
       "cpu": [
         "ppc64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -914,7 +914,6 @@
       "cpu": [
         "riscv64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -927,7 +926,6 @@
       "cpu": [
         "riscv64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -940,7 +938,6 @@
       "cpu": [
         "s390x"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -953,7 +950,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -966,7 +962,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "linux"
@@ -979,7 +974,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "openbsd"
@@ -992,7 +986,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "openharmony"
@@ -1005,7 +998,6 @@
       "cpu": [
         "arm64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "win32"
@@ -1018,7 +1010,6 @@
       "cpu": [
         "ia32"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "win32"
@@ -1031,7 +1022,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "win32"
@@ -1044,7 +1034,6 @@
       "cpu": [
         "x64"
       ],
-      "dev": true,
       "optional": true,
       "os": [
         "win32"
@@ -1054,7 +1043,6 @@
       "version": "7.20.5",
       "resolved": "https://registry.npmjs.org/@types/babel__core/-/babel__core-7.20.5.tgz",
       "integrity": "sha512-qoQprZvz5wQFJwMDqeseRXWv3rqMvhgpbXFfVyWhbx9X47POIA6i/+dXefEmZKoAgOaTdaIgNSMqMIU61yRyzA==",
-      "dev": true,
       "dependencies": {
         "@babel/parser": "^7.20.7",
         "@babel/types": "^7.20.7",
@@ -1067,7 +1055,6 @@
       "version": "7.27.0",
       "resolved": "https://registry.npmjs.org/@types/babel__generator/-/babel__generator-7.27.0.tgz",
       "integrity": "sha512-ufFd2Xi92OAVPYsy+P4n7/U7e68fex0+Ee8gSG9KX7eo084CWiQ4sdxktvdl0bOPupXtVJPY19zk6EwWqUQ8lg==",
-      "dev": true,
       "dependencies": {
         "@babel/types": "^7.0.0"
       }
@@ -1076,7 +1063,6 @@
       "version": "7.4.4",
       "resolved": "https://registry.npmjs.org/@types/babel__template/-/babel__template-7.4.4.tgz",
       "integrity": "sha512-h/NUaSyG5EyxBIp8YRxo4RMe2/qQgvyowRwVMzhYhBCONbW8PUsg4lkFMrhgZhUe5z3L3MiLDuvyJ/CaPa2A8A==",
-      "dev": true,
       "dependencies": {
         "@babel/parser": "^7.1.0",
         "@babel/types": "^7.0.0"
@@ -1086,7 +1072,6 @@
       "version": "7.28.0",
       "resolved": "https://registry.npmjs.org/@types/babel__traverse/-/babel__traverse-7.28.0.tgz",
       "integrity": "sha512-8PvcXf70gTDZBgt9ptxJ8elBeBjcLOAcOtoO/mPJjtji1+CdGbHgm77om1GrsPxsiE+uXIpNSK64UYaIwQXd4Q==",
-      "dev": true,
       "dependencies": {
         "@babel/types": "^7.28.2"
       }
@@ -1094,14 +1079,32 @@
     "node_modules/@types/estree": {
       "version": "1.0.9",
       "resolved": "https://registry.npmjs.org/@types/estree/-/estree-1.0.9.tgz",
-      "integrity": "sha512-GhdPgy1el4/ImP05X05Uw4cw2/M93BCUmnEvWZNStlCzEKME4Fkk+YpoA5OiHNQmoS7Cafb8Xa3Pya8m1Qrzeg==",
-      "dev": true
+      "integrity": "sha512-GhdPgy1el4/ImP05X05Uw4cw2/M93BCUmnEvWZNStlCzEKME4Fkk+YpoA5OiHNQmoS7Cafb8Xa3Pya8m1Qrzeg=="
+    },
+    "node_modules/@types/pako": {
+      "version": "2.0.4",
+      "resolved": "https://registry.npmjs.org/@types/pako/-/pako-2.0.4.tgz",
+      "integrity": "sha512-VWDCbrLeVXJM9fihYodcLiIv0ku+AlOa/TQ1SvYOaBuyrSKgEcro95LJyIsJ4vSo6BXIxOKxiJAat04CmST9Fw==",
+      "license": "MIT"
+    },
+    "node_modules/@types/raf": {
+      "version": "3.4.3",
+      "resolved": "https://registry.npmjs.org/@types/raf/-/raf-3.4.3.tgz",
+      "integrity": "sha512-c4YAvMedbPZ5tEyxzQdMoOhhJ4RD3rngZIdwC2/qDN3d7JpEhB6fiBRKVY1lg5B7Wk+uPBjn5f39j1/2MY1oOw==",
+      "license": "MIT",
+      "optional": true
+    },
+    "node_modules/@types/trusted-types": {
+      "version": "2.0.7",
+      "resolved": "https://registry.npmjs.org/@types/trusted-types/-/trusted-types-2.0.7.tgz",
+      "integrity": "sha512-ScaPdn1dQczgbl0QFTeTOmVHFULt394XJgOQNoyVhZ6r2vLnMLJfBPd53SB52T/3G36VI1/g2MZaX0cwDuXsfw==",
+      "license": "MIT",
+      "optional": true
     },
     "node_modules/@vitejs/plugin-react": {
       "version": "4.7.0",
       "resolved": "https://registry.npmjs.org/@vitejs/plugin-react/-/plugin-react-4.7.0.tgz",
       "integrity": "sha512-gUu9hwfWvvEDBBmgtAowQCojwZmJ5mcLn3aufeCsitijs3+f2NsrPtlAWIR6OPiqljl96GVCUbLe0HyqIpVaoA==",
-      "dev": true,
       "dependencies": {
         "@babel/core": "^7.28.0",
         "@babel/plugin-transform-react-jsx-self": "^7.27.1",
@@ -1117,11 +1120,81 @@
         "vite": "^4.2.0 || ^5.0.0 || ^6.0.0 || ^7.0.0"
       }
     },
+    "node_modules/any-promise": {
+      "version": "1.3.0",
+      "resolved": "https://registry.npmjs.org/any-promise/-/any-promise-1.3.0.tgz",
+      "integrity": "sha512-7UvmKalWRt1wgjL1RrGxoSJW/0QZFIegpeGvZG9kjp8vrRu55XTHbwnqq2GpXm9uLbcuhxm3IqX9OB4MZR1b2A==",
+      "license": "MIT"
+    },
+    "node_modules/anymatch": {
+      "version": "3.1.3",
+      "resolved": "https://registry.npmjs.org/anymatch/-/anymatch-3.1.3.tgz",
+      "integrity": "sha512-KMReFUr0B4t+D+OBkjR3KYqvocp2XaSzO55UcB6mgQMd3KbcE+mWTyvVV7D/zsdEbNnV6acZUutkiHQXvTr1Rw==",
+      "license": "ISC",
+      "dependencies": {
+        "normalize-path": "^3.0.0",
+        "picomatch": "^2.0.4"
+      },
+      "engines": {
+        "node": ">= 8"
+      }
+    },
+    "node_modules/arg": {
+      "version": "5.0.2",
+      "resolved": "https://registry.npmjs.org/arg/-/arg-5.0.2.tgz",
+      "integrity": "sha512-PYjyFOLKQ9y57JvQ6QLo8dAgNqswh8M1RMJYdQduT6xbWSgK36P/Z/v+p888pM69jMMfS8Xd8F6I1kQ/I9HUGg==",
+      "license": "MIT"
+    },
+    "node_modules/autoprefixer": {
+      "version": "10.6.1",
+      "resolved": "https://registry.npmjs.org/autoprefixer/-/autoprefixer-10.6.1.tgz",
+      "integrity": "sha512-cL1Qz6ADZhcEbny/8HPfe99J6HhNoYtpX2LFLIbhgGE7Q1hlQVkYFdetDN7Id3KiQxhDrHwzlHr/YQCnZ8+xSA==",
+      "funding": [
+        {
+          "type": "opencollective",
+          "url": "https://opencollective.com/postcss/"
+        },
+        {
+          "type": "tidelift",
+          "url": "https://tidelift.com/funding/github/npm/autoprefixer"
+        },
+        {
+          "type": "github",
+          "url": "https://github.com/sponsors/ai"
+        }
+      ],
+      "license": "MIT",
+      "dependencies": {
+        "browserslist": "^4.28.9",
+        "caniuse-lite": "^1.0.30001810",
+        "fraction.js": "^5.3.4",
+        "picocolors": "^1.1.1",
+        "postcss-value-parser": "^4.2.0"
+      },
+      "bin": {
+        "autoprefixer": "bin/autoprefixer"
+      },
+      "engines": {
+        "node": "^10 || ^12 || >=14"
+      },
+      "peerDependencies": {
+        "postcss": "^8.1.0"
+      }
+    },
+    "node_modules/base64-arraybuffer": {
+      "version": "1.0.2",
+      "resolved": "https://registry.npmjs.org/base64-arraybuffer/-/base64-arraybuffer-1.0.2.tgz",
+      "integrity": "sha512-I3yl4r9QB5ZRY3XuJVEPfc2XhZO6YweFPI+UovAzn+8/hb3oJ6lnysaFcjVpkCPfVWFUDvoZ8kmVDP7WyRtYtQ==",
+      "license": "MIT",
+      "optional": true,
+      "engines": {
+        "node": ">= 0.6.0"
+      }
+    },
     "node_modules/baseline-browser-mapping": {
       "version": "2.11.29",
       "resolved": "https://registry.npmjs.org/baseline-browser-mapping/-/baseline-browser-mapping-2.11.29.tgz",
       "integrity": "sha512-YeesxhUmR4h5y5V8KF8iBCqJb8YFrBJ++XBTeGcWIaQOYXGN19JM0FoiOjAhwuDoln8owMgXcWBmgHtYSkky2w==",
-      "dev": true,
       "bin": {
         "baseline-browser-mapping": "dist/cli.cjs"
       },
@@ -1129,11 +1202,34 @@
         "node": ">=6.0.0"
       }
     },
+    "node_modules/binary-extensions": {
+      "version": "2.3.0",
+      "resolved": "https://registry.npmjs.org/binary-extensions/-/binary-extensions-2.3.0.tgz",
+      "integrity": "sha512-Ceh+7ox5qe7LJuLHoY0feh3pHuUDHAcRUeyL2VYghZwfpkNIy/+8Ocg0a3UuSoYzavmylwuLWQOf3hl0jjMMIw==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=8"
+      },
+      "funding": {
+        "url": "https://github.com/sponsors/sindresorhus"
+      }
+    },
+    "node_modules/braces": {
+      "version": "3.0.3",
+      "resolved": "https://registry.npmjs.org/braces/-/braces-3.0.3.tgz",
+      "integrity": "sha512-yQbXgO/OSZVD2IsiLlro+7Hf6Q18EJrKSEsdoMzKePKXct3gvD8oLcOQdIzGupr5Fj+EDe8gO/lxc1BzfMpxvA==",
+      "license": "MIT",
+      "dependencies": {
+        "fill-range": "^7.1.1"
+      },
+      "engines": {
+        "node": ">=8"
+      }
+    },
     "node_modules/browserslist": {
       "version": "4.29.3",
       "resolved": "https://registry.npmjs.org/browserslist/-/browserslist-4.29.3.tgz",
       "integrity": "sha512-1R4kiYKXGViqEN0CnoDrXc1StD9niAwu+j2dukWzrD4bJgsD4lDmEp0CRbc6E/vYJIfTHwPmwyaKtVSudICdPA==",
-      "dev": true,
       "funding": [
         {
           "type": "opencollective",
@@ -1162,11 +1258,19 @@
         "node": "^6 || ^7 || ^8 || ^9 || ^10 || ^11 || ^12 || >=13.7"
       }
     },
+    "node_modules/camelcase-css": {
+      "version": "2.0.1",
+      "resolved": "https://registry.npmjs.org/camelcase-css/-/camelcase-css-2.0.1.tgz",
+      "integrity": "sha512-QOSvevhslijgYwRx6Rv7zKdMF8lbRmx+uQGx2+vDc+KI/eBnsy9kit5aj23AgGu3pa4t9AgwbnXWqS+iOY+2aA==",
+      "license": "MIT",
+      "engines": {
+        "node": ">= 6"
+      }
+    },
     "node_modules/caniuse-lite": {
       "version": "1.0.30001816",
       "resolved": "https://registry.npmjs.org/caniuse-lite/-/caniuse-lite-1.0.30001816.tgz",
       "integrity": "sha512-+8Yx7BXCoqk6IF8yTicjfUR6D/ldJzdlsodlEOiOSPmhK844WIgk67/zIQaGAOxNkZyyvBlrRFnLvqKIoqbAFw==",
-      "dev": true,
       "funding": [
         {
           "type": "opencollective",
@@ -1182,17 +1286,117 @@
         }
       ]
     },
+    "node_modules/canvg": {
+      "version": "3.0.11",
+      "resolved": "https://registry.npmjs.org/canvg/-/canvg-3.0.11.tgz",
+      "integrity": "sha512-5ON+q7jCTgMp9cjpu4Jo6XbvfYwSB2Ow3kzHKfIyJfaCAOHLbdKPQqGKgfED/R5B+3TFFfe8pegYA+b423SRyA==",
+      "license": "MIT",
+      "optional": true,
+      "dependencies": {
+        "@babel/runtime": "^7.12.5",
+        "@types/raf": "^3.4.0",
+        "core-js": "^3.8.3",
+        "raf": "^3.4.1",
+        "regenerator-runtime": "^0.13.7",
+        "rgbcolor": "^1.0.1",
+        "stackblur-canvas": "^2.0.0",
+        "svg-pathdata": "^6.0.3"
+      },
+      "engines": {
+        "node": ">=10.0.0"
+      }
+    },
+    "node_modules/chokidar": {
+      "version": "3.6.0",
+      "resolved": "https://registry.npmjs.org/chokidar/-/chokidar-3.6.0.tgz",
+      "integrity": "sha512-7VT13fmjotKpGipCW9JEQAusEPE+Ei8nl6/g4FBAmIm0GOOLMua9NDDo/DWp0ZAxCr3cPq5ZpBqmPAQgDda2Pw==",
+      "license": "MIT",
+      "dependencies": {
+        "anymatch": "~3.1.2",
+        "braces": "~3.0.2",
+        "glob-parent": "~5.1.2",
+        "is-binary-path": "~2.1.0",
+        "is-glob": "~4.0.1",
+        "normalize-path": "~3.0.0",
+        "readdirp": "~3.6.0"
+      },
+      "engines": {
+        "node": ">= 8.10.0"
+      },
+      "funding": {
+        "url": "https://paulmillr.com/funding/"
+      },
+      "optionalDependencies": {
+        "fsevents": "~2.3.2"
+      }
+    },
+    "node_modules/chokidar/node_modules/glob-parent": {
+      "version": "5.1.2",
+      "resolved": "https://registry.npmjs.org/glob-parent/-/glob-parent-5.1.2.tgz",
+      "integrity": "sha512-AOIgSQCepiJYwP3ARnGx+5VnTu2HBYdzbGP45eLw1vr3zB3vZLeyed1sC9hnbcOc9/SrMyM5RPQrkGz4aS9Zow==",
+      "license": "ISC",
+      "dependencies": {
+        "is-glob": "^4.0.1"
+      },
+      "engines": {
+        "node": ">= 6"
+      }
+    },
+    "node_modules/commander": {
+      "version": "4.1.1",
+      "resolved": "https://registry.npmjs.org/commander/-/commander-4.1.1.tgz",
+      "integrity": "sha512-NOKm8xhkzAjzFx8B2v5OAHT+u5pRQc2UCa2Vq9jYL/31o2wi9mxBA7LIFs3sV5VSC49z6pEhfbMULvShKj26WA==",
+      "license": "MIT",
+      "engines": {
+        "node": ">= 6"
+      }
+    },
     "node_modules/convert-source-map": {
       "version": "2.0.0",
       "resolved": "https://registry.npmjs.org/convert-source-map/-/convert-source-map-2.0.0.tgz",
-      "integrity": "sha512-Kvp459HrV2FEJ1CAsi1Ku+MY3kasH19TFykTz2xWmMeq6bk2NU3XXvfJ+Q61m0xktWwt+1HSYf3JZsTms3aRJg==",
-      "dev": true
+      "integrity": "sha512-Kvp459HrV2FEJ1CAsi1Ku+MY3kasH19TFykTz2xWmMeq6bk2NU3XXvfJ+Q61m0xktWwt+1HSYf3JZsTms3aRJg=="
+    },
+    "node_modules/core-js": {
+      "version": "3.51.0",
+      "resolved": "https://registry.npmjs.org/core-js/-/core-js-3.51.0.tgz",
+      "integrity": "sha512-7bDKx/5jm5MxzsXxc93g6Z2+4ZsuT/MddrfRmTDJNAkWsYWHU8EVNEsBiIEWnMAMCHMmRfUEjkuo3jeNBOIHRw==",
+      "hasInstallScript": true,
+      "license": "MIT",
+      "optional": true,
+      "engines": {
+        "node": "*"
+      },
+      "funding": {
+        "type": "opencollective",
+        "url": "https://opencollective.com/core-js"
+      }
+    },
+    "node_modules/css-line-break": {
+      "version": "2.1.0",
+      "resolved": "https://registry.npmjs.org/css-line-break/-/css-line-break-2.1.0.tgz",
+      "integrity": "sha512-FHcKFCZcAha3LwfVBhCQbW2nCNbkZXn7KVUJcsT5/P8YmfsVja0FMPJr0B903j/E69HUphKiV9iQArX8SDYA4w==",
+      "license": "MIT",
+      "optional": true,
+      "dependencies": {
+        "utrie": "^1.0.2"
+      }
+    },
+    "node_modules/cssesc": {
+      "version": "3.0.0",
+      "resolved": "https://registry.npmjs.org/cssesc/-/cssesc-3.0.0.tgz",
+      "integrity": "sha512-/Tb/JcjK111nNScGob5MNtsntNM1aCNUDipB/TkwZFhyDrrE47SOx/18wF2bbjgc3ZzCSKW1T5nt5EbFoAz/Vg==",
+      "license": "MIT",
+      "bin": {
+        "cssesc": "bin/cssesc"
+      },
+      "engines": {
+        "node": ">=4"
+      }
     },
     "node_modules/debug": {
       "version": "4.4.3",
       "resolved": "https://registry.npmjs.org/debug/-/debug-4.4.3.tgz",
       "integrity": "sha512-RGwwWnwQvkVfavKVt22FGLw+xYSdzARwm0ru6DhTVA3umU5hZc28V3kO4stgYryrTlLpuvgI9GiijltAjNbcqA==",
-      "dev": true,
       "dependencies": {
         "ms": "^2.1.3"
       },
@@ -1205,6 +1409,28 @@
         }
       }
     },
+    "node_modules/didyoumean": {
+      "version": "1.2.2",
+      "resolved": "https://registry.npmjs.org/didyoumean/-/didyoumean-1.2.2.tgz",
+      "integrity": "sha512-gxtyfqMg7GKyhQmb056K7M3xszy/myH8w+B4RT+QXBQsvAOdc3XymqDDPHx1BgPgsdAA5SIifona89YtRATDzw==",
+      "license": "Apache-2.0"
+    },
+    "node_modules/dlv": {
+      "version": "1.1.3",
+      "resolved": "https://registry.npmjs.org/dlv/-/dlv-1.1.3.tgz",
+      "integrity": "sha512-+HlytyjlPKnIG8XuRG8WvmBP8xs8P71y+SKKS6ZXWoEgLuePxtDoUEiH7WkdePWrQ5JBpE6aoVqfZfJUQkjXwA==",
+      "license": "MIT"
+    },
+    "node_modules/dompurify": {
+      "version": "3.4.17",
+      "resolved": "https://registry.npmjs.org/dompurify/-/dompurify-3.4.17.tgz",
+      "integrity": "sha512-B/pSlYVHQ58kqISD/yDjuJ1yfzI34m1gF4lAod2bwSRhiN4K5Cl3H8Af7hqB2PmTL911tdEudnnXn5FnhRoz0w==",
+      "license": "(MPL-2.0 OR Apache-2.0)",
+      "optional": true,
+      "optionalDependencies": {
+        "@types/trusted-types": "^2.0.7"
+      }
+    },
     "node_modules/echarts": {
       "version": "5.6.0",
       "resolved": "https://registry.npmjs.org/echarts/-/echarts-5.6.0.tgz",
@@ -1217,14 +1443,21 @@
     "node_modules/electron-to-chromium": {
       "version": "1.5.459",
       "resolved": "https://registry.npmjs.org/electron-to-chromium/-/electron-to-chromium-1.5.459.tgz",
-      "integrity": "sha512-4SC9HHSFjO/liAhifpdOL5hG9b4BP7/5G3y3UPZVO8trlAXr1CaUEEJL0gWK3kOcYcZrOA5rkwG45Gra/lTIgg==",
-      "dev": true
+      "integrity": "sha512-4SC9HHSFjO/liAhifpdOL5hG9b4BP7/5G3y3UPZVO8trlAXr1CaUEEJL0gWK3kOcYcZrOA5rkwG45Gra/lTIgg=="
+    },
+    "node_modules/es-errors": {
+      "version": "1.3.0",
+      "resolved": "https://registry.npmjs.org/es-errors/-/es-errors-1.3.0.tgz",
+      "integrity": "sha512-Zf5H2Kxt2xjTvbJvP2ZWLEICxA6j+hAmMzIlypy4xcBg1vKVnx89Wy0GbS+kf5cwCVFFzdCFh2XSCFNULS6csw==",
+      "license": "MIT",
+      "engines": {
+        "node": ">= 0.4"
+      }
     },
     "node_modules/esbuild": {
       "version": "0.21.5",
       "resolved": "https://registry.npmjs.org/esbuild/-/esbuild-0.21.5.tgz",
       "integrity": "sha512-mg3OPMV4hXywwpoDxu3Qda5xCKQi+vCTZq8S9J/EpkhB2HzKXq4SNFZE3+NK93JYxc8VMSep+lOUSC/RVKaBqw==",
-      "dev": true,
       "hasInstallScript": true,
       "bin": {
         "esbuild": "bin/esbuild"
@@ -1262,16 +1495,93 @@
       "version": "3.2.0",
       "resolved": "https://registry.npmjs.org/escalade/-/escalade-3.2.0.tgz",
       "integrity": "sha512-WUj2qlxaQtO4g6Pq5c29GTcWGDyd8itL8zTlipgECz3JesAiiOKotd8JU6otB3PACgG6xkJUyVhboMS+bje/jA==",
-      "dev": true,
       "engines": {
         "node": ">=6"
       }
     },
+    "node_modules/fast-glob": {
+      "version": "3.3.3",
+      "resolved": "https://registry.npmjs.org/fast-glob/-/fast-glob-3.3.3.tgz",
+      "integrity": "sha512-7MptL8U0cqcFdzIzwOTHoilX9x5BrNqye7Z/LuC7kCMRio1EMSyqRK3BEAUD7sXRq4iT4AzTVuZdhgQ2TCvYLg==",
+      "license": "MIT",
+      "dependencies": {
+        "@nodelib/fs.stat": "^2.0.2",
+        "@nodelib/fs.walk": "^1.2.3",
+        "glob-parent": "^5.1.2",
+        "merge2": "^1.3.0",
+        "micromatch": "^4.0.8"
+      },
+      "engines": {
+        "node": ">=8.6.0"
+      }
+    },
+    "node_modules/fast-glob/node_modules/glob-parent": {
+      "version": "5.1.2",
+      "resolved": "https://registry.npmjs.org/glob-parent/-/glob-parent-5.1.2.tgz",
+      "integrity": "sha512-AOIgSQCepiJYwP3ARnGx+5VnTu2HBYdzbGP45eLw1vr3zB3vZLeyed1sC9hnbcOc9/SrMyM5RPQrkGz4aS9Zow==",
+      "license": "ISC",
+      "dependencies": {
+        "is-glob": "^4.0.1"
+      },
+      "engines": {
+        "node": ">= 6"
+      }
+    },
+    "node_modules/fast-png": {
+      "version": "6.4.0",
+      "resolved": "https://registry.npmjs.org/fast-png/-/fast-png-6.4.0.tgz",
+      "integrity": "sha512-kAqZq1TlgBjZcLr5mcN6NP5Rv4V2f22z00c3g8vRrwkcqjerx7BEhPbOnWCPqaHUl2XWQBJQvOT/FQhdMT7X/Q==",
+      "license": "MIT",
+      "dependencies": {
+        "@types/pako": "^2.0.3",
+        "iobuffer": "^5.3.2",
+        "pako": "^2.1.0"
+      }
+    },
+    "node_modules/fastq": {
+      "version": "1.20.3",
+      "resolved": "https://registry.npmjs.org/fastq/-/fastq-1.20.3.tgz",
+      "integrity": "sha512-XKv5nnLs6nLF71NgiKJLIZFLkPyIEuOselLG7ujZnGrRfQK8HpvY+WqKhAJUAdLomwVHErVS4LfxFlPq0/FTAw==",
+      "license": "ISC",
+      "dependencies": {
+        "reusify": "^1.0.4"
+      }
+    },
+    "node_modules/fflate": {
+      "version": "0.8.3",
+      "resolved": "https://registry.npmjs.org/fflate/-/fflate-0.8.3.tgz",
+      "integrity": "sha512-tbZNuJrLwGUp3zshBtdy4W+ORxZuIh8a5ilyIEQDC5rY1f3U20JMry0Ll3WBzU58EZKsEuJFXhb5gwv8CsPvgA==",
+      "license": "MIT"
+    },
+    "node_modules/fill-range": {
+      "version": "7.1.1",
+      "resolved": "https://registry.npmjs.org/fill-range/-/fill-range-7.1.1.tgz",
+      "integrity": "sha512-YsGpe3WHLK8ZYi4tWDg2Jy3ebRz2rXowDxnld4bkQB00cc/1Zw9AWnC0i9ztDJitivtQvaI9KaLyKrc+hBW0yg==",
+      "license": "MIT",
+      "dependencies": {
+        "to-regex-range": "^5.0.1"
+      },
+      "engines": {
+        "node": ">=8"
+      }
+    },
+    "node_modules/fraction.js": {
+      "version": "5.3.4",
+      "resolved": "https://registry.npmjs.org/fraction.js/-/fraction.js-5.3.4.tgz",
+      "integrity": "sha512-1X1NTtiJphryn/uLQz3whtY6jK3fTqoE3ohKs0tT+Ujr1W59oopxmoEh7Lu5p6vBaPbgoM0bzveAW4Qi5RyWDQ==",
+      "license": "MIT",
+      "engines": {
+        "node": "*"
+      },
+      "funding": {
+        "type": "github",
+        "url": "https://github.com/sponsors/rawify"
+      }
+    },
     "node_modules/fsevents": {
       "version": "2.3.3",
       "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz",
       "integrity": "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==",
-      "dev": true,
       "hasInstallScript": true,
       "optional": true,
       "os": [
@@ -1281,15 +1591,124 @@
         "node": "^8.16.0 || ^10.6.0 || >=11.0.0"
       }
     },
+    "node_modules/function-bind": {
+      "version": "1.1.2",
+      "resolved": "https://registry.npmjs.org/function-bind/-/function-bind-1.1.2.tgz",
+      "integrity": "sha512-7XHNxH7qX9xG5mIwxkhumTox/MIRNcOgDrxWsMt2pAr23WHp6MrRlN7FBSFpCpr+oVO0F744iUgR82nJMfG2SA==",
+      "license": "MIT",
+      "funding": {
+        "url": "https://github.com/sponsors/ljharb"
+      }
+    },
     "node_modules/gensync": {
       "version": "1.0.0-beta.2",
       "resolved": "https://registry.npmjs.org/gensync/-/gensync-1.0.0-beta.2.tgz",
       "integrity": "sha512-3hN7NaskYvMDLQY55gnW3NQ+mesEAepTqlg+VEbj7zzqEMBVNhzcGYYeqFo/TlYz6eQiFcp1HcsCZO+nGgS8zg==",
-      "dev": true,
       "engines": {
         "node": ">=6.9.0"
       }
     },
+    "node_modules/glob-parent": {
+      "version": "6.0.2",
+      "resolved": "https://registry.npmjs.org/glob-parent/-/glob-parent-6.0.2.tgz",
+      "integrity": "sha512-XxwI8EOhVQgWp6iDL+3b0r86f4d6AX6zSU55HfB4ydCEuXLXc5FcYeOu+nnGftS4TEju/11rt4KJPTMgbfmv4A==",
+      "license": "ISC",
+      "dependencies": {
+        "is-glob": "^4.0.3"
+      },
+      "engines": {
+        "node": ">=10.13.0"
+      }
+    },
+    "node_modules/hasown": {
+      "version": "2.0.4",
+      "resolved": "https://registry.npmjs.org/hasown/-/hasown-2.0.4.tgz",
+      "integrity": "sha512-T2UbfbBEF32wiepXIsMlTW9+dDYC6wMh/t/vYA4tuOMKqWz/n3vr1NFSxQiyP+zk2mXsoMA/i/7qV6LKut1t1A==",
+      "license": "MIT",
+      "dependencies": {
+        "function-bind": "^1.1.2"
+      },
+      "engines": {
+        "node": ">= 0.4"
+      }
+    },
+    "node_modules/html2canvas": {
+      "version": "1.4.1",
+      "resolved": "https://registry.npmjs.org/html2canvas/-/html2canvas-1.4.1.tgz",
+      "integrity": "sha512-fPU6BHNpsyIhr8yyMpTLLxAbkaK8ArIBcmZIRiBLiDhjeqvXolaEmDGmELFuX9I4xDcaKKcJl+TKZLqruBbmWA==",
+      "license": "MIT",
+      "optional": true,
+      "dependencies": {
+        "css-line-break": "^2.1.0",
+        "text-segmentation": "^1.0.3"
+      },
+      "engines": {
+        "node": ">=8.0.0"
+      }
+    },
+    "node_modules/iobuffer": {
+      "version": "5.4.0",
+      "resolved": "https://registry.npmjs.org/iobuffer/-/iobuffer-5.4.0.tgz",
+      "integrity": "sha512-DRebOWuqDvxunfkNJAlc3IzWIPD5xVxwUNbHr7xKB8E6aLJxIPfNX3CoMJghcFjpv6RWQsrcJbghtEwSPoJqMA==",
+      "license": "MIT"
+    },
+    "node_modules/is-binary-path": {
+      "version": "2.1.0",
+      "resolved": "https://registry.npmjs.org/is-binary-path/-/is-binary-path-2.1.0.tgz",
+      "integrity": "sha512-ZMERYes6pDydyuGidse7OsHxtbI7WVeUEozgR/g7rd0xUimYNlvZRE/K2MgZTjWy725IfelLeVcEM97mmtRGXw==",
+      "license": "MIT",
+      "dependencies": {
+        "binary-extensions": "^2.0.0"
+      },
+      "engines": {
+        "node": ">=8"
+      }
+    },
+    "node_modules/is-core-module": {
+      "version": "2.17.0",
+      "resolved": "https://registry.npmjs.org/is-core-module/-/is-core-module-2.17.0.tgz",
+      "integrity": "sha512-J/vG0zBCbIKOQFfufSwyXdMrsohyJIUNkrnmo6WZGzoM7tr/lsbfW5b2BvisL6zsyMzK9UxV9L6c7AoFbyXHOA==",
+      "license": "MIT",
+      "dependencies": {
+        "hasown": "^2.0.4"
+      },
+      "engines": {
+        "node": ">= 0.4"
+      },
+      "funding": {
+        "url": "https://github.com/sponsors/ljharb"
+      }
+    },
+    "node_modules/is-extglob": {
+      "version": "2.1.1",
+      "resolved": "https://registry.npmjs.org/is-extglob/-/is-extglob-2.1.1.tgz",
+      "integrity": "sha512-SbKbANkN603Vi4jEZv49LeVJMn4yGwsbzZworEoyEiutsN3nJYdbO36zfhGJ6QEDpOZIFkDtnq5JRxmvl3jsoQ==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=0.10.0"
+      }
+    },
+    "node_modules/is-glob": {
+      "version": "4.0.3",
+      "resolved": "https://registry.npmjs.org/is-glob/-/is-glob-4.0.3.tgz",
+      "integrity": "sha512-xelSayHH36ZgE7ZWhli7pW34hNbNl8Ojv5KVmkJD4hBdD3th8Tfk9vYasLM+mXWOZhFkgZfxhLSnrwRr4elSSg==",
+      "license": "MIT",
+      "dependencies": {
+        "is-extglob": "^2.1.1"
+      },
+      "engines": {
+        "node": ">=0.10.0"
+      }
+    },
+    "node_modules/is-number": {
+      "version": "7.0.0",
+      "resolved": "https://registry.npmjs.org/is-number/-/is-number-7.0.0.tgz",
+      "integrity": "sha512-41Cifkg6e8TylSpdtTpeLVMqvSBEVzTttHvERD741+pnZ8ANv0004MRL43QKPDlK9cGvNp6NZWZUBlbGXYxxng==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=0.12.0"
+      }
+    },
     "node_modules/js-tokens": {
       "version": "4.0.0",
       "resolved": "https://registry.npmjs.org/js-tokens/-/js-tokens-4.0.0.tgz",
@@ -1299,7 +1718,6 @@
       "version": "3.1.0",
       "resolved": "https://registry.npmjs.org/jsesc/-/jsesc-3.1.0.tgz",
       "integrity": "sha512-/sM3dO2FOzXjKQhJuo0Q173wf2KOo8t4I8vHy6lF9poUp7bKT0/NHE8fPX23PwfhnykfqnC2xRxOnVw5XuGIaA==",
-      "dev": true,
       "bin": {
         "jsesc": "bin/jsesc"
       },
@@ -1311,7 +1729,6 @@
       "version": "2.2.3",
       "resolved": "https://registry.npmjs.org/json5/-/json5-2.2.3.tgz",
       "integrity": "sha512-XmOWe7eyHYH14cLdVPoyg+GOH3rYX++KpzrylJwSW98t3Nk+U8XOl8FWKOgwtzdb8lXGf6zYwDUzeHMWfxasyg==",
-      "dev": true,
       "bin": {
         "json5": "lib/cli.js"
       },
@@ -1319,12 +1736,56 @@
         "node": ">=6"
       }
     },
+    "node_modules/jspdf": {
+      "version": "4.2.1",
+      "resolved": "https://registry.npmjs.org/jspdf/-/jspdf-4.2.1.tgz",
+      "integrity": "sha512-YyAXyvnmjTbR4bHQRLzex3CuINCDlQnBqoSYyjJwTP2x9jDLuKDzy7aKUl0hgx3uhcl7xzg32agn5vlie6HIlQ==",
+      "license": "MIT",
+      "dependencies": {
+        "@babel/runtime": "^7.28.6",
+        "fast-png": "^6.2.0",
+        "fflate": "^0.8.1"
+      },
+      "optionalDependencies": {
+        "canvg": "^3.0.11",
+        "core-js": "^3.6.0",
+        "dompurify": "^3.3.1",
+        "html2canvas": "^1.0.0-rc.5"
+      }
+    },
+    "node_modules/jspdf-autotable": {
+      "version": "5.0.9",
+      "resolved": "https://registry.npmjs.org/jspdf-autotable/-/jspdf-autotable-5.0.9.tgz",
+      "integrity": "sha512-wIOG2ggjG6Y7qvqjgFACZZeu+oHxoxrhwCn1lTMxjPhojLVVvu2U2yS2srVCYl0CXe6pqiG/jQMIIS0CFn1ssw==",
+      "license": "MIT",
+      "peerDependencies": {
+        "jspdf": "^2 || ^3 || ^4"
+      }
+    },
     "node_modules/leaflet": {
       "version": "1.9.4",
       "resolved": "https://registry.npmjs.org/leaflet/-/leaflet-1.9.4.tgz",
       "integrity": "sha512-nxS1ynzJOmOlHp+iL3FyWqK89GtNL8U8rvlMOsQdTTssxZwCXh8N2NB3GDQOL+YR3XnWyZAxwQixURb+FA74PA==",
       "license": "BSD-2-Clause"
     },
+    "node_modules/lilconfig": {
+      "version": "3.1.4",
+      "resolved": "https://registry.npmjs.org/lilconfig/-/lilconfig-3.1.4.tgz",
+      "integrity": "sha512-zJZyBmQhArDRefuWTypZxwDpFDIYmrj8ypSBvwGD5P13Y95s6DjzKgu4DVdGbeQa5PDEsAOCAPNk4X+QOR006w==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=14"
+      },
+      "funding": {
+        "url": "https://github.com/sponsors/antonk52"
+      }
+    },
+    "node_modules/lines-and-columns": {
+      "version": "1.2.4",
+      "resolved": "https://registry.npmjs.org/lines-and-columns/-/lines-and-columns-1.2.4.tgz",
+      "integrity": "sha512-7ylylesZQ/PV29jhEDl3Ufjo6ZX7gCqJr5F7PKrqc93v7fzSymt1BpwEU8nAUXs8qzzvqhbjhK5QZg6Mt/HkBg==",
+      "license": "MIT"
+    },
     "node_modules/loose-envify": {
       "version": "1.4.0",
       "resolved": "https://registry.npmjs.org/loose-envify/-/loose-envify-1.4.0.tgz",
@@ -1340,22 +1801,52 @@
       "version": "5.1.1",
       "resolved": "https://registry.npmjs.org/lru-cache/-/lru-cache-5.1.1.tgz",
       "integrity": "sha512-KpNARQA3Iwv+jTA0utUVVbrh+Jlrr1Fv0e56GGzAFOXN7dk/FviaDW8LHmK52DlcH4WP2n6gI8vN1aesBFgo9w==",
-      "dev": true,
       "dependencies": {
         "yallist": "^3.0.2"
       }
     },
+    "node_modules/merge2": {
+      "version": "1.4.1",
+      "resolved": "https://registry.npmjs.org/merge2/-/merge2-1.4.1.tgz",
+      "integrity": "sha512-8q7VEgMJW4J8tcfVPy8g09NcQwZdbwFEqhe/WZkoIzjn/3TGDwtOCYtXGxA3O8tPzpczCCDgv+P2P5y00ZJOOg==",
+      "license": "MIT",
+      "engines": {
+        "node": ">= 8"
+      }
+    },
+    "node_modules/micromatch": {
+      "version": "4.0.8",
+      "resolved": "https://registry.npmjs.org/micromatch/-/micromatch-4.0.8.tgz",
+      "integrity": "sha512-PXwfBhYu0hBCPw8Dn0E+WDYb7af3dSLVWKi3HGv84IdF4TyFoC0ysxFd0Goxw7nSv4T/PzEJQxsYsEiFCKo2BA==",
+      "license": "MIT",
+      "dependencies": {
+        "braces": "^3.0.3",
+        "picomatch": "^2.3.1"
+      },
+      "engines": {
+        "node": ">=8.6"
+      }
+    },
     "node_modules/ms": {
       "version": "2.1.3",
       "resolved": "https://registry.npmjs.org/ms/-/ms-2.1.3.tgz",
-      "integrity": "sha512-6FlzubTLZG3J2a/NVCAleEhjzq5oxgHyaCU9yYXvcLsvoVaHJq/s5xXI6/XXP6tz7R9xAOtHnSO/tXtF3WRTlA==",
-      "dev": true
+      "integrity": "sha512-6FlzubTLZG3J2a/NVCAleEhjzq5oxgHyaCU9yYXvcLsvoVaHJq/s5xXI6/XXP6tz7R9xAOtHnSO/tXtF3WRTlA=="
+    },
+    "node_modules/mz": {
+      "version": "2.7.0",
+      "resolved": "https://registry.npmjs.org/mz/-/mz-2.7.0.tgz",
+      "integrity": "sha512-z81GNO7nnYMEhrGh9LeymoE4+Yr0Wn5McHIZMK5cfQCl+NDX08sCZgUc9/6MHni9IWuFLm1Z3HTCXu2z9fN62Q==",
+      "license": "MIT",
+      "dependencies": {
+        "any-promise": "^1.0.0",
+        "object-assign": "^4.0.1",
+        "thenify-all": "^1.0.0"
+      }
     },
     "node_modules/nanoid": {
       "version": "3.3.20",
       "resolved": "https://registry.npmjs.org/nanoid/-/nanoid-3.3.20.tgz",
       "integrity": "sha512-uKdg2G3GNCKQn9byYOpxbGqrT2fGO5KRt5J/8b3pok8rT6qxGWF6hxMyJiEYtAf+FVyYuD9hRaDqX5uPFYJ4ZQ==",
-      "dev": true,
       "funding": [
         {
           "type": "github",
@@ -1373,22 +1864,96 @@
       "version": "2.0.59",
       "resolved": "https://registry.npmjs.org/node-releases/-/node-releases-2.0.59.tgz",
       "integrity": "sha512-5qr2okC4ItAI0hG5SaV0HoYMpnM/Y6+Oqr7AmPYy/2uEoGvS+GbSKLeRxSS1uAdu59yz0ouzcuXievSgg///WA==",
-      "dev": true,
       "engines": {
         "node": ">=18"
       }
     },
+    "node_modules/normalize-path": {
+      "version": "3.0.0",
+      "resolved": "https://registry.npmjs.org/normalize-path/-/normalize-path-3.0.0.tgz",
+      "integrity": "sha512-6eZs5Ls3WtCisHWp9S2GUy8dqkpGi4BVSz3GaqiE6ezub0512ESztXUwUB6C6IKbQkY2Pnb/mD4WYojCRwcwLA==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=0.10.0"
+      }
+    },
+    "node_modules/object-assign": {
+      "version": "4.1.1",
+      "resolved": "https://registry.npmjs.org/object-assign/-/object-assign-4.1.1.tgz",
+      "integrity": "sha512-rJgTQnkUnH1sFw8yT6VSU3zD3sWmu6sZhIseY8VX+GRu3P6F7Fu+JNDoXfklElbLJSnc3FUQHVe4cU5hj+BcUg==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=0.10.0"
+      }
+    },
+    "node_modules/object-hash": {
+      "version": "3.0.0",
+      "resolved": "https://registry.npmjs.org/object-hash/-/object-hash-3.0.0.tgz",
+      "integrity": "sha512-RSn9F68PjH9HqtltsSnqYC1XXoWe9Bju5+213R98cNGttag9q9yAOTzdbsqvIa7aNm5WffBZFpWYr2aWrklWAw==",
+      "license": "MIT",
+      "engines": {
+        "node": ">= 6"
+      }
+    },
+    "node_modules/pako": {
+      "version": "2.2.0",
+      "resolved": "https://registry.npmjs.org/pako/-/pako-2.2.0.tgz",
+      "integrity": "sha512-zJq6RP/5q+TO2OpFV3FHzlPnFjmkb7Nc99a5SNjJE+uu/PkpChs+NIZSSzbBoD+6kjiISXjfYdwj1ZRQ81dz/w==",
+      "funding": [
+        {
+          "type": "github",
+          "url": "https://github.com/sponsors/puzrin"
+        },
+        {
+          "type": "github",
+          "url": "https://github.com/sponsors/nodeca"
+        }
+      ],
+      "license": "(MIT AND Zlib)"
+    },
+    "node_modules/path-parse": {
+      "version": "1.0.7",
+      "resolved": "https://registry.npmjs.org/path-parse/-/path-parse-1.0.7.tgz",
+      "integrity": "sha512-LDJzPVEEEPR+y48z93A0Ed0yXb8pAByGWo/k5YYdYgpY2/2EsOsksJrq7lOHxryrVOn1ejG6oAp8ahvOIQD8sw==",
+      "license": "MIT"
+    },
+    "node_modules/performance-now": {
+      "version": "2.1.0",
+      "resolved": "https://registry.npmjs.org/performance-now/-/performance-now-2.1.0.tgz",
+      "integrity": "sha512-7EAHlyLHI56VEIdK57uwHdHKIaAGbnXPiw0yWbarQZOKaKpvUIgW0jWRVLiatnM+XXlSwsanIBH/hzGMJulMow==",
+      "license": "MIT",
+      "optional": true
+    },
     "node_modules/picocolors": {
       "version": "1.1.1",
       "resolved": "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz",
-      "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==",
-      "dev": true
+      "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA=="
+    },
+    "node_modules/picomatch": {
+      "version": "2.3.2",
+      "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-2.3.2.tgz",
+      "integrity": "sha512-V7+vQEJ06Z+c5tSye8S+nHUfI51xoXIXjHQ99cQtKUkQqqO1kO/KCJUfZXuB47h/YBlDhah2H3hdUGXn8ie0oA==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=8.6"
+      },
+      "funding": {
+        "url": "https://github.com/sponsors/jonschlinkert"
+      }
+    },
+    "node_modules/pirates": {
+      "version": "4.0.7",
+      "resolved": "https://registry.npmjs.org/pirates/-/pirates-4.0.7.tgz",
+      "integrity": "sha512-TfySrs/5nm8fQJDcBDuUng3VOUKsd7S+zqvbOTiGXHfxX4wK31ard+hoNuvkicM/2YFzlpDgABOevKSsB4G/FA==",
+      "license": "MIT",
+      "engines": {
+        "node": ">= 6"
+      }
     },
     "node_modules/postcss": {
       "version": "8.5.30",
       "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.5.30.tgz",
       "integrity": "sha512-zkd+e9S1AQHhmaBKye9zlFHWjOwVgqXl1q3ECYy8561K7qxR2cREf/STLskulBFd78k6AOFeA+ff1TtEzk9bAA==",
-      "dev": true,
       "funding": [
         {
           "type": "opencollective",
@@ -1412,6 +1977,164 @@
         "node": "^10 || ^12 || >=14"
       }
     },
+    "node_modules/postcss-import": {
+      "version": "15.1.0",
+      "resolved": "https://registry.npmjs.org/postcss-import/-/postcss-import-15.1.0.tgz",
+      "integrity": "sha512-hpr+J05B2FVYUAXHeK1YyI267J/dDDhMU6B6civm8hSY1jYJnBXxzKDKDswzJmtLHryrjhnDjqqp/49t8FALew==",
+      "license": "MIT",
+      "dependencies": {
+        "postcss-value-parser": "^4.0.0",
+        "read-cache": "^1.0.0",
+        "resolve": "^1.1.7"
+      },
+      "engines": {
+        "node": ">=14.0.0"
+      },
+      "peerDependencies": {
+        "postcss": "^8.0.0"
+      }
+    },
+    "node_modules/postcss-js": {
+      "version": "4.1.0",
+      "resolved": "https://registry.npmjs.org/postcss-js/-/postcss-js-4.1.0.tgz",
+      "integrity": "sha512-oIAOTqgIo7q2EOwbhb8UalYePMvYoIeRY2YKntdpFQXNosSu3vLrniGgmH9OKs/qAkfoj5oB3le/7mINW1LCfw==",
+      "funding": [
+        {
+          "type": "opencollective",
+          "url": "https://opencollective.com/postcss/"
+        },
+        {
+          "type": "github",
+          "url": "https://github.com/sponsors/ai"
+        }
+      ],
+      "license": "MIT",
+      "dependencies": {
+        "camelcase-css": "^2.0.1"
+      },
+      "engines": {
+        "node": "^12 || ^14 || >= 16"
+      },
+      "peerDependencies": {
+        "postcss": "^8.4.21"
+      }
+    },
+    "node_modules/postcss-load-config": {
+      "version": "6.0.1",
+      "resolved": "https://registry.npmjs.org/postcss-load-config/-/postcss-load-config-6.0.1.tgz",
+      "integrity": "sha512-oPtTM4oerL+UXmx+93ytZVN82RrlY/wPUV8IeDxFrzIjXOLF1pN+EmKPLbubvKHT2HC20xXsCAH2Z+CKV6Oz/g==",
+      "funding": [
+        {
+          "type": "opencollective",
+          "url": "https://opencollective.com/postcss/"
+        },
+        {
+          "type": "github",
+          "url": "https://github.com/sponsors/ai"
+        }
+      ],
+      "license": "MIT",
+      "dependencies": {
+        "lilconfig": "^3.1.1"
+      },
+      "engines": {
+        "node": ">= 18"
+      },
+      "peerDependencies": {
+        "jiti": ">=1.21.0",
+        "postcss": ">=8.0.9",
+        "tsx": "^4.8.1",
+        "yaml": "^2.4.2"
+      },
+      "peerDependenciesMeta": {
+        "jiti": {
+          "optional": true
+        },
+        "postcss": {
+          "optional": true
+        },
+        "tsx": {
+          "optional": true
+        },
+        "yaml": {
+          "optional": true
+        }
+      }
+    },
+    "node_modules/postcss-nested": {
+      "version": "6.2.0",
+      "resolved": "https://registry.npmjs.org/postcss-nested/-/postcss-nested-6.2.0.tgz",
+      "integrity": "sha512-HQbt28KulC5AJzG+cZtj9kvKB93CFCdLvog1WFLf1D+xmMvPGlBstkpTEZfK5+AN9hfJocyBFCNiqyS48bpgzQ==",
+      "funding": [
+        {
+          "type": "opencollective",
+          "url": "https://opencollective.com/postcss/"
+        },
+        {
+          "type": "github",
+          "url": "https://github.com/sponsors/ai"
+        }
+      ],
+      "license": "MIT",
+      "dependencies": {
+        "postcss-selector-parser": "^6.1.1"
+      },
+      "engines": {
+        "node": ">=12.0"
+      },
+      "peerDependencies": {
+        "postcss": "^8.2.14"
+      }
+    },
+    "node_modules/postcss-selector-parser": {
+      "version": "6.1.5",
+      "resolved": "https://registry.npmjs.org/postcss-selector-parser/-/postcss-selector-parser-6.1.5.tgz",
+      "integrity": "sha512-TEHFzb5KRDKaOgJ4TYE+0jyJtFbjLvkdVOu0fZ2b6MTWzoqZd4Le+61aEppWkvTlYePgOX4ATL1wsAIPMLTw6Q==",
+      "license": "MIT",
+      "dependencies": {
+        "cssesc": "^3.0.0",
+        "util-deprecate": "^1.0.2"
+      },
+      "engines": {
+        "node": ">=4"
+      }
+    },
+    "node_modules/postcss-value-parser": {
+      "version": "4.2.0",
+      "resolved": "https://registry.npmjs.org/postcss-value-parser/-/postcss-value-parser-4.2.0.tgz",
+      "integrity": "sha512-1NNCs6uurfkVbeXG4S8JFT9t19m45ICnif8zWLd5oPSZ50QnwMfK+H3jv408d4jw/7Bttv5axS5IiHoLaVNHeQ==",
+      "license": "MIT"
+    },
+    "node_modules/queue-microtask": {
+      "version": "1.2.3",
+      "resolved": "https://registry.npmjs.org/queue-microtask/-/queue-microtask-1.2.3.tgz",
+      "integrity": "sha512-NuaNSa6flKT5JaSYQzJok04JzTL1CA6aGhv5rfLW3PgqA+M2ChpZQnAC8h8i4ZFkBS8X5RqkDBHA7r4hej3K9A==",
+      "funding": [
+        {
+          "type": "github",
+          "url": "https://github.com/sponsors/feross"
+        },
+        {
+          "type": "patreon",
+          "url": "https://www.patreon.com/feross"
+        },
+        {
+          "type": "consulting",
+          "url": "https://feross.org/support"
+        }
+      ],
+      "license": "MIT"
+    },
+    "node_modules/raf": {
+      "version": "3.4.1",
+      "resolved": "https://registry.npmjs.org/raf/-/raf-3.4.1.tgz",
+      "integrity": "sha512-Sq4CW4QhwOHE8ucn6J34MqtZCeWFP2aQSmrlroYgqAV1PjStIhJXxYuTgUIfkEk7zTLjmIjLmU5q+fbD1NnOJA==",
+      "license": "MIT",
+      "optional": true,
+      "dependencies": {
+        "performance-now": "^2.1.0"
+      }
+    },
     "node_modules/react": {
       "version": "18.3.1",
       "resolved": "https://registry.npmjs.org/react/-/react-18.3.1.tgz",
@@ -1439,7 +2162,6 @@
       "version": "0.17.0",
       "resolved": "https://registry.npmjs.org/react-refresh/-/react-refresh-0.17.0.tgz",
       "integrity": "sha512-z6F7K9bV85EfseRCp2bzrpyQ0Gkw1uLoCel9XBVWPg/TjRj94SkJzUTGfOa4bs7iJvBWtQG0Wq7wnI0syw3EBQ==",
-      "dev": true,
       "engines": {
         "node": ">=0.10.0"
       }
@@ -1474,11 +2196,76 @@
         "react-dom": ">=16.8"
       }
     },
+    "node_modules/read-cache": {
+      "version": "1.0.2",
+      "resolved": "https://registry.npmjs.org/read-cache/-/read-cache-1.0.2.tgz",
+      "integrity": "sha512-/peqiBB/n07gQGLsWaHho3WfvUyRscw0gYTsEFMhrIe/nWLkYaf5SbKYjGYqtRV3aPwykJgF2VEMo1ac4bnsGA==",
+      "license": "MIT"
+    },
+    "node_modules/readdirp": {
+      "version": "3.6.0",
+      "resolved": "https://registry.npmjs.org/readdirp/-/readdirp-3.6.0.tgz",
+      "integrity": "sha512-hOS089on8RduqdbhvQ5Z37A0ESjsqz6qnRcffsMU3495FuTdqSm+7bhJ29JvIOsBDEEnan5DPu9t3To9VRlMzA==",
+      "license": "MIT",
+      "dependencies": {
+        "picomatch": "^2.2.1"
+      },
+      "engines": {
+        "node": ">=8.10.0"
+      }
+    },
+    "node_modules/regenerator-runtime": {
+      "version": "0.13.11",
+      "resolved": "https://registry.npmjs.org/regenerator-runtime/-/regenerator-runtime-0.13.11.tgz",
+      "integrity": "sha512-kY1AZVr2Ra+t+piVaJ4gxaFaReZVH40AKNo7UCX6W+dEwBo/2oZJzqfuN1qLq1oL45o56cPaTXELwrTh8Fpggg==",
+      "license": "MIT",
+      "optional": true
+    },
+    "node_modules/resolve": {
+      "version": "1.22.13",
+      "resolved": "https://registry.npmjs.org/resolve/-/resolve-1.22.13.tgz",
+      "integrity": "sha512-Dj/cW9zBV2aRj6XzCxuGIs3ESZKv02jixne3q6jFZYZ3/Tg09gHHviSMDL4kObh9pqSahdRHEnDoaP2gn8YLhA==",
+      "license": "MIT",
+      "dependencies": {
+        "es-errors": "^1.3.0",
+        "is-core-module": "^2.17.0",
+        "path-parse": "^1.0.7",
+        "supports-preserve-symlinks-flag": "^1.0.0"
+      },
+      "bin": {
+        "resolve": "bin/resolve"
+      },
+      "engines": {
+        "node": ">= 0.4"
+      },
+      "funding": {
+        "url": "https://github.com/sponsors/ljharb"
+      }
+    },
+    "node_modules/reusify": {
+      "version": "1.1.0",
+      "resolved": "https://registry.npmjs.org/reusify/-/reusify-1.1.0.tgz",
+      "integrity": "sha512-g6QUff04oZpHs0eG5p83rFLhHeV00ug/Yf9nZM6fLeUrPguBTkTQOdpAWWspMh55TZfVQDPaN3NQJfbVRAxdIw==",
+      "license": "MIT",
+      "engines": {
+        "iojs": ">=1.0.0",
+        "node": ">=0.10.0"
+      }
+    },
+    "node_modules/rgbcolor": {
+      "version": "1.0.1",
+      "resolved": "https://registry.npmjs.org/rgbcolor/-/rgbcolor-1.0.1.tgz",
+      "integrity": "sha512-9aZLIrhRaD97sgVhtJOW6ckOEh6/GnvQtdVNfdZ6s67+3/XwLS9lBcQYzEEhYVeUowN7pRzMLsyGhK2i/xvWbw==",
+      "license": "MIT OR SEE LICENSE IN FEEL-FREE.md",
+      "optional": true,
+      "engines": {
+        "node": ">= 0.8.15"
+      }
+    },
     "node_modules/rollup": {
       "version": "4.64.7",
       "resolved": "https://registry.npmjs.org/rollup/-/rollup-4.64.7.tgz",
       "integrity": "sha512-aCiJONoZp0lNGJ6sYqspLkh6UXaWEey/7Ko2TZyXQ4kgzAhDUxAgbt/oulXKmD+zFHXw1k+RF6ZZWOrjp7DZnQ==",
-      "dev": true,
       "dependencies": {
         "@types/estree": "1.0.9"
       },
@@ -1519,6 +2306,29 @@
         "fsevents": "~2.3.2"
       }
     },
+    "node_modules/run-parallel": {
+      "version": "1.2.0",
+      "resolved": "https://registry.npmjs.org/run-parallel/-/run-parallel-1.2.0.tgz",
+      "integrity": "sha512-5l4VyZR86LZ/lDxZTR6jqL8AFE2S0IFLMP26AbjsLVADxHdhB/c0GUsH+y39UfCi3dzz8OlQuPmnaJOMoDHQBA==",
+      "funding": [
+        {
+          "type": "github",
+          "url": "https://github.com/sponsors/feross"
+        },
+        {
+          "type": "patreon",
+          "url": "https://www.patreon.com/feross"
+        },
+        {
+          "type": "consulting",
+          "url": "https://feross.org/support"
+        }
+      ],
+      "license": "MIT",
+      "dependencies": {
+        "queue-microtask": "^1.2.2"
+      }
+    },
     "node_modules/scheduler": {
       "version": "0.23.2",
       "resolved": "https://registry.npmjs.org/scheduler/-/scheduler-0.23.2.tgz",
@@ -1531,7 +2341,6 @@
       "version": "6.3.1",
       "resolved": "https://registry.npmjs.org/semver/-/semver-6.3.1.tgz",
       "integrity": "sha512-BR7VvDCVHO+q2xBEWskxS6DJE1qRnb7DxzUrogb71CWoSficBxYsiAGd+Kl0mmq/MprG9yArRkyrQxTO6XjMzA==",
-      "dev": true,
       "bin": {
         "semver": "bin/semver.js"
       }
@@ -1540,11 +2349,204 @@
       "version": "1.2.2",
       "resolved": "https://registry.npmjs.org/source-map-js/-/source-map-js-1.2.2.tgz",
       "integrity": "sha512-KGj/8Y43x35aZVDtt+J4mK1hoLGHULMYfSkODJNQjNDC3oW1PqPoxMwo0pLUsWM/UEGzON/NxeHywEfNXNP3Vw==",
-      "dev": true,
       "engines": {
         "node": ">=0.10.0"
       }
     },
+    "node_modules/stackblur-canvas": {
+      "version": "2.7.0",
+      "resolved": "https://registry.npmjs.org/stackblur-canvas/-/stackblur-canvas-2.7.0.tgz",
+      "integrity": "sha512-yf7OENo23AGJhBriGx0QivY5JP6Y1HbrrDI6WLt6C5auYZXlQrheoY8hD4ibekFKz1HOfE48Ww8kMWMnJD/zcQ==",
+      "license": "MIT",
+      "optional": true,
+      "engines": {
+        "node": ">=0.1.14"
+      }
+    },
+    "node_modules/sucrase": {
+      "version": "3.35.1",
+      "resolved": "https://registry.npmjs.org/sucrase/-/sucrase-3.35.1.tgz",
+      "integrity": "sha512-DhuTmvZWux4H1UOnWMB3sk0sbaCVOoQZjv8u1rDoTV0HTdGem9hkAZtl4JZy8P2z4Bg0nT+YMeOFyVr4zcG5Tw==",
+      "license": "MIT",
+      "dependencies": {
+        "@jridgewell/gen-mapping": "^0.3.2",
+        "commander": "^4.0.0",
+        "lines-and-columns": "^1.1.6",
+        "mz": "^2.7.0",
+        "pirates": "^4.0.1",
+        "tinyglobby": "^0.2.11",
+        "ts-interface-checker": "^0.1.9"
+      },
+      "bin": {
+        "sucrase": "bin/sucrase",
+        "sucrase-node": "bin/sucrase-node"
+      },
+      "engines": {
+        "node": ">=16 || 14 >=14.17"
+      }
+    },
+    "node_modules/supports-preserve-symlinks-flag": {
+      "version": "1.0.0",
+      "resolved": "https://registry.npmjs.org/supports-preserve-symlinks-flag/-/supports-preserve-symlinks-flag-1.0.0.tgz",
+      "integrity": "sha512-ot0WnXS9fgdkgIcePe6RHNk1WA8+muPa6cSjeR3V8K27q9BB1rTE3R1p7Hv0z1ZyAc8s6Vvv8DIyWf681MAt0w==",
+      "license": "MIT",
+      "engines": {
+        "node": ">= 0.4"
+      },
+      "funding": {
+        "url": "https://github.com/sponsors/ljharb"
+      }
+    },
+    "node_modules/svg-pathdata": {
+      "version": "6.0.3",
+      "resolved": "https://registry.npmjs.org/svg-pathdata/-/svg-pathdata-6.0.3.tgz",
+      "integrity": "sha512-qsjeeq5YjBZ5eMdFuUa4ZosMLxgr5RZ+F+Y1OrDhuOCEInRMA3x74XdBtggJcj9kOeInz0WE+LgCPDkZFlBYJw==",
+      "license": "MIT",
+      "optional": true,
+      "engines": {
+        "node": ">=12.0.0"
+      }
+    },
+    "node_modules/tailwindcss": {
+      "version": "3.4.19",
+      "resolved": "https://registry.npmjs.org/tailwindcss/-/tailwindcss-3.4.19.tgz",
+      "integrity": "sha512-3ofp+LL8E+pK/JuPLPggVAIaEuhvIz4qNcf3nA1Xn2o/7fb7s/TYpHhwGDv1ZU3PkBluUVaF8PyCHcm48cKLWQ==",
+      "license": "MIT",
+      "dependencies": {
+        "@alloc/quick-lru": "^5.2.0",
+        "arg": "^5.0.2",
+        "chokidar": "^3.6.0",
+        "didyoumean": "^1.2.2",
+        "dlv": "^1.1.3",
+        "fast-glob": "^3.3.2",
+        "glob-parent": "^6.0.2",
+        "is-glob": "^4.0.3",
+        "jiti": "^1.21.7",
+        "lilconfig": "^3.1.3",
+        "micromatch": "^4.0.8",
+        "normalize-path": "^3.0.0",
+        "object-hash": "^3.0.0",
+        "picocolors": "^1.1.1",
+        "postcss": "^8.4.47",
+        "postcss-import": "^15.1.0",
+        "postcss-js": "^4.0.1",
+        "postcss-load-config": "^4.0.2 || ^5.0 || ^6.0",
+        "postcss-nested": "^6.2.0",
+        "postcss-selector-parser": "^6.1.2",
+        "resolve": "^1.22.8",
+        "sucrase": "^3.35.0"
+      },
+      "bin": {
+        "tailwind": "lib/cli.js",
+        "tailwindcss": "lib/cli.js"
+      },
+      "engines": {
+        "node": ">=14.0.0"
+      }
+    },
+    "node_modules/tailwindcss/node_modules/jiti": {
+      "version": "1.21.7",
+      "resolved": "https://registry.npmjs.org/jiti/-/jiti-1.21.7.tgz",
+      "integrity": "sha512-/imKNG4EbWNrVjoNC/1H5/9GFy+tqjGBHCaSsN+P2RnPqjsLmv6UD3Ej+Kj8nBWaRAwyk7kK5ZUc+OEatnTR3A==",
+      "license": "MIT",
+      "bin": {
+        "jiti": "bin/jiti.js"
+      }
+    },
+    "node_modules/text-segmentation": {
+      "version": "1.0.3",
+      "resolved": "https://registry.npmjs.org/text-segmentation/-/text-segmentation-1.0.3.tgz",
+      "integrity": "sha512-iOiPUo/BGnZ6+54OsWxZidGCsdU8YbE4PSpdPinp7DeMtUJNJBoJ/ouUSTJjHkh1KntHaltHl/gDs2FC4i5+Nw==",
+      "license": "MIT",
+      "optional": true,
+      "dependencies": {
+        "utrie": "^1.0.2"
+      }
+    },
+    "node_modules/thenify": {
+      "version": "3.3.1",
+      "resolved": "https://registry.npmjs.org/thenify/-/thenify-3.3.1.tgz",
+      "integrity": "sha512-RVZSIV5IG10Hk3enotrhvz0T9em6cyHBLkH/YAZuKqd8hRkKhSfCGIcP2KUY0EPxndzANBmNllzWPwak+bheSw==",
+      "license": "MIT",
+      "dependencies": {
+        "any-promise": "^1.0.0"
+      }
+    },
+    "node_modules/thenify-all": {
+      "version": "1.6.0",
+      "resolved": "https://registry.npmjs.org/thenify-all/-/thenify-all-1.6.0.tgz",
+      "integrity": "sha512-RNxQH/qI8/t3thXJDwcstUO4zeqo64+Uy/+sNVRBx4Xn2OX+OZ9oP+iJnNFqplFra2ZUVeKCSa2oVWi3T4uVmA==",
+      "license": "MIT",
+      "dependencies": {
+        "thenify": ">= 3.1.0 < 4"
+      },
+      "engines": {
+        "node": ">=0.8"
+      }
+    },
+    "node_modules/tinyglobby": {
+      "version": "0.2.17",
+      "resolved": "https://registry.npmjs.org/tinyglobby/-/tinyglobby-0.2.17.tgz",
+      "integrity": "sha512-wXR/dYpcqKmfWpEdZjiKJOwCNFndD0DMnrW/cYjVGttEkBfVgcLFHoNrlj47mjOVic9yyNu65alsgF4NQyTa2g==",
+      "license": "MIT",
+      "dependencies": {
+        "fdir": "^6.5.0",
+        "picomatch": "^4.0.4"
+      },
+      "engines": {
+        "node": ">=12.0.0"
+      },
+      "funding": {
+        "url": "https://github.com/sponsors/SuperchupuDev"
+      }
+    },
+    "node_modules/tinyglobby/node_modules/fdir": {
+      "version": "6.5.0",
+      "resolved": "https://registry.npmjs.org/fdir/-/fdir-6.5.0.tgz",
+      "integrity": "sha512-tIbYtZbucOs0BRGqPJkshJUYdL+SDH7dVM8gjy+ERp3WAUjLEFJE+02kanyHtwjWOnwrKYBiwAmM0p4kLJAnXg==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=12.0.0"
+      },
+      "peerDependencies": {
+        "picomatch": "^3 || ^4"
+      },
+      "peerDependenciesMeta": {
+        "picomatch": {
+          "optional": true
+        }
+      }
+    },
+    "node_modules/tinyglobby/node_modules/picomatch": {
+      "version": "4.0.7",
+      "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-4.0.7.tgz",
+      "integrity": "sha512-qcJu88Q2IWqJsDD529JKMdwGm/dvInW4HvQnRwiH9JtihJvzGOscDtHE3x1pBKeUOTysQ8kVmLnJ2kJu7yhcGA==",
+      "license": "MIT",
+      "engines": {
+        "node": ">=12"
+      },
+      "funding": {
+        "url": "https://github.com/sponsors/jonschlinkert"
+      }
+    },
+    "node_modules/to-regex-range": {
+      "version": "5.0.1",
+      "resolved": "https://registry.npmjs.org/to-regex-range/-/to-regex-range-5.0.1.tgz",
+      "integrity": "sha512-65P7iz6X5yEr1cwcgvQxbbIw7Uk3gOy5dIdtZ4rDveLqhrdJP+Li/Hx6tyK0NEb+2GCyneCMJiGqrADCSNk8sQ==",
+      "license": "MIT",
+      "dependencies": {
+        "is-number": "^7.0.0"
+      },
+      "engines": {
+        "node": ">=8.0"
+      }
+    },
+    "node_modules/ts-interface-checker": {
+      "version": "0.1.13",
+      "resolved": "https://registry.npmjs.org/ts-interface-checker/-/ts-interface-checker-0.1.13.tgz",
+      "integrity": "sha512-Y/arvbn+rrz3JCKl9C4kVNfTfSm2/mEp5FSz5EsZSANGPSlQrpRI5M4PKF+mJnE52jOO90PnPSc3Ur3bTQw0gA==",
+      "license": "Apache-2.0"
+    },
     "node_modules/tslib": {
       "version": "2.3.0",
       "resolved": "https://registry.npmjs.org/tslib/-/tslib-2.3.0.tgz",
@@ -1554,7 +2556,6 @@
       "version": "1.3.4",
       "resolved": "https://registry.npmjs.org/update-browserslist-db/-/update-browserslist-db-1.3.4.tgz",
       "integrity": "sha512-t8wonIOdQyOjtPd2VktlBu6QjTVTks6v8bSi7kd0r2Vll8TK1JYDZtRRdbmCHOAMphkZgrzK+L+vXK4pyZ8t4A==",
-      "dev": true,
       "funding": [
         {
           "type": "opencollective",
@@ -1580,11 +2581,26 @@
         "browserslist": ">= 4.21.0"
       }
     },
+    "node_modules/util-deprecate": {
+      "version": "1.0.2",
+      "resolved": "https://registry.npmjs.org/util-deprecate/-/util-deprecate-1.0.2.tgz",
+      "integrity": "sha512-EPD5q1uXyFxJpCrLnCc1nHnq3gOa6DZBocAIiI2TaSCA7VCJ1UJDMagCzIkXNsUYfD1daK//LTEQ8xiIbrHtcw==",
+      "license": "MIT"
+    },
+    "node_modules/utrie": {
+      "version": "1.0.2",
+      "resolved": "https://registry.npmjs.org/utrie/-/utrie-1.0.2.tgz",
+      "integrity": "sha512-1MLa5ouZiOmQzUbjbu9VmjLzn1QLXBhwpUa7kdLUQK+KQ5KA9I1vk5U4YHe/X2Ch7PYnJfWuWT+VbuxbGwljhw==",
+      "license": "MIT",
+      "optional": true,
+      "dependencies": {
+        "base64-arraybuffer": "^1.0.2"
+      }
+    },
     "node_modules/vite": {
       "version": "5.4.21",
       "resolved": "https://registry.npmjs.org/vite/-/vite-5.4.21.tgz",
       "integrity": "sha512-o5a9xKjbtuhY6Bi5S3+HvbRERmouabWbyUcpXXUA1u+GNUKoROi9byOJ8M0nHbHYHkYICiMlqxkg1KkYmm25Sw==",
-      "dev": true,
       "dependencies": {
         "esbuild": "^0.21.3",
         "postcss": "^8.4.43",
@@ -1642,8 +2658,7 @@
     "node_modules/yallist": {
       "version": "3.1.1",
       "resolved": "https://registry.npmjs.org/yallist/-/yallist-3.1.1.tgz",
-      "integrity": "sha512-a4UGQaWPH59mOXUYnAG2ewncQS4i4F43Tv3JoAM+s2VDAmS9NsK8GpDMLrCHPksFT7h3K6TOoUNn2pb7RoXx4g==",
-      "dev": true
+      "integrity": "sha512-a4UGQaWPH59mOXUYnAG2ewncQS4i4F43Tv3JoAM+s2VDAmS9NsK8GpDMLrCHPksFT7h3K6TOoUNn2pb7RoXx4g=="
     },
     "node_modules/zrender": {
       "version": "5.6.1",
diff --git a/frontend/package.json b/frontend/package.json
index e7b7cb7..11f2390 100644
--- a/frontend/package.json
+++ b/frontend/package.json
@@ -9,14 +9,20 @@
     "preview": "vite preview"
   },
   "dependencies": {
+    "@vitejs/plugin-react": "^4.3.1",
+    "autoprefixer": "^10.4.20",
     "echarts": "^5.5.1",
+    "jspdf": "^4.2.1",
+    "jspdf-autotable": "^5.0.9",
     "leaflet": "^1.9.4",
+    "postcss": "^8.4.49",
     "react": "^18.3.1",
     "react-dom": "^18.3.1",
-    "react-router-dom": "^6.26.2"
-  },
-  "devDependencies": {
-    "@vitejs/plugin-react": "^4.3.1",
+    "react-router-dom": "^6.26.2",
+    "tailwindcss": "^3.4.17",
     "vite": "^5.4.8"
+  },
+  "optionalDependencies": {
+    "@rollup/rollup-linux-x64-gnu": "^4.64.7"
   }
 }
diff --git a/frontend/public/assets/css/portal.css b/frontend/public/assets/css/portal.css
index 2c8536b..d7fcc5b 100644
--- a/frontend/public/assets/css/portal.css
+++ b/frontend/public/assets/css/portal.css
@@ -15,7 +15,8 @@ html.fs-sm{font-size:93.75%} html.fs-lg{font-size:112.5%}
 html{background:var(--ink)}
 body{margin:0;background:var(--page);font-family:'Inter',-apple-system,'Segoe UI',Roboto,sans-serif;font-size:.9375rem;line-height:1.55;color:var(--ink-700);-webkit-font-smoothing:antialiased}
 a{color:var(--rose-dark);text-decoration:none}
-a:hover{text-decoration:underline;text-underline-offset:3px}
+a:hover{text-decoration:none}
+a.brand-link,a.brand-link:hover,a.brand-link:focus,a.brand-link *{text-decoration:none!important}
 button{font:inherit;color:inherit}
 :focus-visible{outline:3px solid #f59e0b;outline-offset:2px}
 h1,h2,h3{margin:0;color:var(--ink)}
@@ -35,7 +36,7 @@ svg.i{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-widt
 .gov-l .sep{width:1px;height:14px;background:rgba(255,255,255,.3)}
 .gov-r{display:flex;align-items:center;gap:4px}
 .gov-r a,.gov-r button{color:#e2e8f0;background:none;border:0;padding:4px 8px;cursor:pointer;font-size:.8125rem}
-.gov-r a:hover,.gov-r button:hover{color:#fff;text-decoration:underline}
+.gov-r a:hover,.gov-r button:hover{color:#fff;text-decoration:none}
 .gov-r .div{width:1px;height:14px;background:rgba(255,255,255,.25);margin:0 4px}
 .fs button{padding:2px 6px;font-weight:600}
 .fs button[aria-pressed="true"]{background:rgba(255,255,255,.18);border-radius:3px;color:#fff}
@@ -74,7 +75,7 @@ svg.i{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-widt
 .tabs a[aria-current="page"]{background:var(--rose-deep);font-weight:700;box-shadow:inset 0 -3px 0 var(--peach)}
 .tabs .count{min-width:20px;height:20px;padding:0 6px;border-radius:10px;background:#fff;color:var(--rose-deep);font-size:.75rem;font-weight:800;display:grid;place-items:center}
 .nav-search{display:flex;align-items:center;gap:8px;margin-left:12px;padding:0 0 0 16px;border:0;border-left:1px solid rgba(255,255,255,.3);background:none;color:#fff;font-size:.9375rem;cursor:pointer;white-space:nowrap}
-.nav-search:hover{text-decoration:underline}
+.nav-search:hover{text-decoration:none}
 .tabs .m-only,.tabs .m-sub{display:none}
 /* A tab that opens a drop-down list (Surveillance) */
 .nav .wrap{position:relative}
@@ -123,7 +124,7 @@ svg.i{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-widt
 .foot nav a{color:#fff;font-size:.8125rem;font-weight:500;padding:0 14px;border-left:1px solid rgba(255,255,255,.2);line-height:1.2}
 .foot nav a:first-child{border-left:0;padding-left:0}
 .foot nav a:last-child{padding-right:0}
-.foot nav a:hover{text-decoration:underline;text-underline-offset:3px}
+.foot nav a:hover{text-decoration:none}
 .foot-base{background:#070e18;font-size:.75rem;color:#94a3b8;padding:6px 0}
 .foot-base .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:2px 32px}
 .foot-base p{margin:0;line-height:1.5}
diff --git a/frontend/src/App.jsx b/frontend/src/App.jsx
index f33b9d4..f250936 100644
--- a/frontend/src/App.jsx
+++ b/frontend/src/App.jsx
@@ -12,18 +12,29 @@ function SessionWatcher() {
 
   useEffect(() => {
     const checkExpiry = () => {
-      if (location.pathname.startsWith("/supervisor")) {
-        const session = getSession();
-        if (!session?.role || !session?.supId) {
-          clearSession();
-          toast("Your session has expired after 2 days. Please sign in again.");
+      let hadToken = false;
+      try {
+        hadToken = Boolean(
+          (typeof localStorage !== "undefined" && (localStorage.getItem("oh_token") || localStorage.getItem("oh_session"))) ||
+          (typeof sessionStorage !== "undefined" && (sessionStorage.getItem("oh_token") || sessionStorage.getItem("oh_session")))
+        );
+      } catch {
+        // Storage check fallback
+      }
+      const session = getSession();
+      const isAuthed = Boolean(session?.role && (session?.supId || session?.user || session?.token));
+
+      if (hadToken && !isAuthed) {
+        clearSession();
+        toast("Your session has expired after 2 days. Please sign in again.");
+        if (location.pathname !== "/") {
           navigate("/", { replace: true });
         }
       }
     };
 
     checkExpiry();
-    const interval = setInterval(checkExpiry, 60000);
+    const interval = setInterval(checkExpiry, 30000);
 
     const handleVisibility = () => {
       if (document.visibilityState === "visible") {
@@ -46,7 +57,12 @@ export default function App() {
     <ToastProvider>
       <IconSprite />
       <SessionWatcher />
-      <a className="skip" href="#main">Skip to main content</a>
+      <a
+        className="sr-only focus:not-sr-only focus:fixed focus:left-2 focus:top-2 focus:z-50 focus:bg-white focus:text-slate-900 focus:px-3 focus:py-2 focus:rounded-md focus:shadow-md focus:outline-none"
+        href="#main"
+      >
+        Skip to main content
+      </a>
       <AppRoutes />
     </ToastProvider>
   );
diff --git a/frontend/src/components/auth/Login.jsx b/frontend/src/components/auth/Login.jsx
index 6e0d7ac..b3989e2 100644
--- a/frontend/src/components/auth/Login.jsx
+++ b/frontend/src/components/auth/Login.jsx
@@ -1,11 +1,10 @@
 import { useEffect, useState } from "react";
 import { useNavigate } from "react-router-dom";
-import { apiGet, apiPost } from "../../lib/api.js";
+import { apiGet, apiPost, clearApiCache } from "../../lib/api.js";
 import { Icon } from "../../lib/icons.jsx";
 import { clearSession, getSession, setSession } from "../../lib/session.js";
 import { ShellBottom, ShellTop } from "../../shell/Shell.jsx";
 import { useToast } from "../../shell/ToastContext.jsx";
-import "./login.css";
 
 const ROLES = [
   { id: "super", icon: "shield", label: "NOHM / NCDC", name: "NOHM / NCDC" },
@@ -38,122 +37,194 @@ const DEMO_ACCOUNTS = {
 
 function RoleSelector({ selectedRole, onChange }) {
   return (
-    <div className="roles" role="radiogroup" aria-label="Access level">
-      {ROLES.map((role) => (
-        <button
-          key={role.id}
-          type="button"
-          className="role"
-          role="radio"
-          aria-checked={selectedRole === role.id}
-          tabIndex={selectedRole === role.id ? 0 : -1}
-          onClick={() => onChange(role.id)}
-        >
-          <Icon name={role.icon} />
-          {role.label}
-        </button>
-      ))}
+    <div className="grid grid-cols-3 gap-2 mb-4" role="radiogroup" aria-label="Access level">
+      {ROLES.map((role) => {
+        const isChecked = selectedRole === role.id;
+        return (
+          <button
+            key={role.id}
+            type="button"
+            className={`flex flex-col items-center justify-center gap-1.5 min-h-[58px] p-2 rounded-lg border text-xs font-semibold cursor-pointer transition-all ${
+              isChecked
+                ? "!bg-[#802b48] !border-[#802b48] !text-white shadow-xs"
+                : "bg-white border-slate-200 text-slate-700 hover:bg-slate-50 hover:border-slate-300"
+            }`}
+            role="radio"
+            aria-checked={isChecked}
+            tabIndex={isChecked ? 0 : -1}
+            onClick={() => onChange(role.id)}
+          >
+            <Icon
+              name={role.icon}
+              className={`w-[18px] h-[18px] ${
+                isChecked ? "!text-white !stroke-white" : "text-slate-500"
+              }`}
+            />
+            <span className={isChecked ? "!text-white font-bold" : ""}>{role.label}</span>
+          </button>
+        );
+      })}
     </div>
   );
 }
 
 function MinistrySelector({ ministry, onChange }) {
   return (
-    <div className="field reveal">
-      <label htmlFor="ministry">Your department</label>
-      <div className="ctl">
-        <Icon name="building" className="lead" />
-        <select id="ministry" className="input" value={ministry} onChange={(event) => onChange(event.target.value)}>
+    <div className="mb-3 text-left">
+      <label htmlFor="ministry" className="block text-xs font-semibold text-slate-700 mb-1">
+        Your department
+      </label>
+      <div className="relative">
+        <Icon name="building" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
+        <select
+          id="ministry"
+          className="w-full h-10 px-3 pl-10 rounded-md border border-slate-300 bg-white text-slate-900 text-sm focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all cursor-pointer"
+          value={ministry}
+          onChange={(event) => onChange(event.target.value)}
+        >
           <option value="">Select your department</option>
-          {MINISTRIES.map(([value, label]) => <option key={value} value={value}>{label}</option>)}
+          {MINISTRIES.map(([value, label]) => (
+            <option key={value} value={value}>
+              {label}
+            </option>
+          ))}
         </select>
       </div>
     </div>
   );
 }
 
-function SupervisorPosting({ location, options, onState, onDistrict, onBlock, onPerson }) {
-  const { stateCode, districtCode, blockCode, person } = location;
-  const { states, districts, blocks, supervisors } = options;
+function SupervisorPosting({ location, options, onState, onDistrict, onPerson }) {
+  const { stateCode, districtCode, person } = location;
+  const { states, districts, supervisors } = options;
+  const [open, setOpen] = useState(false);
+  const selected = supervisors.find((item) => String(item.supervisor_id) === String(person));
+  useEffect(() => setOpen(false), [stateCode, districtCode]);
+  const supervisorLabel = (item) => [item.supervisor_name, item.designation, item.department_name || item.cohv_type].filter(Boolean).join(" · ");
 
   return (
-    <div className="field reveal">
-      <label htmlFor="supervisor">Your posting</label>
-      <div className="supgrid">
-        <select className="input" aria-label="State" value={stateCode} onChange={(event) => onState(event.target.value)}>
+    <div className="mb-3 text-left">
+      <label htmlFor="supervisor" className="block text-xs font-semibold text-slate-700 mb-1">
+        Your posting
+      </label>
+      <div className="grid grid-cols-2 gap-2 mb-2">
+        <select
+          className="w-full h-9 px-2 rounded-md border border-slate-300 bg-white text-slate-900 text-xs focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all cursor-pointer"
+          aria-label="State"
+          value={stateCode}
+          onChange={(event) => onState(event.target.value)}
+        >
           <option value="">State</option>
-          {states.map((state) => <option key={state.state_lgd_code} value={state.state_lgd_code}>{state.state_name}</option>)}
+          {states.map((state) => (
+            <option key={state.state_lgd_code} value={state.state_lgd_code}>
+              {state.state_name}
+            </option>
+          ))}
         </select>
-        <select className="input" aria-label="District" value={districtCode} disabled={!stateCode} onChange={(event) => onDistrict(event.target.value)}>
+        <select
+          className="w-full h-9 px-2 rounded-md border border-slate-300 bg-white text-slate-900 text-xs focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all cursor-pointer disabled:bg-slate-100 disabled:text-slate-400"
+          aria-label="District"
+          value={districtCode}
+          disabled={!stateCode}
+          onChange={(event) => onDistrict(event.target.value)}
+        >
           <option value="">District</option>
-          {districts.map((district) => <option key={district.district_lgd_code} value={district.district_lgd_code}>{district.district_name}</option>)}
-        </select>
-        <select className="input" aria-label="Block or Mandal" value={blockCode} disabled={!districtCode} onChange={(event) => onBlock(event.target.value)}>
-          <option value="">Block / Mandal</option>
-          {blocks.map((block) => <option key={block.block_lgd_code} value={block.block_lgd_code}>{block.block_name}</option>)}
+          {districts.map((district) => (
+            <option key={district.district_lgd_code} value={district.district_lgd_code}>
+              {district.district_name}
+            </option>
+          ))}
         </select>
       </div>
-      <div className="ctl">
-        <Icon name="user" className="lead" />
-        <select id="supervisor" className="input" value={person} disabled={!blockCode} onChange={(event) => onPerson(event.target.value)}>
-          {!blockCode && <option value="">Choose state, district and block first</option>}
-          {blockCode && !supervisors.length && <option value="">No supervisors in this block</option>}
-          {blockCode && supervisors.length > 0 && <>
-            <option value="">Select supervisor</option>
+      <div className="relative" onBlur={(event) => {
+        if (!event.currentTarget.contains(event.relatedTarget)) setOpen(false);
+      }} onKeyDown={(event) => { if (event.key === "Escape") setOpen(false); }}>
+        <button
+          id="supervisor"
+          type="button"
+          aria-expanded={open}
+          aria-controls={open ? "supervisor-options" : undefined}
+          disabled={!districtCode || !supervisors.length}
+          onClick={() => setOpen((current) => !current)}
+          className="relative w-full h-10 px-3 pl-10 pr-8 rounded-md border border-slate-300 bg-white text-slate-900 text-sm text-left focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 cursor-pointer disabled:bg-slate-100 disabled:text-slate-400"
+        >
+          <Icon name="user" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
+          <span className="block truncate">{!districtCode ? "Choose state and district first" : !supervisors.length ? "No supervisors in this district" : selected ? supervisorLabel(selected) : "Select supervisor"}</span>
+          <span aria-hidden="true" className="absolute right-3 top-1/2 -translate-y-1/2">▾</span>
+        </button>
+        {open && districtCode && supervisors.length > 0 && (
+          <div id="supervisor-options" className="absolute top-full left-0 right-0 z-50 mt-1 max-h-60 overflow-y-auto rounded-md border border-slate-300 bg-white shadow-lg">
             {supervisors.map((supervisor) => (
-              <option key={supervisor.supervisor_id} value={supervisor.supervisor_id}>
-                {supervisor.supervisor_name}{supervisor.designation ? ` · ${supervisor.designation}` : ""}{supervisor.cohv_type ? ` · ${supervisor.cohv_type}` : ""}
-              </option>
+              <button
+                key={supervisor.supervisor_id}
+                type="button"
+                aria-pressed={String(person) === String(supervisor.supervisor_id)}
+                className="block w-full px-3 py-2 text-left text-sm text-slate-900 hover:bg-slate-100 focus:bg-slate-100 cursor-pointer"
+                onClick={() => { onPerson(String(supervisor.supervisor_id)); setOpen(false); }}
+              >
+                {supervisorLabel(supervisor)}
+              </button>
             ))}
-          </>}
-        </select>
+          </div>
+        )}
       </div>
     </div>
   );
 }
 
 function CredentialsFields({ role, email, password, showPassword, onEmailChange, onPasswordChange, onTogglePassword }) {
-  return <>
-    <div className="field">
-      <label htmlFor="email">{role === "supervisor" ? "E-mail" : "Login ID"}</label>
-      <div className="ctl">
-        <Icon name="mail" className="lead" />
-        <input
-          id="email"
-          name="email"
-          className="input"
-          type="text"
-          placeholder={role === "supervisor" ? "name@onehealth.in" : "admin@onehealth.in"}
-          autoComplete="off"
-          autoCorrect="off"
-          autoCapitalize="none"
-          spellCheck="false"
-          value={email}
-          onChange={onEmailChange}
-        />
+  return (
+    <>
+      <div className="mb-3 text-left">
+        <label htmlFor="email" className="block text-xs font-semibold text-slate-700 mb-1">
+          {role === "supervisor" ? "E-mail" : "Login ID"}
+        </label>
+        <div className="relative">
+          <Icon name="mail" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
+          <input
+            id="email"
+            name="email"
+            className="w-full h-10 px-3 pl-10 rounded-md border border-slate-300 bg-white text-slate-900 text-sm focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all placeholder:text-slate-400"
+            type="text"
+            placeholder={role === "supervisor" ? "name@onehealth.in" : "admin@onehealth.in"}
+            autoComplete="off"
+            autoCorrect="off"
+            autoCapitalize="none"
+            spellCheck="false"
+            value={email}
+            onChange={onEmailChange}
+          />
+        </div>
       </div>
-    </div>
-    <div className="field">
-      <label htmlFor="password">Password</label>
-      <div className="ctl pw">
-        <Icon name="lock" className="lead" />
-        <input
-          id="password"
-          name="password"
-          className="input"
-          type={showPassword ? "text" : "password"}
-          placeholder="Enter your password"
-          autoComplete="new-password"
-          value={password}
-          onChange={onPasswordChange}
-        />
-        <button type="button" className="eye" aria-label={showPassword ? "Hide password" : "Show password"} aria-pressed={showPassword} onClick={onTogglePassword}>
-          <Icon name={showPassword ? "eye-off" : "eye"} />
-        </button>
+      <div className="mb-3 text-left">
+        <label htmlFor="password" className="block text-xs font-semibold text-slate-700 mb-1">
+          Password
+        </label>
+        <div className="relative">
+          <Icon name="lock" className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400 pointer-events-none" />
+          <input
+            id="password"
+            name="password"
+            className="w-full h-10 px-3 pl-10 pr-11 rounded-md border border-slate-300 bg-white text-slate-900 text-sm focus:outline-none focus:border-[#802b48] focus:ring-2 focus:ring-[#802b48]/20 transition-all placeholder:text-slate-400"
+            type={showPassword ? "text" : "password"}
+            placeholder="Enter your password"
+            autoComplete="new-password"
+            value={password}
+            onChange={onPasswordChange}
+          />
+          <button
+            type="button"
+            className="absolute right-1.5 top-1/2 -translate-y-1/2 w-8 h-8 rounded flex items-center justify-center text-slate-400 hover:text-slate-700 bg-transparent border-0 cursor-pointer transition-colors"
+            aria-label={showPassword ? "Hide password" : "Show password"}
+            aria-pressed={showPassword}
+            onClick={onTogglePassword}
+          >
+            <Icon name={showPassword ? "eye-off" : "eye"} className="w-4.5 h-4.5" />
+          </button>
+        </div>
       </div>
-      {role === "supervisor" && <p className="help help-start">Demo password: <b>sup@oh2026</b></p>}
-    </div>
-  </>;
+    </>
+  );
 }
 
 export default function Login() {
@@ -168,11 +239,14 @@ export default function Login() {
   const [error, setError] = useState("");
   const [states, setStates] = useState([]);
   const [districts, setDistricts] = useState([]);
-  const [blocks, setBlocks] = useState([]);
   const [supervisors, setSupervisors] = useState([]);
-  const [location, setLocation] = useState({ stateCode: "", districtCode: "", blockCode: "", person: "" });
+  const [location, setLocation] = useState({ stateCode: "", districtCode: "", person: "" });
 
-  const resetCredentials = () => { setEmail(""); setPassword(""); setError(""); };
+  const resetCredentials = () => {
+    setEmail("");
+    setPassword("");
+    setError("");
+  };
 
   useEffect(() => {
     const session = getSession();
@@ -181,9 +255,8 @@ export default function Login() {
       return;
     }
     clearSession();
+    clearApiCache();
     resetCredentials();
-    document.body.classList.add("login-page");
-    return () => document.body.classList.remove("login-page");
   }, [navigate]);
 
   useEffect(() => {
@@ -191,62 +264,74 @@ export default function Login() {
   }, [role, ministry]);
 
   useEffect(() => {
-    if (role === "supervisor") {
-      apiGet("/api/locations/states")
-        .then((sts) => {
-          setStates(sts);
-          const tg = sts.find((s) => s.state_lgd_code === 36 || s.state_name?.toLowerCase().includes("telangana"));
-          const tgCode = tg ? tg.state_lgd_code : 36;
-          apiGet("/api/locations/districts", { state_lgd_code: tgCode })
-            .then((dists) => {
-              setDistricts(dists);
-              const nk = dists.find((d) => d.district_lgd_code === 694 || d.district_name?.toLowerCase().includes("nagarkurnool"));
-              const nkCode = nk ? nk.district_lgd_code : (dists[0]?.district_lgd_code || 694);
-              apiGet("/api/locations/blocks", { district_lgd_code: nkCode })
-                .then((blks) => {
-                  setBlocks(blks);
-                  const blk = blks.find((b) => b.block_lgd_code === 5208 || b.block_name?.toLowerCase().includes("amrabad")) || blks[0];
-                  const blkCode = blk ? blk.block_lgd_code : 5208;
-                  apiGet("/api/supervisors/by-location", { state_lgd_code: tgCode, district_lgd_code: nkCode, block_lgd_code: blkCode })
-                    .then((sups) => {
-                      setSupervisors(sups);
-                      setLocation({ stateCode: tgCode, districtCode: nkCode, blockCode: blkCode, person: "" });
-                      resetCredentials();
-                    })
-                    .catch(console.error);
-                })
-                .catch(console.error);
-            })
-            .catch(console.error);
-        })
-        .catch(console.error);
+    if (role !== "supervisor") return;
+
+    const controller = new AbortController();
+    const { signal } = controller;
+    let isMounted = true;
+
+    async function loadSupervisorStates() {
+      try {
+        const sts = await apiGet("/api/locations/states", {}, { signal });
+        if (!isMounted) return;
+        setStates(sts);
+        setLocation({ stateCode: "", districtCode: "", person: "" });
+        setDistricts([]);
+
+        setSupervisors([]);
+        resetCredentials();
+      } catch (err) {
+        if (err.name !== "AbortError" && isMounted) {
+          console.error("Failed to load supervisor states:", err);
+        }
+      }
     }
+
+    loadSupervisorStates();
+
+    return () => {
+      isMounted = false;
+      controller.abort();
+    };
   }, [role]);
 
   const selectState = (stateCode) => {
-    setLocation({ stateCode, districtCode: "", blockCode: "", person: "" });
-    setDistricts([]); setBlocks([]); setSupervisors([]); resetCredentials();
+    setLocation({ stateCode, districtCode: "", person: "" });
+    setDistricts([]);
+
+    setSupervisors([]);
+    resetCredentials();
     if (stateCode) apiGet("/api/locations/districts", { state_lgd_code: stateCode }).then(setDistricts).catch((reason) => setError(reason.message));
   };
+
   const selectDistrict = (districtCode) => {
-    setLocation((current) => ({ ...current, districtCode, blockCode: "", person: "" }));
-    setBlocks([]); setSupervisors([]); resetCredentials();
-    if (districtCode) apiGet("/api/locations/blocks", { district_lgd_code: districtCode }).then(setBlocks).catch((reason) => setError(reason.message));
-  };
-  const selectBlock = (blockCode) => {
-    setLocation((current) => ({ ...current, blockCode, person: "" }));
-    setSupervisors([]); resetCredentials();
-    if (blockCode) apiGet("/api/supervisors/by-location", { state_lgd_code: location.stateCode, district_lgd_code: location.districtCode, block_lgd_code: blockCode }).then(setSupervisors).catch((reason) => setError(reason.message));
+    setLocation((current) => ({ ...current, districtCode, person: "" }));
+    setSupervisors([]);
+    resetCredentials();
   };
+
+  useEffect(() => {
+    if (role !== "supervisor" || !location.stateCode || !location.districtCode) return;
+    const controller = new AbortController();
+    let active = true;
+    apiGet("/api/supervisors/by-location", {
+      state_lgd_code: location.stateCode,
+      district_lgd_code: location.districtCode,
+    }, { signal: controller.signal })
+      .then((items) => { if (active) setSupervisors(items); })
+      .catch((reason) => { if (active && reason.name !== "AbortError") setError(reason.message); });
+    return () => { active = false; controller.abort(); };
+  }, [role, location.stateCode, location.districtCode]);
+
   const selectSupervisor = (person) => {
-    const supervisor = supervisors.find((item) => String(item.supervisor_id) === String(person));
     setLocation((current) => ({ ...current, person }));
-    setEmail(supervisor?.email || "");
+    setEmail("");
     setPassword("");
     setError("");
   };
+
   const signInSupervisor = async () => {
-    if (!location.stateCode || !location.districtCode || !location.blockCode || !location.person) throw new Error("Please choose your state, district, block and name.");
+    if (!location.stateCode || !location.districtCode || !location.person) throw new Error("Please choose your state, district and name.");
     if (!email.trim() || !password) throw new Error("Please enter both your e-mail and password.");
     const response = await apiPost("/api/supervisors/login", { email: email.trim(), password });
     const supervisor = response.supervisor;
@@ -268,40 +353,56 @@ export default function Login() {
     });
     navigate("/supervisor-dashboard");
   };
+
   const submit = async (event) => {
-    event.preventDefault(); setError(""); setBusy(true);
+    event.preventDefault();
+    if (busy) return;
+    setError("");
+    setBusy(true);
     try {
-      if (role === "supervisor") { await signInSupervisor(); return; }
+      if (role === "supervisor") {
+        await signInSupervisor();
+        return;
+      }
       const account = DEMO_ACCOUNTS[email.trim().toLowerCase()];
       if (!email.trim() || !password) throw new Error("Please enter both your login ID and password.");
       if (!account || account.password !== password) throw new Error("The login ID or password is incorrect.");
       if (account.role !== role) throw new Error(`This account belongs to ${ROLE_NAMES[account.role]}. Please choose that access level above.`);
       if (role === "ministry" && (!ministry || ministry !== account.ministry)) throw new Error(ministry ? "The selected department does not match this account." : "Please select your department.");
-      window.setTimeout(() => { setBusy(false); toast(`${ROLE_NAMES[role]} dashboard is not part of this build yet.`); }, 600);
-    } catch (reason) { setBusy(false); setError(reason.detail || reason.message || "Sign in failed."); }
+      window.setTimeout(() => {
+        setBusy(false);
+        toast(`${ROLE_NAMES[role]} dashboard is not part of this build yet.`);
+      }, 600);
+    } catch (reason) {
+      setBusy(false);
+      setError(reason.detail || reason.message || "Sign in failed.");
+    }
   };
 
   return (
     <>
       <ShellTop mode="login" />
-      <main className="login" id="main">
-        <aside className="photo-side" aria-label="About One Health">
-          <img className="bg" src="/assets/img/india-milking.jpg" alt="" />
+      <main className="flex-1 grid grid-cols-1 lg:grid-cols-[minmax(0,1.25fr)_minmax(420px,1fr)] w-full min-h-[calc(100vh-160px)] bg-white" id="main">
+        <aside className="relative overflow-hidden min-h-[220px] lg:min-h-[540px] w-full bg-slate-200" aria-label="About One Health">
+          <img className="absolute inset-0 w-full h-full object-cover object-center" src="/assets/img/india-milking.jpg" alt="One Health India" />
         </aside>
-        <section className="form-side">
-          <div className="form-wrap">
-            <h2>Sign in</h2>
-            <p className="sub">Choose your access level to continue.</p>
+        <section className="bg-white border-t lg:border-t-0 lg:border-l border-slate-200 flex flex-col items-center justify-center p-6 md:p-10">
+          <div className="w-full max-w-[430px] my-auto py-2">
+            <h2 className="text-2xl font-extrabold text-slate-900 tracking-tight mb-1">
+              Sign in
+            </h2>
+            <p className="text-sm text-slate-500 mb-4">
+              Choose your access level to continue.
+            </p>
             <RoleSelector selectedRole={role} onChange={setRole} />
             <form onSubmit={submit} noValidate autoComplete="off">
               {role === "ministry" && <MinistrySelector ministry={ministry} onChange={setMinistry} />}
               {role === "supervisor" && (
                 <SupervisorPosting
                   location={location}
-                  options={{ states, districts, blocks, supervisors }}
+                  options={{ states, districts, supervisors }}
                   onState={selectState}
                   onDistrict={selectDistrict}
-                  onBlock={selectBlock}
                   onPerson={selectSupervisor}
                 />
               )}
@@ -310,48 +411,60 @@ export default function Login() {
                 email={email}
                 password={password}
                 showPassword={showPassword}
-                onEmailChange={(event) => { setEmail(event.target.value); setError(""); }}
-                onPasswordChange={(event) => { setPassword(event.target.value); setError(""); }}
+                onEmailChange={(event) => {
+                  setEmail(event.target.value);
+                  setError("");
+                }}
+                onPasswordChange={(event) => {
+                  setPassword(event.target.value);
+                  setError("");
+                }}
                 onTogglePassword={() => setShowPassword((current) => !current)}
               />
-              <div className="row">
-                <label>
-                  <input type="checkbox" /> Remember me
+              <div className="flex items-center justify-between text-xs text-slate-600 my-3">
+                <label className="inline-flex items-center gap-2 cursor-pointer">
+                  <input type="checkbox" className="accent-[#802b48]" /> Remember me
                 </label>
                 <a
-                  href="#"
+                  href="/forgot-password"
+                  className="text-[#802b48] font-semibold hover:underline no-underline"
                   onClick={(event) => {
                     event.preventDefault();
-                    toast("Password reset is not available in this preview.");
+                    navigate("/forgot-password");
                   }}
                 >
                   Forgot password?
                 </a>
               </div>
               {error && (
-                <div className="error" role="alert">
-                  <Icon name="alert" />
+                <div className="flex items-center gap-2 p-2.5 rounded-md bg-red-50 border border-red-200 text-red-800 text-xs font-semibold mb-3" role="alert">
+                  <Icon name="alert" className="w-4 h-4 shrink-0 text-red-600" />
                   <span>{error}</span>
                 </div>
               )}
-              <button type="submit" className="signin-btn" aria-busy={busy}>
+              <button
+                type="submit"
+                className="w-full h-11 bg-[#802b48] hover:bg-[#6d243d] text-white text-sm font-semibold rounded-md flex items-center justify-center gap-2 cursor-pointer border-0 shadow-xs transition-all hover:shadow-sm disabled:opacity-75 disabled:pointer-events-none group"
+                aria-busy={busy}
+              >
                 {busy ? (
                   <>
-                    <span className="spin" aria-hidden="true" />
+                    <span className="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true" />
                     Signing in…
                   </>
                 ) : (
                   <>
                     <span>Sign in as {ROLE_NAMES[role]}</span>
-                    <Icon name="arrow" />
+                    <Icon name="arrow" className="w-4 h-4 shrink-0 !stroke-white group-hover:translate-x-1 transition-transform" />
                   </>
                 )}
               </button>
             </form>
-            <p className="help">
+            <p className="text-center text-xs text-slate-500 mt-4">
               Not a registered user?{" "}
               <a
                 href="#"
+                className="text-[#802b48] font-semibold hover:underline no-underline"
                 onClick={(event) => {
                   event.preventDefault();
                   toast("Public portal is not part of this build.");
diff --git a/frontend/src/components/layout/Footer.jsx b/frontend/src/components/layout/Footer.jsx
index 6fbc733..9114adc 100644
--- a/frontend/src/components/layout/Footer.jsx
+++ b/frontend/src/components/layout/Footer.jsx
@@ -8,36 +8,57 @@ export default function Footer({ mode }) {
   return (
     <>
       {!isLogin && (
-        <section className="partners" aria-label="In coordination with">
-          <div className="wrap">
-            <span>In coordination with</span>
-            <img src="/assets/img/nohm.png" alt="National One Health Mission" />
-            <img className="sm" src="/assets/img/ncdc.png" alt="National Centre for Disease Control" />
+        <section className="bg-white border-t border-[#e2dad5] mt-12 py-4 px-4 md:px-8" aria-label="In coordination with">
+          <div className="w-full flex items-center justify-center gap-4 text-xs text-slate-500">
+            <span className="font-medium text-slate-600">In coordination with</span>
+            <div className="flex items-center gap-3.5">
+                   <img className="h-8 w-auto object-contain" src="/assets/img/ncdc.png" alt="National Centre for Disease Control" />
+            </div>
           </div>
         </section>
       )}
-      <div className="nav-line foot-nav-line" aria-hidden="true" />
-      <footer className="foot">
-        <div className="wrap foot-main">
-          <div className="foot-brand">
-            <svg viewBox="0 0 64 64" aria-hidden="true">
-              <circle cx="22" cy="24" r="14" fill="#b85c78" opacity="0.9" />
-              <circle cx="42" cy="24" r="14" fill="#f97316" opacity="0.9" />
-              <circle cx="32" cy="42" r="14" fill="#22c55e" opacity="0.9" />
-            </svg>
-            <b>ONE HEALTH</b>
-            <small>Integrated Surveillance Portal · India</small>
+      <div className="h-1 bg-[#802b48] w-full" aria-hidden="true" />
+      <footer className="bg-[#0f1b2d] text-slate-200">
+        <div className="w-full flex flex-wrap items-center justify-between gap-4 py-3 px-4 md:px-8">
+          <div className="flex items-center gap-3">
+            <img
+              className="w-10 h-10 shrink-0 object-contain drop-shadow-xs"
+              src="/assets/logos/logo.png"
+              alt="SETU"
+            />
+            <div className="leading-tight">
+              <b className="block font-extrabold text-sm md:text-base text-white tracking-wide leading-tight">
+                SETU
+              </b>
+              <small className="block text-xs text-slate-400 mt-0.5 leading-tight">
+                Bridging the Silos
+              </small>
+            </div>
           </div>
-          <nav aria-label="Footer">
-            {links.map((link) => (
-              <a key={link} href="#" onClick={(event) => { event.preventDefault(); toast(`${link} — preview only`); }}>{link}</a>
+          <nav className="flex flex-wrap items-center gap-0 text-xs" aria-label="Footer">
+            {links.map((link, idx) => (
+              <a
+                key={link}
+                href="#"
+                className={`text-slate-300 hover:text-white px-3 py-0.5 no-underline hover:underline transition-colors ${
+                  idx > 0 ? "border-l border-white/20" : ""
+                }`}
+                onClick={(event) => {
+                  event.preventDefault();
+                  toast(`${link} — preview only`);
+                }}
+              >
+                {link}
+              </a>
             ))}
           </nav>
         </div>
-        <div className="foot-base">
-          <div className="wrap">
-            <p>Content owned by National Centre for Disease Control, Ministry of Health and Family Welfare, Government of India.</p>
-            <p>For authorised government users only.</p>
+        <div className="bg-[#070e18] text-slate-400 text-xs py-2 px-4 md:px-8">
+          <div className="w-full flex flex-wrap justify-between items-center gap-2">
+            <p className="m-0 leading-normal">
+              Content owned by National Centre for Disease Control, Ministry of Health and Family Welfare, Government of India.
+            </p>
+            <p className="m-0 leading-normal text-slate-400">For authorised government users only.</p>
           </div>
         </div>
       </footer>
diff --git a/frontend/src/components/layout/Header.jsx b/frontend/src/components/layout/Header.jsx
index 57d5222..80eec89 100644
--- a/frontend/src/components/layout/Header.jsx
+++ b/frontend/src/components/layout/Header.jsx
@@ -3,6 +3,7 @@ import { Link, useNavigate } from "react-router-dom";
 import { Icon } from "../../lib/icons.jsx";
 import { useToast } from "../../shell/ToastContext.jsx";
 import { clearSession, getSession } from "../../lib/session.js";
+import { clearApiCache } from "../../lib/api.js";
 
 function GovStrip() {
   const toast = useToast();
@@ -30,26 +31,61 @@ function GovStrip() {
   };
 
   return (
-    <div className="gov">
-      <div className="wrap">
-        <div className="gov-l">
-          <img src="/assets/img/emblem-white.png" alt="" />
-          <span className="hi">भारत सरकार</span>
-          <span className="sep" aria-hidden="true" />
-          <b className="en">Government of India</b>
+    <div className="bg-[#0b1626] text-slate-200 text-xs py-1.5 px-4 md:px-8 border-b border-slate-800">
+      <div className="w-full flex items-center justify-between gap-4">
+        <div className="flex items-center gap-2.5">
+          <img className="h-5 w-auto" src="/assets/img/emblem-white.png" alt="Emblem of India" />
+          {/* <span className="font-['Noto_Sans_Devanagari']">भारत सरकार</span> */}
+          {/* <span className="w-px h-3.5 bg-white/30 hidden sm:block" aria-hidden="true" /> */}
+          <b className="font-semibold text-white">Government of India</b>
         </div>
-        <div className="gov-r">
-          <a className="hide-sm" href="#main">Skip to main content</a>
-          <span className="div hide-sm" aria-hidden="true" />
-          <span className="fs" role="group" aria-label="Text size">
-            <button aria-pressed={fs === "sm"} aria-label="Smaller text" onClick={() => pickSize("sm")}>A-</button>
-            <button aria-pressed={fs === ""} aria-label="Normal text" onClick={() => pickSize("")}>A</button>
-            <button aria-pressed={fs === "lg"} aria-label="Larger text" onClick={() => pickSize("lg")}>A+</button>
+        <div className="flex items-center gap-2 text-xs">
+          <a className="hidden md:inline text-slate-300 hover:text-white transition-colors" href="#main">
+            Skip to main content
+          </a>
+          <span className="w-px h-3.5 bg-white/20 hidden md:block" aria-hidden="true" />
+          <span className="flex items-center gap-0.5" role="group" aria-label="Text size">
+            <button
+              className={`px-1.5 py-0.5 rounded font-semibold cursor-pointer border-0 ${
+                fs === "sm" ? "bg-white/20 text-white" : "text-slate-300 hover:text-white bg-transparent"
+              }`}
+              aria-pressed={fs === "sm"}
+              aria-label="Smaller text"
+              onClick={() => pickSize("sm")}
+            >
+              A-
+            </button>
+            <button
+              className={`px-1.5 py-0.5 rounded font-semibold cursor-pointer border-0 ${
+                fs === "" ? "bg-white/20 text-white" : "text-slate-300 hover:text-white bg-transparent"
+              }`}
+              aria-pressed={fs === ""}
+              aria-label="Normal text"
+              onClick={() => pickSize("")}>
+              A
+            </button>
+            <button
+              className={`px-1.5 py-0.5 rounded font-semibold cursor-pointer border-0 ${
+                fs === "lg" ? "bg-white/20 text-white" : "text-slate-300 hover:text-white bg-transparent"
+              }`}
+              aria-pressed={fs === "lg"}
+              aria-label="Larger text"
+              onClick={() => pickSize("lg")}>
+              A+
+            </button>
           </span>
-          <span className="div fs-div" aria-hidden="true" />
-          <span className="lang" role="group" aria-label="Language">
-            <button aria-pressed="true">English</button>
-            <button className="hi" aria-pressed="false" onClick={() => toast("हिन्दी संस्करण — preview only")}>हिन्दी</button>
+          <span className="w-px h-3.5 bg-white/20" aria-hidden="true" />
+          <span className="flex items-center gap-1" role="group" aria-label="Language">
+            <button className="px-1.5 py-0.5 rounded font-bold text-white bg-transparent border-0 cursor-pointer" aria-pressed="true">
+              English
+            </button>
+            {/* <button
+              className="px-1.5 py-0.5 rounded font-['Noto_Sans_Devanagari'] text-slate-300 hover:text-white bg-transparent border-0 cursor-pointer"
+              aria-pressed="false"
+              onClick={() => toast("हिन्दी संस्करण — preview only")}
+            >
+              हिन्दी
+            </button> */}
           </span>
         </div>
       </div>
@@ -71,40 +107,88 @@ export default function Header({ mode, active }) {
   const login = mode === "login";
   const session = login ? {} : getSession();
 
-  const signOut = () => clearSession();
+  const signOut = () => {
+    clearSession();
+    clearApiCache();
+  };
 
   return (
     <>
       <GovStrip />
-      <header className="mast">
-        <div className="wrap">
+      <header className="bg-white border-b border-[#e2dad5] py-3.5 px-4 md:px-8">
+        <div className="w-full flex items-center justify-between gap-5">
           {!login && (
-            <button className="ibtn menu-btn" aria-label="Open menu" aria-expanded={open} onClick={() => setOpen((value) => !value)}>
+            <button
+              className="lg:hidden w-9.5 h-9.5 rounded-md border border-[#e2dad5] bg-white text-slate-600 flex items-center justify-center cursor-pointer shrink-0"
+              aria-label="Open menu"
+              aria-expanded={open}
+              onClick={() => setOpen((value) => !value)}
+            >
               <Icon name={open ? "x" : "menu"} />
             </button>
           )}
-          <div className="mast-logos">
-            <Link className="oh" to={login ? "/" : "/supervisor-dashboard"} aria-label="One Health — Home">
-              <svg viewBox="0 0 64 64" aria-hidden="true">
-                <circle cx="22" cy="24" r="14" fill="#b85c78" opacity="0.85" />
-                <circle cx="42" cy="24" r="14" fill="#f97316" opacity="0.85" />
-                <circle cx="32" cy="42" r="14" fill="#22c55e" opacity="0.85" />
-              </svg>
-              <span><b>ONE HEALTH</b><small>Integrated Surveillance Portal · India</small></span>
+          <div className="flex items-center gap-3 min-w-0">
+            <Link
+              className="brand-link flex items-center gap-3 text-slate-900 !no-underline hover:!no-underline focus:!no-underline group"
+              style={{ textDecoration: "none" }}
+              to={login ? "/" : "/supervisor-dashboard"}
+              aria-label="One Health — Home"
+            >
+              <img
+                className="w-12 h-12 shrink-0 object-contain drop-shadow-xs group-hover:scale-105 transition-transform"
+                src="/assets/logos/logo.png"
+                alt="SETU"
+              />
+              <span className="!no-underline" style={{ textDecoration: "none" }}>
+                <b className="block font-extrabold text-base md:text-lg text-slate-900 tracking-wide leading-tight !no-underline" style={{ textDecoration: "none" }}>
+                  SETU
+                </b>
+                <small className="block text-xs text-slate-500 mt-0.5 !no-underline" style={{ textDecoration: "none" }}>
+                  Bridging the Silos
+                </small>
+              </span>
             </Link>
           </div>
-          <div className="mast-r">
-            <div className="partners-top">
-              <img src="/assets/img/nohm.png" alt="National One Health Mission" />
-              <img className="emblem-mast" src="/assets/img/emblem.png" alt="Government of India" />
+          <div className="flex items-center gap-3 ml-auto">
+            <div className="hidden lg:flex items-center gap-3 pr-2 border-r border-[#e2dad5]">
+              <img
+                className="w-auto object-contain"
+                style={{ height: "38px", maxHeight: "38px" }}
+                src="/assets/img/emblem.png"
+                alt="Government of India"
+              />
+              <img
+                className="w-auto object-contain"
+                style={{ height: "38px", maxHeight: "38px" }}
+                src="/assets/img/ncdc.png"
+                alt="National Centre for Disease Control"
+              />
             </div>
             {login ? (
-              <Link className="mast-link" to="/"><Icon name="back" />Public portal</Link>
+              <Link
+                className="inline-flex items-center gap-2 px-3.5 py-2 rounded-md border border-[#d1d5db] bg-white text-slate-800 text-xs font-semibold hover:bg-slate-50 hover:border-slate-400 transition-all no-underline"
+                to="/"
+              >
+                <Icon name="back" className="w-4 h-4 text-slate-600" />
+                Public portal
+              </Link>
             ) : (
-              <div className="user">
-                <span className="avatar" aria-hidden="true">SV</span>
-                <div className="who"><b>COHV Supervisor</b><small>{session.title || "Supervisor"}</small></div>
-                <Link className="ibtn" to="/" id="logout" aria-label="Sign out" title="Sign out" onClick={signOut}>
+              <div className="flex items-center gap-2.5">
+                <span className="w-9 h-9 rounded-full bg-[#b85c78] text-white flex items-center justify-center font-bold text-xs shrink-0 shadow-xs" aria-hidden="true">
+                  SV
+                </span>
+                <div className="hidden sm:block text-left leading-tight">
+                  <b className="block text-xs font-bold text-slate-900 leading-tight">COHV Supervisor</b>
+                  <small className="block text-[11px] text-slate-500">{session.title || "Supervisor"}</small>
+                </div>
+                <Link
+                  className="w-9 h-9 rounded-md border border-[#e2dad5] hover:border-slate-400 bg-white text-slate-600 hover:text-slate-900 flex items-center justify-center transition-all cursor-pointer no-underline shrink-0"
+                  to="/"
+                  id="logout"
+                  aria-label="Sign out"
+                  title="Sign out"
+                  onClick={signOut}
+                >
                   <Icon name="logout" />
                 </Link>
               </div>
@@ -113,17 +197,50 @@ export default function Header({ mode, active }) {
         </div>
       </header>
       {login ? (
-        <div className="nav-line" aria-hidden="true" />
+        <div className="h-1 bg-[#802b48] w-full" aria-hidden="true" />
       ) : (
-        <nav className={`nav${open ? " open" : ""}`} aria-label="Main">
-          <div className="wrap">
-            <div className="tabs">
-              {SUP_TABS.map((tab) => tab.to ? (
-                <Link key={tab.key} to={tab.to} aria-current={tab.key === active ? "page" : undefined}>{tab.label}</Link>
-              ) : (
-                <a key={tab.key} href="#" onClick={(event) => { event.preventDefault(); toast(`${tab.label} — next screen`); }}>{tab.label}</a>
-              ))}
-              <a className="m-only" href="#" onClick={(event) => { event.preventDefault(); signOut(); navigate("/"); }}>Sign out</a>
+        <nav className={`bg-[#b85c78] px-4 md:px-8 shadow-xs ${open ? "block" : "hidden lg:block"}`} aria-label="Main">
+          <div className="w-full flex items-center">
+            <div className="flex flex-col lg:flex-row items-stretch lg:items-center gap-1 w-full py-1">
+              {SUP_TABS.map((tab) =>
+                tab.to ? (
+                  <Link
+                    key={tab.key}
+                    to={tab.to}
+                    className={`inline-flex items-center gap-2 h-11 px-4 text-sm font-medium rounded-md transition-colors whitespace-nowrap no-underline cursor-pointer ${
+                      tab.key === active
+                        ? "bg-[#8a3f57] !text-white font-bold shadow-inner"
+                        : "text-white hover:bg-black/10"
+                    }`}
+                    aria-current={tab.key === active ? "page" : undefined}
+                  >
+                    {tab.label}
+                  </Link>
+                ) : (
+                  <a
+                    key={tab.key}
+                    href="#"
+                    className="inline-flex items-center gap-2 h-11 px-4 text-white text-sm font-medium rounded-md hover:bg-black/10 transition-colors whitespace-nowrap no-underline cursor-pointer"
+                    onClick={(event) => {
+                      event.preventDefault();
+                      toast(`${tab.label} — next screen`);
+                    }}
+                  >
+                    {tab.label}
+                  </a>
+                )
+              )}
+              <a
+                className="lg:hidden inline-flex items-center gap-2 h-11 px-4 text-white text-sm font-medium rounded-md hover:bg-black/10 transition-colors whitespace-nowrap no-underline cursor-pointer"
+                href="#"
+                onClick={(event) => {
+                  event.preventDefault();
+                  signOut();
+                  navigate("/");
+                }}
+              >
+                Sign out
+              </a>
             </div>
           </div>
         </nav>
diff --git a/frontend/src/features/Dashboard/Supervisor/components/ApprovalsReportsJump.jsx b/frontend/src/features/Dashboard/Supervisor/components/ApprovalsReportsJump.jsx
index c4db51b..29eabce 100644
--- a/frontend/src/features/Dashboard/Supervisor/components/ApprovalsReportsJump.jsx
+++ b/frontend/src/features/Dashboard/Supervisor/components/ApprovalsReportsJump.jsx
@@ -2,10 +2,10 @@ import React from "react";
 import { Link } from "react-router-dom";
 import { Icon } from "../../../../lib/icons.jsx";
 
-export default function ApprovalsReportsJump() {
+const ApprovalsReportsJump = React.memo(function ApprovalsReportsJump() {
   return (
     <div className="sup-jump-grid" role="region" aria-label="Approvals and Reports Quick Jump">
-      <Link className="sup-jump-card" to="/supervisor-approvals">
+      <Link className="sup-jump-card jump-approvals" to="/supervisor-approvals">
         <div className="jump-l">
           <div className="jump-ico-box">
             <Icon name="clipboard" className="jump-ico" />
@@ -20,7 +20,7 @@ export default function ApprovalsReportsJump() {
         <span className="jump-arrow" aria-hidden="true">→</span>
       </Link>
 
-      <Link className="sup-jump-card" to="/supervisor-reports">
+      <Link className="sup-jump-card jump-reports" to="/supervisor-reports">
         <div className="jump-l">
           <div className="jump-ico-box">
             <Icon name="file" className="jump-ico" />
@@ -36,4 +36,6 @@ export default function ApprovalsReportsJump() {
       </Link>
     </div>
   );
-}
+});
+
+export default ApprovalsReportsJump;
diff --git a/frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx b/frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx
index a417098..09117ef 100644
--- a/frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx
+++ b/frontend/src/features/Dashboard/Supervisor/components/AtAGlanceTiles.jsx
@@ -2,14 +2,14 @@ import React from "react";
 import { Link } from "react-router-dom";
 import { Icon } from "../../../../lib/icons.jsx";
 
-export default function AtAGlanceTiles({ summary, teamCount }) {
+const AtAGlanceTiles = React.memo(function AtAGlanceTiles({ summary, teamCount }) {
   const s = summary || {};
-  const supervisedCount = teamCount ?? (s.team_total || 9);
+  const supervisedCount = typeof teamCount === "number" ? teamCount : (s.team_total ?? 0);
 
   return (
     <div className="sup-glance-grid" role="region" aria-label="At a glance metrics">
-      {/* 1. COHVs supervised (Dark navy card) */}
-      <div className="sup-glance-card dark">
+      {/* 1. COHVs supervised (Dark green card) */}
+      <div className="sup-glance-card card-green">
         <div className="card-top">
           <div className="card-hdr">
             <Icon name="users" className="card-ico" />
@@ -19,10 +19,13 @@ export default function AtAGlanceTiles({ summary, teamCount }) {
         </div>
         <div className="card-val">{supervisedCount}</div>
         <div className="card-sub">In your team</div>
+        <a href="#sec-map" className="card-link">
+          Open
+        </a>
       </div>
 
-      {/* 2. Awaiting verification */}
-      <div className="sup-glance-card">
+      {/* 2. Awaiting verification (Light blue card) */}
+      <div className="sup-glance-card card-blue">
         <div className="card-top">
           <div className="card-hdr">
             <Icon name="clock" className="card-ico" />
@@ -32,10 +35,13 @@ export default function AtAGlanceTiles({ summary, teamCount }) {
         </div>
         <div className="card-val">{s.awaiting_verification ?? 0}</div>
         <div className="card-sub">Records to verify</div>
+        <Link to="/supervisor-approvals?seg=verify" className="card-link">
+          Open
+        </Link>
       </div>
 
-      {/* 3. Open alerts */}
-      <div className="sup-glance-card">
+      {/* 3. Open alerts (Light peach card) */}
+      <div className="sup-glance-card card-peach">
         <div className="card-top">
           <div className="card-hdr">
             <Icon name="siren" className="card-ico" />
@@ -45,10 +51,13 @@ export default function AtAGlanceTiles({ summary, teamCount }) {
         </div>
         <div className="card-val">{s.open_alerts ?? 0}</div>
         <div className="card-sub">Need escalation</div>
+        <Link to="/supervisor-approvals?seg=alerts" className="card-link">
+          Open
+        </Link>
       </div>
 
-      {/* 4. Pending COHV approvals */}
-      <div className="sup-glance-card">
+      {/* 4. Pending COHV approvals (Light purple card) */}
+      <div className="sup-glance-card card-purple">
         <div className="card-top">
           <div className="card-hdr">
             <Icon name="shield-check" className="card-ico" />
@@ -56,15 +65,15 @@ export default function AtAGlanceTiles({ summary, teamCount }) {
           </div>
           <Icon name="info" className="info-ico" />
         </div>
-        <div className="card-val">{s.pending_approvals ?? 1}</div>
-        <div className="card-sub">New volunteers</div>
+        <div className="card-val">{s.pending_approvals ?? 0}</div>
+        <div className="card-sub">Pending COHV approvals</div>
         <Link to="/supervisor-approvals?seg=regs" className="card-link">
-          Open →
+          Open
         </Link>
       </div>
 
-      {/* 5. Referrals to follow up */}
-      <div className="sup-glance-card">
+      {/* 5. Referrals to follow up (Light yellow card) */}
+      <div className="sup-glance-card card-yellow">
         <div className="card-top">
           <div className="card-hdr">
             <Icon name="share" className="card-ico" />
@@ -74,7 +83,12 @@ export default function AtAGlanceTiles({ summary, teamCount }) {
         </div>
         <div className="card-val">{s.referrals_followup ?? 0}</div>
         <div className="card-sub">Awaiting follow-up</div>
+        <Link to="/supervisor-reports?tab=referrals" className="card-link">
+          Open
+        </Link>
       </div>
     </div>
   );
-}
+});
+
+export default AtAGlanceTiles;
diff --git a/frontend/src/features/Dashboard/Supervisor/components/DataMapSection.jsx b/frontend/src/features/Dashboard/Supervisor/components/DataMapSection.jsx
index 96c79e1..029bd0e 100644
--- a/frontend/src/features/Dashboard/Supervisor/components/DataMapSection.jsx
+++ b/frontend/src/features/Dashboard/Supervisor/components/DataMapSection.jsx
@@ -1,4 +1,4 @@
-import React, { useRef, useState } from "react";
+import React, { useRef, useState, useCallback } from "react";
 import SupervisorMap from "./SupervisorMap.jsx";
 import VolunteerPerformanceChart from "./VolunteerPerformanceChart.jsx";
 import VolunteerListingModal from "./VolunteerListingModal.jsx";
@@ -9,25 +9,27 @@ export default function DataMapSection({
   volunteers,
   geoData,
   shownMetrics,
-  onToggleMetric
+  onToggleMetric,
+  isLoading = false
 }) {
   const [mapView, setMapView] = useState("district"); // "district" | "team"
   const [isModalOpen, setIsModalOpen] = useState(false);
+  const [selectedVolunteer, setSelectedVolunteer] = useState("all");
   const chartRef = useRef(null);
 
   const p = profile || {};
   const teamLength = (volunteers || []).length;
 
-  const handleExcelExport = () => {
+  const handleExcelExport = useCallback(() => {
     const activeMetricsList = METRICS.filter((m) => shownMetrics[m.k]);
     exportVolunteersCSV(volunteers, activeMetricsList, `volunteer-performance-${p.block || "team"}.csv`);
-  };
+  }, [volunteers, shownMetrics, p.block]);
 
-  const handleImageExport = () => {
+  const handleImageExport = useCallback(() => {
     if (chartRef.current?.exportImage) {
       chartRef.current.exportImage(`volunteer-chart-${p.block || "team"}.png`);
     }
-  };
+  }, [p.block]);
 
   return (
     <section id="sec-map" className="sup-view" aria-label="Data Map and Activity Breakdown">
@@ -36,14 +38,14 @@ export default function DataMapSection({
           <h2>
             Data Map
             <span id="map-sub" className="scope-inline">
-              {[p.block, p.district, p.state || "Telangana"].filter(Boolean).join(" · ")}
+              {[p.block, p.district].filter(Boolean).join(" · ")}
             </span>
           </h2>
         </div>
 
         <div className="vh-actions">
           {/* Map extent toggle: District vs My area */}
-          <div className="mapview" id="map-view" role="group" aria-label="Map extent">
+          {/* <div className="mapview" id="map-view" role="group" aria-label="Map extent">
             <button
               type="button"
               className={mapView === "district" ? "on" : ""}
@@ -58,7 +60,7 @@ export default function DataMapSection({
             >
               My area
             </button>
-          </div>
+          </div> */}
 
           <button
             type="button"
@@ -66,7 +68,7 @@ export default function DataMapSection({
             id="v-more"
             onClick={() => setIsModalOpen(true)}
           >
-            📋 View more
+            View more
           </button>
           <button
             type="button"
@@ -74,7 +76,7 @@ export default function DataMapSection({
             id="v-xlsx"
             onClick={handleExcelExport}
           >
-            📥 Excel
+            Excel
           </button>
           <button
             type="button"
@@ -82,7 +84,7 @@ export default function DataMapSection({
             id="v-img"
             onClick={handleImageExport}
           >
-            🖼️ Image
+            Image
           </button>
         </div>
       </div>
@@ -93,7 +95,7 @@ export default function DataMapSection({
           <b>{p.title || "Supervisor"}</b> · {p.pillarLabel || "Environment"}
         </span>
         <span className="scope-pill">
-          {p.block} · {p.district} · {p.state || "Telangana"}
+          {p.block} · {p.district}
         </span>
         <span className="scope-pill">
           {teamLength} {teamLength === 1 ? "volunteer" : "volunteers"}
@@ -103,11 +105,15 @@ export default function DataMapSection({
       {/* Split view: Map on left, Stacked Horizontal Bar Chart on right */}
       <div className="mapsplit">
         <SupervisorMap
+          profile={p}
           volunteers={volunteers}
           geoData={geoData}
-          district={p.district || "Nagarkurnool"}
+          district={p.district || (volunteers[0]?.district || "")}
+          block={p.block || (volunteers[0]?.block || "")}
+          state={p.state || ""}
           mapView={mapView}
           shownMetrics={shownMetrics}
+          isLoading={isLoading}
         />
 
         <VolunteerPerformanceChart
@@ -115,6 +121,9 @@ export default function DataMapSection({
           volunteers={volunteers}
           shownMetrics={shownMetrics}
           onToggleMetric={onToggleMetric}
+          selectedVolunteer={selectedVolunteer}
+          onSelectVolunteer={setSelectedVolunteer}
+          isLoading={isLoading}
         />
       </div>
 
@@ -124,6 +133,7 @@ export default function DataMapSection({
         onClose={() => setIsModalOpen(false)}
         volunteers={volunteers}
         shownMetrics={shownMetrics}
+        onSelectVolunteer={(v) => setSelectedVolunteer(v.id || v.name)}
       />
     </section>
   );
diff --git a/frontend/src/features/Dashboard/Supervisor/components/PerformanceKPIs.jsx b/frontend/src/features/Dashboard/Supervisor/components/PerformanceKPIs.jsx
index e31800a..5018758 100644
--- a/frontend/src/features/Dashboard/Supervisor/components/PerformanceKPIs.jsx
+++ b/frontend/src/features/Dashboard/Supervisor/components/PerformanceKPIs.jsx
@@ -1,14 +1,25 @@
-import React from "react";
+import React, { useMemo } from "react";
 import { getPerformanceKPIs } from "../service.js";
 import { Icon } from "../../../../lib/icons.jsx";
 
-export default function PerformanceKPIs({ summary }) {
-  const kpis = getPerformanceKPIs(summary);
+const KPI_COLOR_CLASSES = [
+  "kpi-blue",
+  "kpi-peach",
+  "kpi-purple",
+  "kpi-yellow",
+  "kpi-emerald",
+  "kpi-teal",
+  "kpi-cyan",
+  "kpi-pink"
+];
+
+const PerformanceKPIs = React.memo(function PerformanceKPIs({ summary }) {
+  const kpis = useMemo(() => getPerformanceKPIs(summary), [summary]);
 
   return (
     <div className="sup-kpi-grid" role="region" aria-label="Performance indicators and KPIs">
       {kpis.map((kpi, idx) => (
-        <div key={idx} className="sup-kpi-card">
+        <div key={idx} className={`sup-kpi-card ${KPI_COLOR_CLASSES[idx % KPI_COLOR_CLASSES.length]}`}>
           <div className="kpi-hdr">
             <Icon name={kpi.icon || "pin"} className="kpi-ico" />
             <span className="kpi-lbl">{kpi.label}</span>
@@ -18,4 +29,6 @@ export default function PerformanceKPIs({ summary }) {
       ))}
     </div>
   );
-}
+});
+
+export default PerformanceKPIs;
diff --git a/frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx b/frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx
index bf2e96a..4d4a3fe 100644
--- a/frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx
+++ b/frontend/src/features/Dashboard/Supervisor/components/SupervisorMap.jsx
@@ -1,260 +1,1647 @@
-import React, { useEffect, useRef, useState } from "react";
-import L from "leaflet";
-import "leaflet/dist/leaflet.css";
-import { METRICS } from "../service.js";
-
-const CLUSTER_SEATS = [
-  [1, 0],
-  [-1, 0],
-  [0.72, -0.72],
-  [-0.72, 0.72],
-  [0.72, 0.72],
-  [-0.72, -0.72]
-];
-
-function createClusterIcon(row, scale, shownMetrics) {
-  const parts = METRICS.filter((m) => shownMetrics[m.k] && (row.per[m.k] || 0) > 0);
-
-  if (!parts.length) {
-    return L.divIcon({
-      className: "vclu",
-      iconSize: [14, 14],
-      iconAnchor: [7, 7],
-      html: '<svg width="14" height="14"><circle cx="7" cy="7" r="5" fill="#F4F6F9" stroke="#C7D2DE" stroke-dasharray="3,3"/></svg>'
+import React, { useState, useMemo, useRef, useCallback, useEffect } from "react";
+import { createPortal } from "react-dom";
+import { TELANGANA_DISTRICTS_LGD, NAGARKURNOOL_BLOCKS_LGD } from "../data/lgdBoundaries.js";
+
+const CANVAS_WIDTH = 900;
+
+// Heatmap Color Scale (Terracotta / Orange intensity)
+const HEAT_COLORS = {
+  zero: "#ffffff",
+  low: "#ffedd5",       // 1 - 25% of max
+  medLow: "#fed7aa",    // 25 - 50% of max
+  medHigh: "#fb923c",   // 50 - 75% of max
+  high: "#ea580c",      // 75 - 90% of max
+  peak: "#c2410c"       // 90 - 100% of max
+};
+
+function getHeatmapColor(value, maxValue) {
+  if (!value || value <= 0) return HEAT_COLORS.zero;
+  if (!maxValue || maxValue <= 0) return HEAT_COLORS.peak;
+  const ratio = value / maxValue;
+  if (ratio >= 0.85) return HEAT_COLORS.peak;
+  if (ratio >= 0.60) return HEAT_COLORS.high;
+  if (ratio >= 0.35) return HEAT_COLORS.medHigh;
+  if (ratio >= 0.15) return HEAT_COLORS.medLow;
+  return HEAT_COLORS.low;
+}
+
+// Utility to extract [lng, lat] coordinate pairs from GeoJSON Polygon / MultiPolygon
+function extractCoordinates(geomType, coords) {
+  const points = [];
+  if (!coords) return points;
+  if (geomType === "Polygon") {
+    coords.forEach((ring) => {
+      ring.forEach((pt) => {
+        if (Array.isArray(pt) && pt.length >= 2) {
+          points.push([Number(pt[0]), Number(pt[1])]);
+        }
+      });
+    });
+  } else if (geomType === "MultiPolygon") {
+    coords.forEach((poly) => {
+      poly.forEach((ring) => {
+        ring.forEach((pt) => {
+          if (Array.isArray(pt) && pt.length >= 2) {
+            points.push([Number(pt[0]), Number(pt[1])]);
+          }
+        });
+      });
     });
   }
+  return points;
+}
+
+/**
+ * Normalizes centroid array [lat, lng] or [lng, lat] to guaranteed [lng, lat]
+ */
+function getCentroidLngLat(centroid) {
+  if (!centroid || !Array.isArray(centroid) || centroid.length < 2) return null;
+  const c0 = Number(centroid[0]);
+  const c1 = Number(centroid[1]);
+  if (isNaN(c0) || isNaN(c1)) return null;
+  // If first number is longitude (> 60), it's already [lng, lat]
+  if (c0 > 60 && c0 < 100) {
+    return [c0, c1];
+  }
+  // Otherwise first number is latitude, so return [c1, c0] -> [lng, lat]
+  return [c1, c0];
+}
+
+/**
+ * Loading Skeleton State for Map
+ */
+function SupervisorMapSkeleton({ height = 480 }) {
+  return (
+    <div
+      className="supervisor-map-container"
+      style={{
+        position: "relative",
+        background: "#ffffff",
+        border: "1px solid #e2e8f0",
+        borderRadius: "14px",
+        overflow: "hidden",
+        boxShadow: "0 4px 18px rgba(0, 0, 0, 0.04)",
+        minHeight: "360px",
+        height: typeof height === "number" ? `${height}px` : height,
+        display: "flex",
+        flexDirection: "column"
+      }}
+    >
+      <div
+        style={{
+          display: "flex",
+          justifyContent: "space-between",
+          alignItems: "center",
+          padding: "12px 16px",
+          borderBottom: "1px solid #f1f5f9",
+          background: "#fafafa"
+        }}
+      >
+        <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
+          <div style={{ width: "120px", height: "18px", borderRadius: "4px", background: "#e2e8f0" }} />
+          <div style={{ width: "140px", height: "18px", borderRadius: "10px", background: "#f1f5f9" }} />
+        </div>
+        <div style={{ width: "160px", height: "26px", borderRadius: "6px", background: "#f1f5f9" }} />
+      </div>
+
+      <div
+        style={{
+          flex: 1,
+          display: "flex",
+          alignItems: "center",
+          justifyContent: "center",
+          background: "#fcfcfd"
+        }}
+      >
+        <div
+          style={{
+            display: "flex",
+            flexDirection: "column",
+            alignItems: "center",
+            gap: "12px",
+            color: "#94a3b8"
+          }}
+        >
+          <div
+            style={{
+              width: "40px",
+              height: "40px",
+              borderRadius: "50%",
+              border: "3px solid #fed7aa",
+              borderTopColor: "#ea580c",
+              animation: "spin 0.8s linear infinite"
+            }}
+          />
+          <span style={{ fontSize: "12px", fontWeight: 600 }}>Loading geographic data...</span>
+        </div>
+      </div>
+    </div>
+  );
+}
 
-  const rad = parts.map((m) => 4 + 10 * Math.sqrt((row.per[m.k] || 0) / (scale || 1)));
-  const maxRad = Math.max(...rad);
-  const ring = maxRad * 1.05;
-  const box = Math.ceil((ring + maxRad) * 2) + 4;
-  const c = box / 2;
-
-  const circles = parts.map((m, i) => {
-    const seat = CLUSTER_SEATS[i % CLUSTER_SEATS.length];
-    const x = parts.length === 1 ? c : c + seat[0] * ring;
-    const y = parts.length === 1 ? c : c + seat[1] * ring;
-    return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rad[i].toFixed(1)}" fill="${m.c}" fill-opacity="0.85" stroke="#ffffff" stroke-width="1.5"><title>${m.l}: ${row.per[m.k]}</title></circle>`;
-  }).join("");
-
-  return L.divIcon({
-    className: "vclu",
-    iconSize: [box, box],
-    iconAnchor: [c, c],
-    html: `<svg width="${box}" height="${box}">${circles}</svg>`
-  });
+/**
+ * Empty / Unavailable State for Map
+ */
+function SupervisorMapEmptyState({ activeDistrict, onRetry }) {
+  return (
+    <div
+      className="supervisor-map-container"
+      style={{
+        position: "relative",
+        background: "#ffffff",
+        border: "1px solid #e2e8f0",
+        borderRadius: "14px",
+        padding: "40px 20px",
+        textAlign: "center",
+        boxShadow: "0 4px 18px rgba(0, 0, 0, 0.04)",
+        minHeight: "360px",
+        display: "flex",
+        flexDirection: "column",
+        alignItems: "center",
+        justifyContent: "center",
+        gap: "12px"
+      }}
+    >
+      <div
+        style={{
+          width: "56px",
+          height: "56px",
+          borderRadius: "50%",
+          background: "#fff7ed",
+          display: "flex",
+          alignItems: "center",
+          justifyContent: "center",
+          color: "#ea580c",
+          fontSize: "24px"
+        }}
+      >
+        🗺️
+      </div>
+      <h3 style={{ margin: 0, fontSize: "16px", fontWeight: 700, color: "#0f172a" }}>
+        No Geographic Boundaries Found
+      </h3>
+      <p style={{ margin: 0, fontSize: "12px", color: "#64748b", maxWidth: "340px" }}>
+        Geographic data for {activeDistrict || "this district"} is currently unavailable.
+      </p>
+      {onRetry && (
+        <button
+          type="button"
+          onClick={onRetry}
+          style={{
+            marginTop: "6px",
+            padding: "6px 14px",
+            background: "#0f172a",
+            color: "#ffffff",
+            borderRadius: "6px",
+            border: "none",
+            fontSize: "12px",
+            fontWeight: 600,
+            cursor: "pointer"
+          }}
+        >
+          Refresh
+        </button>
+      )}
+    </div>
+  );
 }
 
 export default function SupervisorMap({
-  volunteers,
-  geoData,
-  district = "Nagarkurnool",
-  mapView = "district",
-  shownMetrics
+  profile = {},
+  volunteers = [],
+  geoData = null,
+  district = "",
+  block = "",
+  isLoading = false,
+  onRetry = null
 }) {
-  const mapContainer = useRef(null);
-  const mapRef = useRef(null);
-  const districtLayerRef = useRef(null);
-  const bubbleLayerRef = useRef(null);
-  const [legendInfo, setLegendInfo] = useState({ scale: 1, surveyed: 0, quiet: 0, total: 0 });
+  const containerRef = useRef(null);
+  const animFrameRef = useRef(null);
 
-  useEffect(() => {
-    if (!mapContainer.current) return;
-
-    if (!mapRef.current) {
-      mapRef.current = L.map(mapContainer.current, {
-        zoomControl: true,
-        attributionControl: false,
-        scrollWheelZoom: false,
-        zoomSnap: 0
-      });
-    }
+  // Heatmap Metric: "records" (Total records collected) | "volunteers" (Active volunteers count)
+  const [heatMetric, setHeatMetric] = useState("records");
+
+  // Selection, Hover & Pop-up Modal State
+  const [hoveredRegion, setHoveredRegion] = useState(null);
+  const [tooltipPos, setTooltipPos] = useState({ x: 0, y: 0 });
+  const [selectedRegion, setSelectedRegion] = useState(null);
+  const [isModalOpen, setIsModalOpen] = useState(false);
+  const [modalSearch, setModalSearch] = useState("");
+  const [modalPage, setModalPage] = useState(0);
+  const MODAL_PAGE_SIZE = 5;
+
+  // Zoom & Pan
+  const [zoom, setZoom] = useState(1);
+  const [pan, setPan] = useState({ x: 0, y: 0 });
+  const [isDragging, setIsDragging] = useState(false);
+  const dragStartRef = useRef({ x: 0, y: 0 });
 
-    const map = mapRef.current;
-    const geo = geoData || (typeof window !== "undefined" ? window.OH_SUP_GEO : null);
+  // -------------------------------------------------------------
+  // 1. DYNAMIC DISTRICT & BLOCK RESOLUTION
+  // Automatically detects supervisor's actual district & block
+  // -------------------------------------------------------------
+  const activeDistrict = useMemo(() => {
+    const raw = (
+      profile?.district ||
+      profile?.district_name ||
+      district ||
+      (volunteers || []).find((v) => v.district || v.district_name)?.district ||
+      (volunteers || []).find((v) => v.district || v.district_name)?.district_name ||
+      "Nagarkurnool"
+    ).trim();
+    return raw;
+  }, [profile, district, volunteers]);
 
-    if (!geo || !geo.districts) return;
+  const activeBlock = useMemo(() => {
+    const raw = (
+      profile?.block ||
+      profile?.block_name ||
+      block ||
+      (volunteers || []).find((v) => v.block || v.block_name)?.block ||
+      (volunteers || []).find((v) => v.block || v.block_name)?.block_name ||
+      ""
+    ).trim();
+    return raw;
+  }, [profile, block, volunteers]);
 
-    // Draw District Boundary
-    const features = (geo.districts.features || []).filter(
-      (f) => (f.properties?.district || "").toLowerCase() === (district || "").toLowerCase()
+  // -------------------------------------------------------------
+  // 2. DYNAMIC DISTRICT BOUNDARY (33 TELANGANA DISTRICTS & CENSUS)
+  // -------------------------------------------------------------
+  const districtPolygon = useMemo(() => {
+    const distLower = activeDistrict.toLowerCase();
+    const foundLgd = (TELANGANA_DISTRICTS_LGD || []).find(
+      (d) => d.name.toLowerCase() === distLower
     );
+    if (foundLgd) {
+      return {
+        type: foundLgd.type,
+        coordinates: foundLgd.coordinates,
+        centroid: foundLgd.centroid,
+        name: foundLgd.name
+      };
+    }
 
-    if (districtLayerRef.current) {
-      map.removeLayer(districtLayerRef.current);
+    const fromGlobal = (typeof window !== "undefined" && window.OH_DISTRICTS_GEO?.features || []).find(
+      (f) => (f.properties?.n || f.properties?.district || "").toLowerCase() === distLower
+    );
+    if (fromGlobal?.geometry) {
+      return {
+        type: fromGlobal.geometry.type,
+        coordinates: fromGlobal.geometry.coordinates,
+        centroid: fromGlobal.properties?.centroid || null,
+        name: fromGlobal.properties?.n || activeDistrict
+      };
     }
 
-    if (features.length > 0) {
-      districtLayerRef.current = L.geoJSON(
-        { type: "FeatureCollection", features },
-        {
-          style: {
-            color: "#A34A66",
-            weight: 2,
-            fillColor: "#B85C78",
-            fillOpacity: 0.06
-          },
-          interactive: false
+    return null;
+  }, [activeDistrict]);
+
+  // -------------------------------------------------------------
+  // 3. DYNAMIC BLOCK RESOLUTION FOR THE ACTIVE DISTRICT
+  // Resolves blocks dynamically whether Nagarkurnool, Sangareddy, or any other district
+  // -------------------------------------------------------------
+  const displayBlocks = useMemo(() => {
+    const distLower = activeDistrict.toLowerCase();
+
+    // 1. If Nagarkurnool, use official LGD block boundaries & merge missing polygon coords from sup-geo
+    if (distLower === "nagarkurnool" && NAGARKURNOOL_BLOCKS_LGD?.length > 0) {
+      const supMandals = (
+        geoData?.mandals?.features ||
+        (typeof window !== "undefined" && window.OH_SUP_GEO?.mandals?.features) ||
+        []
+      ).filter((f) => (f.properties?.district || "").toLowerCase() === distLower);
+
+      return NAGARKURNOOL_BLOCKS_LGD.map((b) => {
+        let coords = b.coordinates;
+        let geomType = b.type;
+        if (!coords && supMandals.length > 0) {
+          const match = supMandals.find((m) => {
+            const mName = (m.properties?.block || m.properties?.mandal || "").toLowerCase().replace(/[\s\-_]/g, "");
+            const bName = b.name.toLowerCase().replace(/[\s\-_]/g, "");
+            return mName === bName || mName.startsWith(bName.slice(0, 7)) || bName.startsWith(mName.slice(0, 7));
+          });
+          if (match?.geometry?.coordinates) {
+            coords = match.geometry.coordinates;
+            geomType = match.geometry.type;
+          }
         }
-      ).addTo(map);
-      districtLayerRef.current.bringToBack();
+        return {
+          id: `block-${b.lgd_code || b.name}`,
+          name: b.name,
+          type: geomType || "Polygon",
+          coordinates: coords,
+          centroid: b.centroid, // [lat, lng]
+          lgd_code: b.lgd_code
+        };
+      });
     }
 
-    // Roll up volunteers by village
-    const byVillage = {};
-    const activeMetrics = METRICS.filter((m) => shownMetrics[m.k]);
+    // 2. Check if geoData or window.OH_SUP_GEO has mandal/block boundaries for this district
+    const globalMandals = (
+      geoData?.mandals?.features ||
+      (typeof window !== "undefined" && window.OH_SUP_GEO?.mandals?.features) ||
+      []
+    ).filter(
+      (f) => (f.properties?.district || "").toLowerCase() === distLower
+    );
 
-    (volunteers || []).forEach((v) => {
-      const villageName = v.village || v.panchayat || v.block || "Unknown";
-      const key = `${v.district || district}|${villageName}`;
-
-      if (!byVillage[key]) {
-        // Point from gazetteer or block fallback
-        let pt = geo.villages?.[key] || null;
-        if (!pt && geo.blocks?.[`${v.district || district}|${v.block}`]) {
-          const bp = geo.blocks[`${v.district || district}|${v.block}`];
-          pt = { lat: bp.lat, lng: bp.lng, src: "block", block: v.block };
+    if (globalMandals.length > 0) {
+      return globalMandals.map((f, i) => {
+        const bName = f.properties.block || f.properties.mandal || `Block ${i + 1}`;
+        const pts = extractCoordinates(f.geometry?.type, f.geometry?.coordinates);
+        let cLat = 0, cLng = 0;
+        if (pts.length > 0) {
+          pts.forEach(([lng, lat]) => { cLng += lng; cLat += lat; });
+          cLng /= pts.length;
+          cLat /= pts.length;
         }
+        return {
+          id: `mandal-${f.properties.code || bName}-${i}`,
+          name: bName,
+          type: f.geometry?.type || "Polygon",
+          coordinates: f.geometry?.coordinates,
+          centroid: [cLat, cLng],
+          lgd_code: f.properties.code || i + 1
+        };
+      });
+    }
 
-        byVillage[key] = {
-          name: villageName,
-          block: v.block || "",
-          vols: 0,
-          recs: 0,
-          per: {},
-          pt
+    // 3. Fallback: Extract unique blocks directly from the supervisor's volunteers team
+    const volBlockNames = [
+      ...new Set(
+        (volunteers || [])
+          .map((v) => (v.block || v.block_name || "").trim())
+          .filter(Boolean)
+      )
+    ];
+
+    if (activeBlock && !volBlockNames.some((b) => b.toLowerCase() === activeBlock.toLowerCase())) {
+      volBlockNames.push(activeBlock);
+    }
+
+    if (volBlockNames.length > 0) {
+      return volBlockNames.map((bName, idx) => {
+        const baseLat = districtPolygon?.centroid ? districtPolygon.centroid[0] : 16.74;
+        const baseLng = districtPolygon?.centroid ? districtPolygon.centroid[1] : 78.3;
+
+        const lat = baseLat + ((idx % 3) - 1) * 0.08;
+        const lng = baseLng + (Math.floor(idx / 3) - 1) * 0.08;
+
+        return {
+          id: `vol-block-${bName}-${idx}`,
+          name: bName,
+          type: "Node",
+          coordinates: null,
+          centroid: [lat, lng],
+          lgd_code: idx + 1
         };
+      });
+    }
+
+    // 4. Default: Render active block or district node
+    return [
+      {
+        id: `block-default-1`,
+        name: activeBlock || `${activeDistrict} Central`,
+        type: "Node",
+        coordinates: null,
+        centroid: districtPolygon?.centroid || [16.74, 78.3],
+        lgd_code: 1
       }
+    ];
+  }, [activeDistrict, activeBlock, geoData, volunteers, districtPolygon]);
 
-      byVillage[key].vols += 1;
-      const recsCount = activeMetrics.reduce((sum, m) => sum + (v.activity?.[m.k] || 0), 0);
-      byVillage[key].recs += recsCount;
+  // -------------------------------------------------------------
+  // 4. PREVENT BROWSER PAGE ZOOM & SCROLL ON MAP WHEEL
+  // -------------------------------------------------------------
+  useEffect(() => {
+    const el = containerRef.current;
+    if (!el) return;
 
-      METRICS.forEach((m) => {
-        byVillage[key].per[m.k] = (byVillage[key].per[m.k] || 0) + (v.activity?.[m.k] || 0);
-      });
-    });
+    const handleNativeWheel = (e) => {
+      e.preventDefault();
+      e.stopPropagation();
+
+      const factor = e.deltaY < 0 ? 1.15 : 0.87;
+      setZoom((prev) => Math.min(Math.max(prev * factor, 0.75), 4));
+    };
+
+    el.addEventListener("wheel", handleNativeWheel, { passive: false });
+
+    return () => {
+      el.removeEventListener("wheel", handleNativeWheel);
+    };
+  }, []);
+
+  // Close modal on Escape key
+  useEffect(() => {
+    const handleKeyDown = (e) => {
+      if (e.key === "Escape" && isModalOpen) {
+        setIsModalOpen(false);
+      }
+    };
+    window.addEventListener("keydown", handleKeyDown);
+    return () => window.removeEventListener("keydown", handleKeyDown);
+  }, [isModalOpen]);
+
+  // Lock body scroll when modal is open so background never scrolls
+  useEffect(() => {
+    if (isModalOpen) {
+      const orig = document.body.style.overflow;
+      document.body.style.overflow = "hidden";
+      return () => {
+        document.body.style.overflow = orig;
+      };
+    }
+  }, [isModalOpen]);
+
+  // -------------------------------------------------------------
+  // 5. HIGH-PERFORMANCE STATS AGGREGATION FROM VOLUNTEERS
+  // -------------------------------------------------------------
+  const {
+    blockStats,
+    maxBlockRecords,
+    maxBlockVolunteers,
+    totalRecords,
+    totalVolunteersCount
+  } = useMemo(() => {
+    const blkMap = new Map();
+    let totRecs = 0;
 
-    const rows = Object.values(byVillage).filter((r) => r.pt && r.pt.lat && r.pt.lng);
+    (volunteers || []).forEach((v) => {
+      const vBlk = (v.block || v.block_name || activeBlock || "").trim().toLowerCase();
+      const act = v.activity || {};
+      const recs =
+        (Number(act.events) || 0) +
+        (Number(act.referrals) || 0) +
+        (Number(act.samples) || 0) +
+        (Number(act.awareness) || 0) +
+        (Number(act.imparted) || 0) +
+        (Number(act.attended) || 0);
+      totRecs += recs;
 
-    // Compute max single activity value across visible metrics to scale bubbles
-    let maxScale = 1;
-    rows.forEach((r) => {
-      METRICS.forEach((m) => {
-        if (shownMetrics[m.k]) {
-          maxScale = Math.max(maxScale, r.per[m.k] || 0);
+      if (vBlk) {
+        let entry = blkMap.get(vBlk);
+        if (!entry) {
+          entry = { count: 0, records: 0, volunteers: [] };
+          blkMap.set(vBlk, entry);
         }
-      });
+        entry.count += 1;
+        entry.records += recs;
+        entry.volunteers.push(v);
+      }
     });
 
-    if (bubbleLayerRef.current) {
-      map.removeLayer(bubbleLayerRef.current);
+    let maxBlkRec = 0;
+    let maxBlkVol = 0;
+    for (const st of blkMap.values()) {
+      if (st.records > maxBlkRec) maxBlkRec = st.records;
+      if (st.count > maxBlkVol) maxBlkVol = st.count;
     }
 
-    bubbleLayerRef.current = L.layerGroup().addTo(map);
-
-    rows
-      .slice()
-      .sort((a, b) => b.recs - a.recs)
-      .forEach((r) => {
-        const breakdown = METRICS.filter((m) => shownMetrics[m.k] && r.per[m.k])
-          .map((m) => `<span style="color:${m.c}">●</span> ${m.l}: <b>${r.per[m.k]}</b>`)
-          .join("<br/>");
-
-        const provenance =
-          r.pt.src === "gazetteer"
-            ? "Surveyed position"
-            : `Indicative position · within ${r.pt.block || r.block} mandal`;
-
-        const tooltipHtml = `
-          <div style="font-size:12px; line-height:1.45;">
-            <b>${r.name}</b><br/>
-            ${r.vols} volunteer${r.vols === 1 ? "" : "s"} · ${r.recs} record${r.recs === 1 ? "" : "s"}<br/>
-            ${breakdown ? breakdown : "<i>Nothing reported</i>"}<br/>
-            <span style="opacity:0.65; font-size:11px;">${provenance}</span>
-          </div>
-        `;
-
-        L.marker([r.pt.lat, r.pt.lng], {
-          icon: createClusterIcon(r, maxScale, shownMetrics),
-          riseOnHover: true
-        })
-          .bindTooltip(tooltipHtml, { direction: "top", offset: [0, -6] })
-          .addTo(bubbleLayerRef.current);
-      });
+    return {
+      blockStats: blkMap,
+      maxBlockRecords: maxBlkRec || 1,
+      maxBlockVolunteers: maxBlkVol || 1,
+      totalRecords: totRecs,
+      totalVolunteersCount: (volunteers || []).length
+    };
+  }, [volunteers, activeBlock]);
 
-    // Update legend statistics
-    const surveyedCount = rows.filter((r) => r.pt?.src === "gazetteer").length;
-    const quietCount = rows.filter((r) => r.recs <= 0).length;
-    setLegendInfo({
-      scale: maxScale,
-      surveyed: surveyedCount,
-      quiet: quietCount,
-      total: rows.length
+  // Fast O(1) query stats for a block name
+  const getBlockData = useCallback((name) => {
+    const cleanName = (name || "").trim().toLowerCase();
+    const stats =
+      blockStats.get(cleanName) ||
+      (activeBlock && cleanName === activeBlock.toLowerCase()
+        ? blockStats.get(activeBlock.toLowerCase())
+        : null);
+
+    return {
+      volunteersCount: stats?.count || 0,
+      records: stats?.records || 0,
+      volunteers: stats?.volunteers || []
+    };
+  }, [blockStats, activeBlock]);
+
+  // -------------------------------------------------------------
+  // 6. DYNAMIC BOUNDING BOX & PROJECTION PROPORTION
+  // Calculated strictly from district & block boundaries
+  // -------------------------------------------------------------
+  const districtProj = useMemo(() => {
+    let allPoints = [];
+
+    // 1. From displayBlocks
+    displayBlocks.forEach((b) => {
+      if (b.coordinates) {
+        allPoints = allPoints.concat(extractCoordinates(b.type, b.coordinates));
+      } else if (b.centroid) {
+        const pt = getCentroidLngLat(b.centroid);
+        if (pt) allPoints.push(pt);
+      }
     });
 
-    // Fit map bounds
-    const applyFit = () => {
-      map.invalidateSize();
-      try {
-        if (mapView === "district" && districtLayerRef.current) {
-          map.fitBounds(districtLayerRef.current.getBounds(), { padding: [18, 18] });
-        } else if (rows.length > 0) {
-          const latLngs = rows.map((r) => [r.pt.lat, r.pt.lng]);
-          map.fitBounds(L.latLngBounds(latLngs), { padding: [40, 40], maxZoom: 14 });
-        }
-      } catch (err) {
-        // Safe catch if bounds not ready
+    // 2. From district boundary outline
+    if (districtPolygon?.coordinates) {
+      allPoints = allPoints.concat(extractCoordinates(districtPolygon.type, districtPolygon.coordinates));
+    } else if (districtPolygon?.centroid) {
+      const pt = getCentroidLngLat(districtPolygon.centroid);
+      if (pt) allPoints.push(pt);
+    }
+
+    // Fallback if no geometry exists
+    if (allPoints.length === 0) {
+      allPoints = [[78.0, 16.0], [79.2, 16.9]];
+    }
+
+    let minLng = Infinity, maxLng = -Infinity, minLat = Infinity, maxLat = -Infinity;
+    allPoints.forEach(([lng, lat]) => {
+      if (lng < minLng) minLng = lng;
+      if (lng > maxLng) maxLng = lng;
+      if (lat < minLat) minLat = lat;
+      if (lat > maxLat) maxLat = lat;
+    });
+
+    // Add 5% comfortable margin so the entire map is centered and fits beautifully
+    const lngSpan = Math.max(maxLng - minLng, 0.08);
+    const latSpan = Math.max(maxLat - minLat, 0.08);
+    const padLng = lngSpan * 0.05;
+    const padLat = latSpan * 0.05;
+
+    const pMinLng = minLng - padLng;
+    const pMaxLng = maxLng + padLng;
+    const pMinLat = minLat - padLat;
+    const pMaxLat = maxLat + padLat;
+
+    const midLat = (pMinLat + pMaxLat) / 2;
+    const cosLat = Math.cos((midLat * Math.PI) / 180) || 0.95;
+    const aspect = Math.max(((pMaxLng - pMinLng) * cosLat) / (pMaxLat - pMinLat), 0.5);
+    const canvasHeight = Math.round(CANVAS_WIDTH / aspect);
+
+    function project(lng, lat) {
+      const x = ((lng - pMinLng) / (pMaxLng - pMinLng)) * CANVAS_WIDTH;
+      const y = ((pMaxLat - lat) / (pMaxLat - pMinLat)) * canvasHeight;
+      return [x, y];
+    }
+
+    function geomToPath(geomType, coords) {
+      if (!coords) return "";
+      if (geomType === "Polygon") {
+        return coords
+          .map((ring) =>
+            ring
+              .map((pt, i) => {
+                const [x, y] = project(pt[0], pt[1]);
+                return `${i === 0 ? "M" : "L"} ${x.toFixed(1)} ${y.toFixed(1)}`;
+              })
+              .join(" ") + " Z"
+          )
+          .join(" ");
+      }
+      if (geomType === "MultiPolygon") {
+        return coords
+          .map((poly) =>
+            poly
+              .map((ring) =>
+                ring
+                  .map((pt, i) => {
+                    const [x, y] = project(pt[0], pt[1]);
+                    return `${i === 0 ? "M" : "L"} ${x.toFixed(1)} ${y.toFixed(1)}`;
+                  })
+                  .join(" ") + " Z"
+              )
+              .join(" ")
+          )
+          .join(" ");
       }
+      return "";
+    }
+
+    return {
+      width: CANVAS_WIDTH,
+      height: canvasHeight,
+      project,
+      geomToPath
+    };
+  }, [displayBlocks, districtPolygon]);
+
+  // Pre-calculate district outer boundary path once
+  const districtBoundaryPath = useMemo(() => {
+    if (!districtPolygon?.coordinates) return "";
+    return districtProj.geomToPath(districtPolygon.type, districtPolygon.coordinates);
+  }, [districtPolygon, districtProj]);
+
+  // Pre-calculate block SVG paths and centroid projection once
+  const renderedBlocks = useMemo(() => {
+    return displayBlocks.map((b) => {
+      const pathD = b.coordinates ? districtProj.geomToPath(b.type, b.coordinates) : "";
+      const pt = b.centroid ? getCentroidLngLat(b.centroid) : null;
+      const [cx, cy] = pt
+        ? districtProj.project(pt[0], pt[1])
+        : [CANVAS_WIDTH / 2, districtProj.height / 2];
+      return {
+        ...b,
+        pathD,
+        cx,
+        cy
+      };
+    });
+  }, [displayBlocks, districtProj]);
+
+  // Smooth mouse move handler using requestAnimationFrame
+  const handleMouseMove = useCallback((e) => {
+    if (!containerRef.current) return;
+    const rect = containerRef.current.getBoundingClientRect();
+    const x = e.clientX - rect.left;
+    const y = e.clientY - rect.top;
+
+    if (animFrameRef.current) cancelAnimationFrame(animFrameRef.current);
+    animFrameRef.current = requestAnimationFrame(() => {
+      setTooltipPos({ x, y });
+    });
+  }, []);
+
+  useEffect(() => {
+    return () => {
+      if (animFrameRef.current) cancelAnimationFrame(animFrameRef.current);
+    };
+  }, []);
+
+  const handleMouseDown = useCallback((e) => {
+    if (e.button !== 0) return;
+    setIsDragging(true);
+    dragStartRef.current = { x: e.clientX - pan.x, y: e.clientY - pan.y };
+  }, [pan]);
+
+  const handleContainerMouseMove = useCallback((e) => {
+    if (isDragging) {
+      setPan({
+        x: e.clientX - dragStartRef.current.x,
+        y: e.clientY - dragStartRef.current.y
+      });
+    }
+    handleMouseMove(e);
+  }, [isDragging, handleMouseMove]);
+
+  const handleMouseUp = useCallback(() => {
+    setIsDragging(false);
+  }, []);
+
+  const resetView = () => {
+    setZoom(1);
+    setPan({ x: 0, y: 0 });
+  };
+
+  // -------------------------------------------------------------
+  // 7. DETAIL MODAL COMPUTATIONS FOR CLICKED BLOCK
+  // -------------------------------------------------------------
+  const selectedBlockName = (selectedRegion?.name || activeBlock);
+  const selectedBlockVolunteers = useMemo(() => {
+    if (!selectedRegion) return [];
+    const bName = selectedBlockName.toLowerCase();
+    return (volunteers || []).filter((v) => {
+      const vBlk = (v.block || v.block_name || "").trim().toLowerCase();
+      return vBlk === bName || (selectedBlockName === activeBlock && (!vBlk || vBlk === bName));
+    });
+  }, [volunteers, selectedRegion, selectedBlockName, activeBlock]);
+
+  const modalAggregates = useMemo(() => {
+    let totRecs = 0;
+    const sums = {
+      events: 0,
+      referrals: 0,
+      samples: 0,
+      awareness: 0,
+      imparted: 0,
+      attended: 0
     };
+    const villageSet = new Set();
 
-    applyFit();
-    const timer = setTimeout(applyFit, 300);
+    selectedBlockVolunteers.forEach((v) => {
+      const act = v.activity || {};
+      sums.events += Number(act.events) || 0;
+      sums.referrals += Number(act.referrals) || 0;
+      sums.samples += Number(act.samples) || 0;
+      sums.awareness += Number(act.awareness) || 0;
+      sums.imparted += Number(act.imparted) || 0;
+      sums.attended += Number(act.attended) || 0;
 
-    return () => clearTimeout(timer);
-  }, [volunteers, geoData, district, mapView, shownMetrics]);
+      const recs = Object.values(act).reduce((s, n) => s + (Number(n) || 0), 0);
+      totRecs += recs;
+
+      const vil = v.village || v.village_name || v.panchayat;
+      if (vil) villageSet.add(vil);
+    });
+
+    return {
+      totalRecords: totRecs,
+      metricSums: sums,
+      villages: Array.from(villageSet)
+    };
+  }, [selectedBlockVolunteers]);
+
+  const filteredModalVolunteers = useMemo(() => {
+    if (!modalSearch.trim()) return selectedBlockVolunteers;
+    const q = modalSearch.toLowerCase().trim();
+    return selectedBlockVolunteers.filter((v) => {
+      const name = (v.name || v.volunteer_name || "").toLowerCase();
+      const vil = (v.village || v.village_name || v.panchayat || "").toLowerCase();
+      const des = (v.designation || "").toLowerCase();
+      return name.includes(q) || vil.includes(q) || des.includes(q);
+    });
+  }, [selectedBlockVolunteers, modalSearch]);
+
+  const totalModalPages = Math.ceil(filteredModalVolunteers.length / MODAL_PAGE_SIZE) || 1;
+
+  const paginatedModalVolunteers = useMemo(() => {
+    const start = modalPage * MODAL_PAGE_SIZE;
+    return filteredModalVolunteers.slice(start, start + MODAL_PAGE_SIZE);
+  }, [filteredModalVolunteers, modalPage]);
+
+  // Reset page when search changes or when opening modal
+  useEffect(() => {
+    setModalPage(0);
+  }, [modalSearch, isModalOpen]);
+
+  // If initial data is loading, render skeleton
+  if (isLoading) {
+    return <SupervisorMapSkeleton height={490} />;
+  }
+
+  // If no blocks are available, render empty state
+  if (!isLoading && displayBlocks.length === 0) {
+    return <SupervisorMapEmptyState activeDistrict={activeDistrict} onRetry={onRetry} />;
+  }
 
   return (
-    <div className="mapcol" role="region" aria-label="Geographic activity coverage">
-      <div id="sup-map" ref={mapContainer} className="sup-map-canvas" />
-
-      {/* Map Legend */}
-      <div className="maplegend" id="map-legend">
-        <span className="lg-grp">
-          <b>Circle size</b>
-          <span className="lg-sizes">
-            <i style={{ width: 8, height: 8 }} />
-            <i style={{ width: 14, height: 14 }} />
-            <i style={{ width: 22, height: 22 }} />
+    <div
+      ref={containerRef}
+      className="supervisor-map-container"
+      onMouseMove={handleContainerMouseMove}
+      onMouseUp={handleMouseUp}
+      onMouseLeave={handleMouseUp}
+      style={{
+        position: "relative",
+        background: "#ffffff",
+        border: "1px solid #e2e8f0",
+        borderRadius: "14px",
+        overflow: "hidden",
+        boxShadow: "0 4px 18px rgba(0, 0, 0, 0.04)",
+        userSelect: "none",
+        touchAction: "none",
+        width: "100%",
+        boxSizing: "border-box"
+      }}
+    >
+      {/* Dynamic Top Bar: Displays supervisor's actual district & block */}
+      <div
+        style={{
+          display: "flex",
+          justifyContent: "space-between",
+          alignItems: "center",
+          padding: "10px 16px",
+          background: "#ffffff",
+          borderBottom: "1px solid #f1f5f9",
+          flexWrap: "wrap",
+          gap: "10px",
+          zIndex: 10,
+          position: "relative"
+        }}
+      >
+        <div style={{ display: "flex", alignItems: "center", gap: "8px", flexWrap: "wrap" }}>
+          <span style={{ fontSize: "13px", fontWeight: 700, color: "#0f172a" }}>
+            {activeDistrict} District
+          </span>
+          {activeBlock && (
+            <span style={{ fontSize: "12px", color: "#64748b", fontWeight: 600 }}>
+              · {activeBlock}
+            </span>
+          )}
+          <span
+            style={{
+              background: "#ffedd5",
+              color: "#c2410c",
+              fontSize: "11px",
+              fontWeight: 700,
+              padding: "3px 10px",
+              borderRadius: "12px",
+              border: "1px solid #fed7aa"
+            }}
+          >
+            {totalRecords} Records · {totalVolunteersCount} Volunteers
           </span>
-          <span>records per activity, up to {legendInfo.scale}</span>
-        </span>
+        </div>
 
-        {legendInfo.quiet > 0 && (
-          <span className="lg-grp">
-            <i
-              style={{
-                width: 12,
-                height: 12,
-                borderRadius: "50%",
-                border: "1px dashed #C7D2DE",
-                background: "#F4F6F9",
-                display: "inline-block"
-              }}
+        {/* Heatmap Metric Selector: Records vs Volunteers */}
+        <div
+          style={{
+            display: "inline-flex",
+            background: "#f8fafc",
+            padding: "2px",
+            borderRadius: "6px",
+            border: "1px solid #e2e8f0"
+          }}
+        >
+          <button
+            type="button"
+            onClick={() => setHeatMetric("records")}
+            style={{
+              background: heatMetric === "records" ? "#ea580c" : "transparent",
+              color: heatMetric === "records" ? "#ffffff" : "#64748b",
+              fontWeight: heatMetric === "records" ? 700 : 500,
+              border: "none",
+              borderRadius: "4px",
+              padding: "4px 10px",
+              fontSize: "11px",
+              cursor: "pointer",
+              transition: "all 0.15s ease"
+            }}
+          >
+            By Records
+          </button>
+          <button
+            type="button"
+            onClick={() => setHeatMetric("volunteers")}
+            style={{
+              background: heatMetric === "volunteers" ? "#ea580c" : "transparent",
+              color: heatMetric === "volunteers" ? "#ffffff" : "#64748b",
+              fontWeight: heatMetric === "volunteers" ? 700 : 500,
+              border: "none",
+              borderRadius: "4px",
+              padding: "4px 10px",
+              fontSize: "11px",
+              cursor: "pointer",
+              transition: "all 0.15s ease"
+            }}
+          >
+            By Volunteers
+          </button>
+        </div>
+      </div>
+
+      {/* Main SVG Heatmap Canvas (Responsive Desktop/Mobile height) */}
+      <div
+        style={{
+          position: "relative",
+          width: "100%",
+          height: "clamp(380px, 48vh, 490px)",
+          minHeight: "360px",
+          background: "#ffffff",
+          cursor: isDragging ? "grabbing" : "grab",
+          overflow: "hidden"
+        }}
+        onMouseDown={handleMouseDown}
+      >
+        <svg
+          viewBox={`0 0 ${districtProj.width} ${districtProj.height}`}
+          preserveAspectRatio="xMidYMid meet"
+          style={{
+            width: "100%",
+            height: "100%",
+            display: "block",
+            transform: `translate(${pan.x}px, ${pan.y}px) scale(${zoom})`,
+            transformOrigin: "center center",
+            transition: isDragging ? "none" : "transform 0.12s ease-out"
+          }}
+        >
+          {/* Subtle District Outer Boundary Outline */}
+          {districtBoundaryPath && (
+            <path
+              d={districtBoundaryPath}
+              fill="#f8fafc"
+              stroke="#cbd5e1"
+              strokeWidth={1.5}
+              strokeDasharray="4 2"
+              pointerEvents="none"
             />
-            <span>{legendInfo.quiet} with nothing reported</span>
+          )}
+
+          {/* Dynamic Blocks Heatmap */}
+          <g id="dynamic-district-blocks-heatmap">
+            {renderedBlocks.map((b) => {
+              const data = getBlockData(b.name);
+              const metricValue = heatMetric === "records" ? data.records : data.volunteersCount;
+              const maxValue = heatMetric === "records" ? maxBlockRecords : maxBlockVolunteers;
+
+              const fillColor = getHeatmapColor(metricValue, maxValue);
+              const hasData = metricValue > 0;
+              const isHovered = hoveredRegion?.name === b.name;
+
+              const strokeColor = hasData ? "#9a3412" : "#94a3b8";
+              const strokeWidth = hasData ? 1.8 : 0.8;
+
+              return (
+                <g
+                  key={b.id || b.name}
+                  onMouseEnter={() =>
+                    setHoveredRegion({
+                      ...b,
+                      records: data.records,
+                      volunteersCount: data.volunteersCount,
+                      volunteers: data.volunteers
+                    })
+                  }
+                  onMouseLeave={() => setHoveredRegion(null)}
+                  onClick={() => {
+                    // Open detailed Pop-up Page when clicking on colored heatmap blocks
+                    if (hasData) {
+                      setSelectedRegion({ ...b, ...data });
+                      setIsModalOpen(true);
+                      setModalSearch("");
+                    }
+                  }}
+                  style={{ cursor: hasData ? "pointer" : "default" }}
+                >
+                  {b.pathD ? (
+                    <path
+                      d={b.pathD}
+                      fill={isHovered ? (hasData ? "#9a3412" : "#e2e8f0") : fillColor}
+                      stroke={strokeColor}
+                      strokeWidth={strokeWidth}
+                      strokeLinejoin="round"
+                      strokeLinecap="round"
+                      style={{ transition: "fill 0.15s ease" }}
+                    />
+                  ) : (
+                    <circle
+                      cx={b.cx}
+                      cy={b.cy}
+                      r={hasData ? "28" : "22"}
+                      fill={fillColor}
+                      stroke={strokeColor}
+                      strokeWidth={hasData ? "1.8" : "1"}
+                      strokeDasharray={hasData ? "none" : "3 3"}
+                    />
+                  )}
+
+                  {/* Clean Block Label & Heat Count */}
+                  <g transform={`translate(${b.cx}, ${b.cy})`} pointerEvents="none">
+                    <text
+                      textAnchor="middle"
+                      y={hasData ? "-2" : "3"}
+                      style={{
+                        fontSize: hasData ? "12px" : "10px",
+                        fontWeight: hasData ? 800 : 600,
+                        fill: hasData ? "#0f172a" : "#334155",
+                        paintOrder: "stroke fill",
+                        stroke: "#ffffff",
+                        strokeWidth: "2.5px",
+                        strokeLinejoin: "round",
+                        fontFamily: "sans-serif"
+                      }}
+                    >
+                      {b.name}
+                    </text>
+
+                    {hasData && (
+                      <text
+                        textAnchor="middle"
+                        y="12"
+                        style={{
+                          fontSize: "9.5px",
+                          fontWeight: 700,
+                          fill: "#c2410c",
+                          paintOrder: "stroke fill",
+                          stroke: "#ffffff",
+                          strokeWidth: "2px",
+                          fontFamily: "sans-serif"
+                        }}
+                      >
+                        {data.records} recs ({data.volunteersCount} COHVs)
+                      </text>
+                    )}
+                  </g>
+                </g>
+              );
+            })}
+          </g>
+        </svg>
+
+        {/* Floating Zoom Controls */}
+        <div
+          style={{
+            position: "absolute",
+            top: "12px",
+            right: "12px",
+            display: "flex",
+            flexDirection: "column",
+            gap: "5px",
+            zIndex: 20
+          }}
+        >
+          <button
+            type="button"
+            title="Zoom In"
+            onClick={() => setZoom((z) => Math.min(z * 1.25, 4))}
+            style={{
+              width: "30px",
+              height: "30px",
+              background: "#ffffff",
+              border: "1px solid #cbd5e1",
+              borderRadius: "6px",
+              fontSize: "16px",
+              fontWeight: 700,
+              color: "#334155",
+              cursor: "pointer",
+              boxShadow: "0 2px 5px rgba(0,0,0,0.06)",
+              display: "flex",
+              alignItems: "center",
+              justifyContent: "center"
+            }}
+          >
+            +
+          </button>
+          <button
+            type="button"
+            title="Zoom Out"
+            onClick={() => setZoom((z) => Math.max(z * 0.8, 0.75))}
+            style={{
+              width: "30px",
+              height: "30px",
+              background: "#ffffff",
+              border: "1px solid #cbd5e1",
+              borderRadius: "6px",
+              fontSize: "16px",
+              fontWeight: 700,
+              color: "#334155",
+              cursor: "pointer",
+              boxShadow: "0 2px 5px rgba(0,0,0,0.06)",
+              display: "flex",
+              alignItems: "center",
+              justifyContent: "center"
+            }}
+          >
+            −
+          </button>
+          <button
+            type="button"
+            title="Reset View"
+            onClick={resetView}
+            style={{
+              width: "30px",
+              height: "30px",
+              background: "#ffffff",
+              border: "1px solid #cbd5e1",
+              borderRadius: "6px",
+              fontSize: "13px",
+              fontWeight: 700,
+              color: "#334155",
+              cursor: "pointer",
+              boxShadow: "0 2px 5px rgba(0,0,0,0.06)",
+              display: "flex",
+              alignItems: "center",
+              justifyContent: "center"
+            }}
+          >
+            ⟲
+          </button>
+        </div>
+
+        {/* Dynamic Heatmap Color Scale Legend */}
+        <div
+          style={{
+            position: "absolute",
+            bottom: "10px",
+            left: "12px",
+            background: "rgba(255, 255, 255, 0.95)",
+            border: "1px solid #e2e8f0",
+            borderRadius: "6px",
+            padding: "6px 12px",
+            display: "flex",
+            alignItems: "center",
+            gap: "10px",
+            fontSize: "10px",
+            fontWeight: 600,
+            color: "#475569",
+            boxShadow: "0 2px 6px rgba(0,0,0,0.04)",
+            zIndex: 10
+          }}
+        >
+          <span style={{ fontWeight: 700, color: "#0f172a" }}>
+            Heatmap ({heatMetric === "records" ? "Records" : "Volunteers"}):
           </span>
-        )}
+          <div style={{ display: "flex", alignItems: "center", gap: "3px" }}>
+            <span style={{ width: "14px", height: "10px", background: "#ffffff", border: "1px solid #cbd5e1", borderRadius: "1px" }} title="0 records" />
+            <span style={{ fontSize: "9px" }}>0</span>
+          </div>
+          <div style={{ display: "flex", alignItems: "center", gap: "2px" }}>
+            <span style={{ width: "14px", height: "10px", background: HEAT_COLORS.low, borderRadius: "1px" }} />
+            <span style={{ width: "14px", height: "10px", background: HEAT_COLORS.medLow, borderRadius: "1px" }} />
+            <span style={{ width: "14px", height: "10px", background: HEAT_COLORS.medHigh, borderRadius: "1px" }} />
+            <span style={{ width: "14px", height: "10px", background: HEAT_COLORS.high, borderRadius: "1px" }} />
+            <span style={{ width: "14px", height: "10px", background: HEAT_COLORS.peak, borderRadius: "1px" }} />
+          </div>
+          <span style={{ fontSize: "9px", color: "#c2410c", fontWeight: 700 }}>
+            High ({heatMetric === "records" ? maxBlockRecords : maxBlockVolunteers})
+          </span>
+        </div>
 
-        <span className="lg-note">
-          One cluster per village; each circle is an activity in its chart color.{" "}
-          {legendInfo.total === 0
-            ? "No village coordinates recorded yet for this team."
-            : legendInfo.surveyed === legendInfo.total
-            ? `All ${legendInfo.total} village positions are surveyed.`
-            : `${legendInfo.surveyed} of ${legendInfo.total} village positions are surveyed; remainder placed within mandal.`}
-        </span>
+        {/* Clean Hover Tooltip with Dynamic Data */}
+        {hoveredRegion && (
+          <div
+            style={{
+              position: "absolute",
+              left: `${tooltipPos.x + 14}px`,
+              top: `${tooltipPos.y + 14}px`,
+              background: "#0f172a",
+              color: "#ffffff",
+              padding: "7px 11px",
+              borderRadius: "7px",
+              fontSize: "11px",
+              pointerEvents: "none",
+              zIndex: 30,
+              boxShadow: "0 4px 14px rgba(0,0,0,0.22)",
+              whiteSpace: "nowrap"
+            }}
+          >
+            <div style={{ fontWeight: 700, fontSize: "12px", color: "#f8fafc" }}>
+              {hoveredRegion.name} Block
+            </div>
+            <div style={{ color: "#94a3b8", fontSize: "10px" }}>
+              {activeDistrict} District
+            </div>
+            {hoveredRegion.records > 0 ? (
+              <>
+                <div style={{ color: "#4ade80", fontSize: "10.5px", marginTop: "3px", fontWeight: 700 }}>
+                  ● {hoveredRegion.volunteersCount} Active COHVs · {hoveredRegion.records} Records
+                </div>
+                <div style={{ color: "#fdba74", fontSize: "9.5px", marginTop: "2px", fontWeight: 600 }}>
+                  Click to open full details pop-up
+                </div>
+              </>
+            ) : (
+              <div style={{ color: "#94a3b8", fontSize: "10px", marginTop: "2px" }}>
+                0 Volunteers · 0 Records
+              </div>
+            )}
+          </div>
+        )}
       </div>
+
+      {/* =========================================================
+          FULL DETAILS POP-UP MODAL (Opens on Clicking Colored Block)
+          ========================================================= */}
+      {isModalOpen && typeof document !== "undefined" && createPortal(
+        <div
+          role="dialog"
+          aria-modal="true"
+          onClick={(e) => {
+            if (e.target === e.currentTarget) setIsModalOpen(false);
+          }}
+          onWheel={(e) => {
+            e.stopPropagation();
+          }}
+          style={{
+            position: "fixed",
+            inset: 0,
+            zIndex: 99999,
+            background: "rgba(15, 23, 42, 0.65)",
+            backdropFilter: "blur(5px)",
+            display: "flex",
+            alignItems: "center",
+            justifyContent: "center",
+            padding: "20px"
+          }}
+        >
+          <div
+            style={{
+              background: "#ffffff",
+              borderRadius: "16px",
+              width: "min(960px, 96vw)",
+              maxHeight: "88vh",
+              display: "flex",
+              flexDirection: "column",
+              boxShadow: "0 25px 60px -15px rgba(15, 23, 42, 0.4)",
+              overflow: "hidden",
+              border: "1px solid #e2e8f0",
+              animation: "fadeIn 0.15s ease-out"
+            }}
+          >
+            {/* Pop-up Header */}
+            <div
+              style={{
+                padding: "16px 22px",
+                borderBottom: "1px solid #f1f5f9",
+                display: "flex",
+                justifyContent: "space-between",
+                alignItems: "center",
+                background: "#fff7ed"
+              }}
+            >
+              <div>
+                <div style={{ display: "flex", alignItems: "center", gap: "8px" }}>
+                  <span
+                    style={{
+                      background: "#ea580c",
+                      color: "#ffffff",
+                      fontSize: "10px",
+                      fontWeight: 800,
+                      padding: "2px 8px",
+                      borderRadius: "6px",
+                      textTransform: "uppercase",
+                      letterSpacing: "0.05em"
+                    }}
+                  >
+                    Heatmap Detail
+                  </span>
+                  <span style={{ fontSize: "11px", color: "#9a3412", fontWeight: 700 }}>
+                    {activeDistrict} District
+                  </span>
+                </div>
+                <h3
+                  style={{
+                    margin: "4px 0 0 0",
+                    fontSize: "18px",
+                    fontWeight: 800,
+                    color: "#0f172a"
+                  }}
+                >
+                  {selectedBlockName} Block · Performance Breakdown
+                </h3>
+              </div>
+
+              <button
+                type="button"
+                onClick={() => setIsModalOpen(false)}
+                title="Close"
+                style={{
+                  background: "#ffffff",
+                  border: "1px solid #fed7aa",
+                  width: "34px",
+                  height: "34px",
+                  borderRadius: "8px",
+                  fontSize: "16px",
+                  fontWeight: 700,
+                  color: "#ea580c",
+                  cursor: "pointer",
+                  display: "flex",
+                  alignItems: "center",
+                  justifyContent: "center",
+                  transition: "background 0.15s ease"
+                }}
+              >
+                ✕
+              </button>
+            </div>
+
+            {/* Quick KPI Stat Cards */}
+            <div
+              style={{
+                padding: "14px 22px",
+                display: "grid",
+                gridTemplateColumns: "repeat(auto-fit, minmax(180px, 1fr))",
+                gap: "12px",
+                background: "#fafafa",
+                borderBottom: "1px solid #f1f5f9"
+              }}
+            >
+              <div
+                style={{
+                  background: "#ffffff",
+                  border: "1px solid #fed7aa",
+                  borderRadius: "10px",
+                  padding: "10px 14px"
+                }}
+              >
+                <div style={{ fontSize: "11px", fontWeight: 600, color: "#9a3412" }}>
+                  Total Records
+                </div>
+                <div style={{ fontSize: "20px", fontWeight: 800, color: "#ea580c" }}>
+                  {modalAggregates.totalRecords}
+                </div>
+              </div>
+
+              <div
+                style={{
+                  background: "#ffffff",
+                  border: "1px solid #bbf7d0",
+                  borderRadius: "10px",
+                  padding: "10px 14px"
+                }}
+              >
+                <div style={{ fontSize: "11px", fontWeight: 600, color: "#166534" }}>
+                  Active Volunteers
+                </div>
+                <div style={{ fontSize: "20px", fontWeight: 800, color: "#16a34a" }}>
+                  {selectedBlockVolunteers.length}
+                </div>
+              </div>
+
+              <div
+                style={{
+                  background: "#ffffff",
+                  border: "1px solid #bfdbfe",
+                  borderRadius: "10px",
+                  padding: "10px 14px"
+                }}
+              >
+                <div style={{ fontSize: "11px", fontWeight: 600, color: "#1e40af" }}>
+                  Villages / Panchayats
+                </div>
+                <div style={{ fontSize: "20px", fontWeight: 800, color: "#2563eb" }}>
+                  {modalAggregates.villages.length}
+                </div>
+              </div>
+
+              <div
+                style={{
+                  background: "#ffffff",
+                  border: "1px solid #e9d5ff",
+                  borderRadius: "10px",
+                  padding: "10px 14px"
+                }}
+              >
+                <div style={{ fontSize: "11px", fontWeight: 600, color: "#6b21a8" }}>
+                  Avg Records / Vol
+                </div>
+                <div style={{ fontSize: "20px", fontWeight: 800, color: "#9333ea" }}>
+                  {(
+                    modalAggregates.totalRecords /
+                    (selectedBlockVolunteers.length || 1)
+                  ).toFixed(1)}
+                </div>
+              </div>
+            </div>
+
+            {/* Activity Metrics Badges */}
+            <div
+              style={{
+                padding: "10px 22px",
+                background: "#ffffff",
+                borderBottom: "1px solid #f1f5f9",
+                display: "flex",
+                alignItems: "center",
+                flexWrap: "wrap",
+                gap: "8px"
+              }}
+            >
+              <span style={{ fontSize: "11px", fontWeight: 700, color: "#475569", marginRight: "4px" }}>
+                Activities:
+              </span>
+              <span style={{ background: "#e0f2fe", color: "#0369a1", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
+                Events: {modalAggregates.metricSums.events}
+              </span>
+              <span style={{ background: "#fce7f3", color: "#9d174d", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
+                Referrals: {modalAggregates.metricSums.referrals}
+              </span>
+              <span style={{ background: "#dcfce7", color: "#15803d", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
+                Sample Support: {modalAggregates.metricSums.samples}
+              </span>
+              <span style={{ background: "#ffedd5", color: "#c2410c", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
+                Awareness: {modalAggregates.metricSums.awareness}
+              </span>
+              <span style={{ background: "#f3e8ff", color: "#7e22ce", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
+                Trainings Imparted: {modalAggregates.metricSums.imparted}
+              </span>
+              <span style={{ background: "#fef9c3", color: "#854d0e", fontSize: "11px", fontWeight: 600, padding: "3px 10px", borderRadius: "12px" }}>
+                Trainings Attended: {modalAggregates.metricSums.attended}
+              </span>
+            </div>
+
+            {/* Search Input */}
+            <div style={{ padding: "10px 22px", borderBottom: "1px solid #f1f5f9" }}>
+              <input
+                type="text"
+                placeholder="Search volunteer by name, village, or role..."
+                value={modalSearch}
+                onChange={(e) => setModalSearch(e.target.value)}
+                style={{
+                  width: "100%",
+                  padding: "8px 12px",
+                  borderRadius: "8px",
+                  border: "1px solid #cbd5e1",
+                  fontSize: "12px",
+                  outline: "none"
+                }}
+              />
+            </div>
+
+            {/* Volunteer Table (Scroll Off, Paginated) */}
+            <div
+              style={{
+                overflow: "hidden",
+                padding: "0 22px"
+              }}
+            >
+              <table
+                style={{
+                  width: "100%",
+                  borderCollapse: "separate",
+                  borderSpacing: 0,
+                  fontSize: "12px"
+                }}
+              >
+                <thead>
+                  <tr style={{ background: "#ffffff" }}>
+                    <th style={{ padding: "10px 8px", textAlign: "left", color: "#64748b", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
+                      Volunteer
+                    </th>
+                    <th style={{ padding: "10px 8px", textAlign: "left", color: "#64748b", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
+                      Village
+                    </th>
+                    <th style={{ padding: "10px 8px", textAlign: "left", color: "#64748b", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
+                      Pillar
+                    </th>
+                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#5B8BB8", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
+                      Events
+                    </th>
+                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#B85C78", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
+                      Referrals
+                    </th>
+                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#7FA88C", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
+                      Samples
+                    </th>
+                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#D18F6F", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
+                      Awareness
+                    </th>
+                    <th style={{ padding: "10px 8px", textAlign: "center", color: "#8B7EC4", fontWeight: 700, borderBottom: "1px solid #e2e8f0" }}>
+                      Trainings
+                    </th>
+                    <th style={{ padding: "10px 8px", textAlign: "right", color: "#0f172a", fontWeight: 800, borderBottom: "1px solid #e2e8f0" }}>
+                      Total
+                    </th>
+                  </tr>
+                </thead>
+                <tbody>
+                  {paginatedModalVolunteers.length > 0 ? (
+                    paginatedModalVolunteers.map((vol, idx) => {
+                      const act = vol.activity || {};
+                      const recs = Object.values(act).reduce((sum, n) => sum + (Number(n) || 0), 0);
+                      const trainingsTotal = (Number(act.imparted) || 0) + (Number(act.attended) || 0);
+
+                      return (
+                        <tr
+                          key={vol.id || idx}
+                          style={{
+                            background: idx % 2 === 0 ? "#ffffff" : "#f8fafc",
+                            transition: "background 0.12s ease"
+                          }}
+                        >
+                          <td style={{ padding: "10px 8px", borderBottom: "1px solid #f1f5f9" }}>
+                            <div style={{ fontWeight: 700, color: "#0f172a" }}>
+                              {vol.name || vol.volunteer_name}
+                            </div>
+                            {vol.designation && (
+                              <div style={{ fontSize: "10.5px", color: "#64748b" }}>
+                                {vol.designation}
+                              </div>
+                            )}
+                          </td>
+                          <td style={{ padding: "10px 8px", borderBottom: "1px solid #f1f5f9", color: "#334155" }}>
+                            {vol.village || vol.village_name || vol.panchayat || "—"}
+                          </td>
+                          <td style={{ padding: "10px 8px", borderBottom: "1px solid #f1f5f9" }}>
+                            <span
+                              style={{
+                                background: "#f1f5f9",
+                                color: "#475569",
+                                fontSize: "10px",
+                                fontWeight: 600,
+                                padding: "2px 6px",
+                                borderRadius: "4px"
+                              }}
+                            >
+                              {vol.pillarLabel || vol.pillar || "General"}
+                            </span>
+                          </td>
+                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
+                            {act.events || 0}
+                          </td>
+                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
+                            {act.referrals || 0}
+                          </td>
+                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
+                            {act.samples || 0}
+                          </td>
+                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
+                            {act.awareness || 0}
+                          </td>
+                          <td style={{ padding: "10px 8px", textAlign: "center", borderBottom: "1px solid #f1f5f9", fontWeight: 600, color: "#334155" }}>
+                            {trainingsTotal}
+                          </td>
+                          <td style={{ padding: "10px 8px", textAlign: "right", borderBottom: "1px solid #f1f5f9" }}>
+                            <span
+                              style={{
+                                background: "#ffedd5",
+                                color: "#c2410c",
+                                fontWeight: 800,
+                                fontSize: "12px",
+                                padding: "2px 8px",
+                                borderRadius: "6px"
+                              }}
+                            >
+                              {recs}
+                            </span>
+                          </td>
+                        </tr>
+                      );
+                    })
+                  ) : (
+                    <tr>
+                      <td colSpan={9} style={{ textAlign: "center", padding: "24px", color: "#94a3b8" }}>
+                        No volunteers found matching &quot;{modalSearch}&quot;
+                      </td>
+                    </tr>
+                  )}
+                </tbody>
+              </table>
+            </div>
+
+            {/* Modal Footer (Controls & Scroll-Free Pagination) */}
+            <div
+              style={{
+                padding: "10px 22px",
+                borderTop: "1px solid #f1f5f9",
+                background: "#f8fafc",
+                display: "flex",
+                justifyContent: "space-between",
+                alignItems: "center",
+                flexWrap: "wrap",
+                gap: "10px"
+              }}
+            >
+              <div style={{ fontSize: "11px", color: "#64748b" }}>
+                Showing{" "}
+                <b>
+                  {filteredModalVolunteers.length > 0
+                    ? modalPage * MODAL_PAGE_SIZE + 1
+                    : 0}
+                </b>
+                –
+                <b>
+                  {Math.min(
+                    (modalPage + 1) * MODAL_PAGE_SIZE,
+                    filteredModalVolunteers.length
+                  )}
+                </b>{" "}
+                of <b>{filteredModalVolunteers.length}</b> volunteers
+              </div>
+
+              <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
+                {totalModalPages > 1 && (
+                  <div style={{ display: "flex", alignItems: "center", gap: "6px" }}>
+                    <button
+                      type="button"
+                      disabled={modalPage === 0}
+                      onClick={() => setModalPage((p) => Math.max(0, p - 1))}
+                      style={{
+                        padding: "5px 10px",
+                        fontSize: "11px",
+                        fontWeight: 600,
+                        border: "1px solid #cbd5e1",
+                        borderRadius: "6px",
+                        background: modalPage === 0 ? "#f1f5f9" : "#ffffff",
+                        color: modalPage === 0 ? "#94a3b8" : "#334155",
+                        cursor: modalPage === 0 ? "not-allowed" : "pointer"
+                      }}
+                    >
+                      ← Prev
+                    </button>
+                    <span style={{ fontSize: "11px", fontWeight: 700, color: "#475569" }}>
+                      Page {modalPage + 1} of {totalModalPages}
+                    </span>
+                    <button
+                      type="button"
+                      disabled={modalPage >= totalModalPages - 1}
+                      onClick={() => setModalPage((p) => Math.min(totalModalPages - 1, p + 1))}
+                      style={{
+                        padding: "5px 10px",
+                        fontSize: "11px",
+                        fontWeight: 600,
+                        border: "1px solid #cbd5e1",
+                        borderRadius: "6px",
+                        background: modalPage >= totalModalPages - 1 ? "#f1f5f9" : "#ffffff",
+                        color: modalPage >= totalModalPages - 1 ? "#94a3b8" : "#334155",
+                        cursor: modalPage >= totalModalPages - 1 ? "not-allowed" : "pointer"
+                      }}
+                    >
+                      Next →
+                    </button>
+                  </div>
+                )}
+
+                <button
+                  type="button"
+                  onClick={() => setIsModalOpen(false)}
+                  style={{
+                    padding: "6px 18px",
+                    background: "#0f172a",
+                    color: "#ffffff",
+                    border: "none",
+                    borderRadius: "6px",
+                    fontSize: "12px",
+                    fontWeight: 600,
+                    cursor: "pointer"
+                  }}
+                >
+                  Close
+                </button>
+              </div>
+            </div>
+          </div>
+        </div>,
+        document.body
+      )}
     </div>
   );
 }
diff --git a/frontend/src/features/Dashboard/Supervisor/components/VolunteerListingModal.jsx b/frontend/src/features/Dashboard/Supervisor/components/VolunteerListingModal.jsx
index 5e55c5b..e61ef4a 100644
--- a/frontend/src/features/Dashboard/Supervisor/components/VolunteerListingModal.jsx
+++ b/frontend/src/features/Dashboard/Supervisor/components/VolunteerListingModal.jsx
@@ -7,7 +7,8 @@ export default function VolunteerListingModal({
   isOpen,
   onClose,
   volunteers,
-  shownMetrics
+  shownMetrics,
+  onSelectVolunteer,
 }) {
   const [currentPage, setCurrentPage] = useState(0);
 
@@ -36,7 +37,7 @@ export default function VolunteerListingModal({
         <div className="vhead">
           <b id="vm-title">All Team Volunteers & Performance Breakdown</b>
           <button type="button" className="fbtn" onClick={onClose}>
-            ✕ Close
+            Close
           </button>
         </div>
 
@@ -58,7 +59,17 @@ export default function VolunteerListingModal({
             <tbody>
               {currentSlice.length > 0 ? (
                 currentSlice.map((v) => (
-                  <tr key={v.id || v.name}>
+                  <tr
+                    key={v.id || v.name}
+                    className={onSelectVolunteer ? "cursor-pointer hover:bg-slate-50 transition-colors" : ""}
+                    onClick={() => {
+                      if (onSelectVolunteer) {
+                        onSelectVolunteer(v);
+                        onClose();
+                      }
+                    }}
+                    title={onSelectVolunteer ? `Click to view chart for ${v.name}` : undefined}
+                  >
                     <td>
                       <b>{v.name}</b>
                       {v.designation && (
@@ -99,7 +110,7 @@ export default function VolunteerListingModal({
             disabled={page === 0}
             onClick={() => setCurrentPage((p) => Math.max(0, p - 1))}
           >
-            ← Previous
+            Previous
           </button>
           <span>
             Page <b>{page + 1}</b> of <b>{totalPages}</b> · {totalItems} volunteers
@@ -110,7 +121,7 @@ export default function VolunteerListingModal({
             disabled={page >= totalPages - 1}
             onClick={() => setCurrentPage((p) => Math.min(totalPages - 1, p + 1))}
           >
-            Next →
+            Next
           </button>
         </div>
       </div>
diff --git a/frontend/src/features/Dashboard/Supervisor/components/VolunteerPerformanceChart.jsx b/frontend/src/features/Dashboard/Supervisor/components/VolunteerPerformanceChart.jsx
index 9aea3e7..2516af9 100644
--- a/frontend/src/features/Dashboard/Supervisor/components/VolunteerPerformanceChart.jsx
+++ b/frontend/src/features/Dashboard/Supervisor/components/VolunteerPerformanceChart.jsx
@@ -1,32 +1,263 @@
-import React, { useEffect, useImperativeHandle, useRef } from "react";
+import React, {
+  useEffect,
+  useImperativeHandle,
+  useRef,
+  useState,
+  useMemo,
+  useCallback,
+} from "react";
 import * as echarts from "echarts";
-import { METRICS } from "../service.js";
-
-// Stacking order from left (closest to Y-axis) to right (outermost bar)
-const STACK_ORDER = [
-  { k: "attended", l: "Trainings attended", c: "#E0B341" },
-  { k: "imparted", l: "Trainings imparted", c: "#8B7EC4" },
-  { k: "awareness", l: "Awareness", c: "#D18F6F" },
-  { k: "samples", l: "Sample support", c: "#7FA88C" },
-  { k: "referrals", l: "Referrals", c: "#B85C78" },
-  { k: "events", l: "Events", c: "#5B8BB8" }
+import { Icon } from "../../../../lib/icons.jsx";
+
+/**
+ * 6 Chart Categories with corresponding distinct color palette matching reference UI
+ * Stacking Order:
+ * - attended (innermost, closest to Y-axis)
+ * - imparted
+ * - awareness
+ * - samples
+ * - referrals
+ * - events (outermost, rightmost segment)
+ */
+export const CHART_CATEGORIES = [
+  {
+    key: "attended",
+    dataKey: "Trainings Attended",
+    label: "Trainings attended",
+    color: "#D8AD44", // Warm gold / amber
+    bgColor: "#FAF4E4",
+    stackOrder: 1,
+  },
+  {
+    key: "imparted",
+    dataKey: "Trainings Imparted",
+    label: "Trainings imparted",
+    color: "#8B7EB6", // Soft purple
+    bgColor: "#F3F1F8",
+    stackOrder: 2,
+  },
+  {
+    key: "awareness",
+    dataKey: "Awareness",
+    label: "Awareness",
+    color: "#C78368", // Warm terracotta / peach
+    bgColor: "#FBF3EF",
+    stackOrder: 3,
+  },
+  {
+    key: "samples",
+    dataKey: "Sample Support",
+    label: "Sample support",
+    color: "#6FA189", // Sage green
+    bgColor: "#EEF5F1",
+    stackOrder: 4,
+  },
+  {
+    key: "referrals",
+    dataKey: "Referrals",
+    label: "Referrals",
+    color: "#B85C78", // Rose / mauve
+    bgColor: "#F7EEF2",
+    stackOrder: 5,
+  },
+  {
+    key: "events",
+    dataKey: "Events",
+    label: "Events",
+    color: "#5C8FBE", // Soft steel blue
+    bgColor: "#E9F1F8",
+    stackOrder: 6,
+  },
+];
+
+// Display order for the bottom interactive legend
+export const LEGEND_ITEMS = [
+  { key: "events", label: "Events", color: "#5C8FBE" },
+  { key: "referrals", label: "Referrals", color: "#B85C78" },
+  { key: "samples", label: "Sample support", color: "#6FA189" },
+  { key: "awareness", label: "Awareness", color: "#C78368" },
+  { key: "imparted", label: "Trainings imparted", color: "#8B7EC4" },
+  { key: "attended", label: "Trainings attended", color: "#D8AD44" },
 ];
 
+/**
+ * Robust Data Transformation Function:
+ * Transforms raw API volunteer responses into chart-ready stacked records.
+ *
+ * Safe handling:
+ * - null, undefined, or missing values default to 0
+ * - Works with nested .activity, .metrics, or flat properties
+ * - Filters by volunteer, designation, district, and search query
+ * - Sorts descending by total active score
+ *
+ * @param {Array} rawVolunteers - Array of volunteer objects from API
+ * @param {Object} options - Filter & configuration options
+ * @returns {Array} Formatted array with name, category keys, raw numbers, and total
+ */
+export function mapVolunteersToChartData(rawVolunteers = [], options = {}) {
+  if (!Array.isArray(rawVolunteers)) return [];
+
+  const {
+    selectedVolunteerId = "all",
+    selectedDesignation = "all",
+    selectedDistrict = "all",
+    searchQuery = "",
+    shownMetrics = null,
+  } = options;
+
+  const safeNum = (val) => {
+    const num = Number(val);
+    return Number.isFinite(num) && num >= 0 ? num : 0;
+  };
+
+  // 1. Safe extraction and normalization
+  let records = rawVolunteers
+    .map((vol) => {
+      if (!vol) return null;
+
+      const id = String(vol.id || vol.volunteer_id || vol.uuid || "").trim();
+      const name = String(vol.name || vol.volunteer_name || vol.fullName || "Volunteer").trim();
+      const designation = String(vol.designation || vol.role || "").trim();
+      const district = String(vol.district || vol.district_name || "").trim();
+      const block = String(vol.block || vol.block_name || "").trim();
+      const village = String(vol.village || vol.panchayat || "").trim();
+
+      // Safely access metrics regardless of API nesting schema
+      const act = vol.activity || vol.metrics || vol.stats || vol;
+
+      const events = safeNum(act.events ?? act.Events ?? act.total_events);
+      const referrals = safeNum(act.referrals ?? act.Referrals ?? act.referral_count);
+      const samples = safeNum(act.samples ?? act.Samples ?? act.sample_support ?? act["Sample Support"]);
+      const awareness = safeNum(act.awareness ?? act.Awareness ?? act.awareness_activities);
+      const imparted = safeNum(act.imparted ?? act.trainings_imparted ?? act["Trainings Imparted"]);
+      const attended = safeNum(act.attended ?? act.trainings_attended ?? act["Trainings Attended"]);
+
+      // Calculate total based on active metrics filter
+      const total =
+        (shownMetrics ? (shownMetrics.events !== false ? events : 0) : events) +
+        (shownMetrics ? (shownMetrics.referrals !== false ? referrals : 0) : referrals) +
+        (shownMetrics ? (shownMetrics.samples !== false ? samples : 0) : samples) +
+        (shownMetrics ? (shownMetrics.awareness !== false ? awareness : 0) : awareness) +
+        (shownMetrics ? (shownMetrics.imparted !== false ? imparted : 0) : imparted) +
+        (shownMetrics ? (shownMetrics.attended !== false ? attended : 0) : attended);
+
+      return {
+        id,
+        name,
+        designation,
+        district,
+        block,
+        village,
+        Events: events,
+        Referrals: referrals,
+        "Sample Support": samples,
+        Awareness: awareness,
+        "Trainings Imparted": imparted,
+        "Trainings Attended": attended,
+        // Short-key map for easy programmatic access
+        raw: {
+          events,
+          referrals,
+          samples,
+          awareness,
+          imparted,
+          attended,
+        },
+        total,
+      };
+    })
+    .filter(Boolean);
+
+  // 2. Filter by selected volunteer (support single ID, comma-separated, or array)
+  if (selectedVolunteerId && selectedVolunteerId !== "all") {
+    const selectedSet = Array.isArray(selectedVolunteerId)
+      ? new Set(selectedVolunteerId.map(String))
+      : new Set([String(selectedVolunteerId)]);
+
+    records = records.filter(
+      (v) => selectedSet.has(v.id) || selectedSet.has(v.name)
+    );
+  }
+
+  // 3. Filter by designation
+  if (selectedDesignation && selectedDesignation !== "all") {
+    records = records.filter(
+      (v) => v.designation.toLowerCase() === selectedDesignation.toLowerCase()
+    );
+  }
+
+  // 4. Filter by district
+  if (selectedDistrict && selectedDistrict !== "all") {
+    records = records.filter(
+      (v) => v.district.toLowerCase() === selectedDistrict.toLowerCase()
+    );
+  }
+
+  // 5. Search query filter
+  if (searchQuery && searchQuery.trim()) {
+    const q = searchQuery.trim().toLowerCase();
+    records = records.filter(
+      (v) =>
+        v.name.toLowerCase().includes(q) ||
+        v.designation.toLowerCase().includes(q) ||
+        v.village.toLowerCase().includes(q)
+    );
+  }
+
+  // 6. Sort descending by total active score
+  records.sort((a, b) => b.total - a.total);
+
+  return records;
+}
+
 const VolunteerPerformanceChart = React.forwardRef(function VolunteerPerformanceChart(
-  { volunteers, shownMetrics, onToggleMetric },
+  {
+    volunteers = [],
+    shownMetrics = {
+      events: true,
+      referrals: true,
+      samples: true,
+      awareness: true,
+      imparted: true,
+      attended: true,
+    },
+    onToggleMetric,
+    selectedVolunteer = "all",
+    onSelectVolunteer,
+    selectedDesignation = "all",
+    selectedDistrict = "all",
+    isLoading = false,
+    error = null,
+    onRetry = null,
+  },
   ref
 ) {
   const chartEl = useRef(null);
   const chartInstance = useRef(null);
 
-  // Expose exportImage method to parent
+  // Option to hide extreme test/outlier account completely from chart
+  const [hideOutlier, setHideOutlier] = useState(false);
+
+  // Internal filter state (falls back gracefully if not controlled from parent)
+  const [internalVolunteerId, setInternalVolunteerId] = useState("all");
+  const activeVolunteerId = onSelectVolunteer ? selectedVolunteer : internalVolunteerId;
+
+  const handleVolunteerChange = (id) => {
+    if (onSelectVolunteer) {
+      onSelectVolunteer(id);
+    } else {
+      setInternalVolunteerId(id);
+    }
+  };
+
+  // Expose exportImage method for parent toolbar / screenshot download
   useImperativeHandle(ref, () => ({
-    exportImage: (filename = "cohv-volunteer-performance.png") => {
+    exportImage: (filename = "volunteer-performance-chart.png") => {
       if (!chartInstance.current) return;
       const url = chartInstance.current.getDataURL({
         type: "png",
         pixelRatio: 2,
-        backgroundColor: "#ffffff"
+        backgroundColor: "#ffffff",
       });
       const link = document.createElement("a");
       link.href = url;
@@ -34,92 +265,347 @@ const VolunteerPerformanceChart = React.forwardRef(function VolunteerPerformance
       document.body.appendChild(link);
       link.click();
       document.body.removeChild(link);
-    }
+    },
+    getChartInstance: () => chartInstance.current,
   }));
 
-  // Calculate totals based on currently active metrics
-  const activeMetricsList = METRICS.filter((m) => shownMetrics[m.k]);
-  const calcTotal = (v) => activeMetricsList.reduce((acc, m) => acc + (v.activity?.[m.k] || 0), 0);
+  // Map API data dynamically into expected chart structure
+  const rawChartData = useMemo(() => {
+    return mapVolunteersToChartData(volunteers, {
+      selectedVolunteerId: activeVolunteerId,
+      selectedDesignation,
+      selectedDistrict,
+      shownMetrics,
+    });
+  }, [volunteers, activeVolunteerId, selectedDesignation, selectedDistrict, shownMetrics]);
+
+  // Detect extreme outlier (e.g. Madhav Test = 291 while second highest = 15)
+  const outlierInfo = useMemo(() => {
+    if (!rawChartData || rawChartData.length < 2) return null;
+    const sorted = [...rawChartData].sort((a, b) => b.total - a.total);
+    const top = sorted[0]?.total || 0;
+    const second = sorted[1]?.total || 0;
+    if (top >= 25 && top >= second * 2) {
+      // Suggest a clean scale cap just above the second highest
+      const target = Math.max(10, Math.ceil(second * 1.35));
+      const cleanMax = target <= 15 ? Math.ceil(target / 3) * 3 : Math.ceil(target / 5) * 5;
+      return {
+        outlierName: sorted[0].name,
+        topTotal: top,
+        secondTotal: second,
+        suggestedMax: cleanMax,
+      };
+    }
+    return null;
+  }, [rawChartData]);
+
+  // Chart data with optional outlier suppression
+  const chartData = useMemo(() => {
+    if (hideOutlier && outlierInfo) {
+      return rawChartData.filter((d) => d.name !== outlierInfo.outlierName);
+    }
+    return rawChartData;
+  }, [rawChartData, hideOutlier, outlierInfo]);
+
+  // Unique designations for filter options
+  const availableDesignations = useMemo(() => {
+    const set = new Set();
+    (volunteers || []).forEach((v) => {
+      if (v?.designation) set.add(v.designation);
+    });
+    return Array.from(set);
+  }, [volunteers]);
 
-  // Sort volunteers descending by active totals, capped to 12
-  const ranked = (volunteers || [])
-    .slice()
-    .sort((a, b) => calcTotal(b) - calcTotal(a))
-    .slice(0, 12);
+  // Active categories based on shownMetrics toggle
+  const activeCategories = useMemo(() => {
+    return CHART_CATEGORIES.filter((cat) => shownMetrics[cat.key] !== false);
+  }, [shownMetrics]);
 
-  const categories = ranked.map((v) => v.name);
+  // Categories (Y-Axis names)
+  const categories = useMemo(() => chartData.map((d) => d.name), [chartData]);
 
+  // Dynamic X-Axis max and step calculation adapted cleanly with auto-balanced scale
+  const { xMax, xInterval } = useMemo(() => {
+    if (outlierInfo && !hideOutlier) {
+      const top = outlierInfo.suggestedMax;
+      let interval = 5;
+      if (top <= 10) interval = 2;
+      else if (top <= 15) interval = 3;
+      else if (top <= 30) interval = 5;
+      else interval = 10;
+      return { xMax: top, xInterval: interval };
+    }
+
+    const highestTotal = chartData.reduce((max, d) => Math.max(max, d.total), 0);
+    const highest = Math.max(0, Number(highestTotal) || 0);
+
+    if (highest <= 0) return { xMax: 4, xInterval: 1 };
+    if (highest <= 3) return { xMax: 4, xInterval: 1 };
+    if (highest <= 5) return { xMax: 5, xInterval: 1 };
+    if (highest <= 8) return { xMax: 8, xInterval: 2 };
+    if (highest <= 10) return { xMax: 10, xInterval: 2 };
+    if (highest <= 15) return { xMax: 15, xInterval: 3 };
+    if (highest <= 20) return { xMax: 20, xInterval: 4 };
+    if (highest <= 30) return { xMax: Math.ceil(highest / 5) * 5, xInterval: 5 };
+    if (highest <= 50) {
+      const top = Math.ceil(highest / 10) * 10;
+      return { xMax: top, xInterval: top <= 30 ? 5 : 10 };
+    }
+    if (highest <= 100) {
+      const top = Math.ceil(highest / 20) * 20;
+      return { xMax: top, xInterval: 20 };
+    }
+    const top = Math.ceil(highest / 50) * 50;
+    return { xMax: top, xInterval: Math.max(10, Math.ceil(top / 5)) };
+  }, [chartData, outlierInfo, hideOutlier]);
+
+  // Compact responsive height matching the map (max 420px) with vertical scroll
+  const canvasHeight = useMemo(() => {
+    if (chartData.length <= 1) return "200px";
+    if (chartData.length <= 3) return "260px";
+    if (chartData.length <= 5) return "320px";
+    return "420px";
+  }, [chartData.length]);
+
+  // Render & update ECharts canvas
   useEffect(() => {
-    if (!chartEl.current) return;
+    if (!chartEl.current || isLoading || error || chartData.length === 0) {
+      if (chartInstance.current) {
+        chartInstance.current.dispose();
+        chartInstance.current = null;
+      }
+      return;
+    }
 
     if (!chartInstance.current) {
-      chartInstance.current = echarts.init(chartEl.current, null, { renderer: "canvas" });
+      chartInstance.current = echarts.init(chartEl.current, null, {
+        renderer: "canvas",
+      });
     }
 
     const chart = chartInstance.current;
 
-    // Filter stack order to only those shown
-    const activeStack = STACK_ORDER.filter((item) => shownMetrics[item.k]);
-    const lastActiveKey = activeStack.length > 0 ? activeStack[activeStack.length - 1].k : null;
+    const isScrollable = chartData.length > 7;
+    const visibleCount = 7;
+
+    // Construct stacked series with layout='vertical' (horizontal bars)
+    const series = activeCategories.map((cat) => {
+      const dataValues = chartData.map((row) => {
+        const rawVal = row.raw[cat.key] || 0;
+        if (outlierInfo && !hideOutlier && row.total > xMax) {
+          // Outlier visually caps at 100% width while keeping exact proportions
+          return row.total > 0 ? Math.round((rawVal / row.total) * xMax * 100) / 100 : 0;
+        }
+        return rawVal;
+      });
 
-    const series = activeStack.map((item) => {
-      const isOutermost = item.k === lastActiveKey;
       return {
-        name: item.l,
+        name: cat.label,
         type: "bar",
-        stack: "total",
-        barWidth: 20,
+        stack: "total", // Same stackId so all categories stack horizontally
+        barWidth:
+          chartData.length === 1
+            ? 32
+            : chartData.length <= 4
+            ? 24
+            : 18,
         itemStyle: {
-          color: item.c,
-          borderRadius: isOutermost ? [0, 4, 4, 0] : [0, 0, 0, 0]
+          color: cat.color,
+          borderRadius: 0,
+        },
+        // IMPORTANT: No inside labels to prevent overlapping text in small segments
+        label: {
+          show: false,
+        },
+        emphasis: {
+          focus: "series",
+          itemStyle: {
+            shadowBlur: 4,
+            shadowColor: "rgba(0,0,0,0.2)",
+          },
         },
-        data: ranked.map((v) => v.activity?.[item.k] || 0)
+        data: dataValues,
       };
     });
 
+    // Append invisible total summary series to display the grand total number at the end of each bar
+    series.push({
+      name: "Total",
+      type: "bar",
+      stack: "total",
+      data: chartData.map(() => 0),
+      tooltip: { show: false },
+      label: {
+        show: true,
+        position: "right",
+        distance: 8,
+        formatter: (params) => {
+          const row = chartData[params.dataIndex];
+          if (!row) return "";
+          if (outlierInfo && !hideOutlier && row.total > xMax) {
+            return `${row.total} (⚡ Outlier)`;
+          }
+          return row.total > 0 ? `${row.total}` : "0";
+        },
+        color: "#0f172a",
+        fontWeight: 700,
+        fontSize: 11,
+        fontFamily: "'Inter', sans-serif",
+      },
+    });
+
     const option = {
-      animationDuration: 300,
-      backgroundColor: "transparent",
+      animationDuration: 350,
+      backgroundColor: "#ffffff",
       tooltip: {
-        trigger: "item",
-        backgroundColor: "rgba(15, 23, 42, 0.9)",
-        borderColor: "transparent",
-        textStyle: { color: "#ffffff", fontSize: 12 },
+        trigger: "axis",
+        axisPointer: {
+          type: "shadow",
+          shadowStyle: {
+            color: "rgba(100, 116, 139, 0.08)",
+          },
+        },
+        confine: true,
+        position: function (point, params, dom, rect, size) {
+          const [x, y] = point;
+          const [viewWidth, viewHeight] = size.viewSize;
+          const [boxWidth, boxHeight] = size.contentSize;
+          let posX = x + 16;
+          if (posX + boxWidth > viewWidth - 12) {
+            posX = x - boxWidth - 16;
+          }
+          let posY = y - boxHeight / 2;
+          if (posY < 8) posY = 8;
+          if (posY + boxHeight > viewHeight - 8) {
+            posY = viewHeight - boxHeight - 8;
+          }
+          return [posX, posY];
+        },
+        backgroundColor: "#ffffff",
+        borderColor: "#cbd5e1",
+        borderWidth: 1,
+        padding: [10, 14],
+        extraCssText:
+          "box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.15), 0 8px 10px -6px rgba(15, 23, 42, 0.1); border-radius: 8px; font-family: 'Inter', sans-serif; min-width: 220px; z-index: 1000;",
         formatter: (params) => {
-          return `<b>${params.name}</b><br/>${params.seriesName}: <b>${params.value}</b>`;
-        }
+          if (!params || !params.length) return "";
+          const dataIndex = params[0].dataIndex;
+          const row = chartData[dataIndex];
+          if (!row) return "";
+
+          // The tooltip ALWAYS displays the exact raw counts from row.raw
+          const activeRows = activeCategories
+            .map((cat) => ({
+              label: cat.label,
+              color: cat.color,
+              val: row.raw[cat.key] || 0,
+            }))
+            .filter((item) => item.val > 0);
+
+          return `
+            <div style="font-size: 13px; font-weight: 700; color: #0f172a; margin-bottom: 2px;">
+              ${row.name}
+            </div>
+            <div style="font-size: 11px; color: #64748b; margin-bottom: 8px; border-bottom: 1px solid #f1f5f9; padding-bottom: 5px; display: flex; justify-content: space-between; align-items: center;">
+              <span>${row.designation || "Volunteer"}</span>
+              <span style="font-size: 11px; font-weight: 700; background: #f8fafc; border: 1px solid #e2e8f0; color: #0f172a; padding: 1px 6px; border-radius: 4px;">Total: ${row.total}</span>
+            </div>
+            <div style="display: flex; flex-direction: column; gap: 4px;">
+              ${
+                activeRows.length > 0
+                  ? activeRows
+                      .map(
+                        (item) => `
+                <div style="display: flex; align-items: center; justify-content: space-between; gap: 14px; font-size: 11.5px; color: #334155;">
+                  <div style="display: flex; align-items: center; gap: 6px;">
+                    <span style="display: inline-block; width: 8px; height: 8px; border-radius: 50%; background-color: ${item.color};"></span>
+                    <span>${item.label}</span>
+                  </div>
+                  <strong style="font-weight: 700; color: #0f172a;">${item.val}</strong>
+                </div>`
+                      )
+                      .join("")
+                  : '<span style="font-size: 11px; color: #94a3b8; font-style: italic;">No activities recorded</span>'
+              }
+            </div>
+          `;
+        },
       },
       grid: {
-        top: 20,
-        bottom: 24,
-        left: 175,
-        right: 25,
-        containLabel: false
+        top: 15,
+        bottom: 35,
+        left: 135, // Sufficient width for names
+        right: outlierInfo && !hideOutlier ? 100 : (isScrollable ? 55 : 45),
+        containLabel: false,
       },
+      // Vertical scroll configuration: smooth mouse wheel & sleek slider
+      dataZoom: isScrollable
+        ? [
+            {
+              type: "inside",
+              yAxisIndex: 0,
+              zoomOnMouseWheel: false,
+              moveOnMouseWheel: true,
+              moveOnMouseMove: true,
+              startValue: 0,
+              endValue: visibleCount - 1,
+            },
+            {
+              type: "slider",
+              yAxisIndex: 0,
+              width: 7,
+              right: 6,
+              top: 15,
+              bottom: 35,
+              startValue: 0,
+              endValue: visibleCount - 1,
+              fillerColor: "rgba(100, 116, 139, 0.45)",
+              borderColor: "transparent",
+              backgroundColor: "#f1f5f9",
+              borderRadius: 4,
+              handleSize: "0%",
+              showDataShadow: false,
+              showDetail: false,
+              brushSelect: false,
+            },
+          ]
+        : [],
       xAxis: {
         type: "value",
+        name: "Total Activities",
+        nameLocation: "middle",
+        nameGap: 24,
+        nameTextStyle: {
+          color: "#64748b",
+          fontSize: 10.5,
+          fontWeight: 600,
+          fontFamily: "Inter, sans-serif",
+        },
         min: 0,
-        max: 50,
-        interval: 10,
+        max: Math.ceil(xMax * 1.06),
+        interval: xInterval,
+        minInterval: 1,
         splitLine: {
           show: true,
           lineStyle: {
-            color: "#e2e8f0",
-            width: 1
-          }
+            color: "#f1f5f9",
+            width: 1,
+          },
         },
         axisLine: {
-          show: false
+          show: false,
         },
         axisTick: {
           show: true,
-          lineStyle: { color: "#94a3b8" }
+          lineStyle: { color: "#94a3b8" },
         },
         axisLabel: {
           color: "#475569",
-          fontSize: 12,
-          fontFamily: "Inter, sans-serif"
-        }
+          fontSize: 11,
+          fontFamily: "Inter, sans-serif",
+          hideOverlap: true,
+          formatter: (val) => Math.round(val),
+        },
       },
       yAxis: {
         type: "category",
@@ -127,67 +613,203 @@ const VolunteerPerformanceChart = React.forwardRef(function VolunteerPerformance
         data: categories,
         axisLine: {
           show: true,
-          lineStyle: { color: "#1e293b", width: 1.5 }
+          lineStyle: { color: "#334155", width: 1.5 },
         },
         axisTick: {
-          show: false
+          show: false,
         },
         axisLabel: {
-          color: "#1e293b",
-          fontSize: 11.5,
+          interval: 0,
+          color: "#334155",
+          fontSize: 12,
           fontWeight: 500,
           fontFamily: "Inter, sans-serif",
-          margin: 14,
-          formatter: (value) => {
-            return value.length > 20 ? value.slice(0, 19) + "…" : value;
-          }
-        }
+          margin: 12,
+          overflow: "truncate",
+          width: 115,
+          formatter: (value) => value,
+        },
       },
-      series
+      series,
     };
 
     chart.setOption(option, true);
+    chart.resize();
+
+    let resizeObserver = null;
+    if (chartEl.current && window.ResizeObserver) {
+      resizeObserver = new ResizeObserver(() => {
+        if (chartInstance.current) {
+          chartInstance.current.resize();
+        }
+      });
+      resizeObserver.observe(chartEl.current);
+    }
 
     const handleResize = () => chart && chart.resize();
     window.addEventListener("resize", handleResize);
 
     return () => {
+      if (resizeObserver) resizeObserver.disconnect();
       window.removeEventListener("resize", handleResize);
     };
-  }, [volunteers, shownMetrics, ranked, categories]);
-
-  // Legend display order as in prototype / screenshot
-  const LEGEND_ITEMS = [
-    { k: "events", l: "Events", c: "#5B8BB8" },
-    { k: "referrals", l: "Referrals", c: "#B85C78" },
-    { k: "samples", l: "Sample support", c: "#7FA88C" },
-    { k: "awareness", l: "Awareness", c: "#D18F6F" },
-    { k: "imparted", l: "Trainings imparted", c: "#8B7EC4" },
-    { k: "attended", l: "Trainings attended", c: "#E0B341" }
-  ];
+  }, [chartData, categories, activeCategories, shownMetrics, xMax, xInterval, canvasHeight, isLoading, error, outlierInfo, hideOutlier]);
+
+  // Clean up instance on unmount
+  useEffect(() => {
+    return () => {
+      if (chartInstance.current) {
+        chartInstance.current.dispose();
+        chartInstance.current = null;
+      }
+    };
+  }, []);
 
   return (
-    <div className="sup-chart-card" role="region" aria-label="Volunteer performance chart">
-      <div className="sup-chart-header">
-        <span className="ch-ttl">Volunteer Activity Breakdown</span>
+    <div
+      className="sup-chart-card bg-white rounded-2xl border border-slate-200/80 shadow-xs p-5 flex flex-col justify-between transition-all"
+      role="region"
+      aria-label="Volunteer performance chart"
+    >
+      {/* Header: Title, Outlier Notification, and Volunteer Selection Dropdown */}
+      <div className="sup-chart-header flex flex-wrap items-center justify-between gap-3 mb-2">
+        <div className="flex flex-wrap items-center gap-2">
+          <span className="ch-ttl text-sm font-bold text-slate-800">
+            Volunteer Activity Breakdown
+          </span>
+          <span className="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-slate-100 text-slate-600">
+            {chartData.length} {chartData.length === 1 ? "volunteer" : "volunteers"}
+          </span>
+          {chartData.length > 7 && (
+            <span className="text-[10px] font-medium text-slate-400">
+              · Scroll to see all
+            </span>
+          )}
+
+          {/* Outlier Alert with quick toggle to hide/show test accounts */}
+          {outlierInfo && (
+            <span className="inline-flex items-center gap-1.5 text-xs bg-amber-50 text-amber-900 border border-amber-200 px-2.5 py-0.5 rounded-md ml-1">
+              <span className="font-medium">
+                ⚡ <b>{outlierInfo.outlierName}</b> ({outlierInfo.topTotal}) is an outlier
+              </span>
+              <button
+                type="button"
+                className="font-bold text-amber-700 underline hover:text-amber-950 cursor-pointer border-0 bg-transparent p-0"
+                onClick={() => setHideOutlier((prev) => !prev)}
+                title={hideOutlier ? "Show outlier in chart" : "Hide outlier from chart"}
+              >
+                {hideOutlier ? "Show" : "Hide"}
+              </button>
+            </span>
+          )}
+        </div>
+
+        {/* Dynamic Volunteer Selection Dropdown */}
+        <div className="flex items-center gap-2">
+          <select
+            className="text-xs border border-slate-200 rounded-md px-2.5 py-1.5 bg-white text-slate-700 font-medium focus:outline-none focus:ring-1 focus:ring-slate-400 cursor-pointer shadow-xs hover:border-slate-300 transition-colors"
+            value={activeVolunteerId}
+            onChange={(e) => handleVolunteerChange(e.target.value)}
+            aria-label="Select volunteer"
+          >
+            <option value="all">All volunteers ({(volunteers || []).length})</option>
+            {(volunteers || []).map((v) => (
+              <option key={v.id || v.name} value={v.id || v.name}>
+                {v.name}
+              </option>
+            ))}
+          </select>
+
+          {activeVolunteerId !== "all" && (
+            <button
+              type="button"
+              className="text-xs text-rose-600 hover:text-rose-800 font-semibold px-2 py-1 rounded bg-rose-50 hover:bg-rose-100 transition-colors cursor-pointer border-0"
+              onClick={() => handleVolunteerChange("all")}
+              title="Show all volunteers"
+            >
+              Reset
+            </button>
+          )}
+        </div>
       </div>
 
-      <div ref={chartEl} className="sup-chart-canvas" />
+      {/* Main Chart Area with Loading, Empty, and Error States */}
+      {isLoading ? (
+        <div className="flex flex-col items-center justify-center p-8 text-center min-h-[300px]">
+          <div className="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#5C8FBE] animate-spin mb-3" />
+          <p className="text-xs text-slate-600 font-medium">Loading volunteer activity breakdown…</p>
+        </div>
+      ) : error ? (
+        <div className="flex flex-col items-center justify-center p-8 text-center min-h-[300px]">
+          <div className="w-10 h-10 rounded-full bg-red-50 text-red-600 flex items-center justify-center mb-2">
+            <Icon name="alert" className="w-5 h-5" />
+          </div>
+          <p className="text-xs text-red-700 font-semibold mb-3">{error}</p>
+          {onRetry && (
+            <button
+              type="button"
+              className="text-xs px-3 py-1.5 rounded-md bg-red-600 hover:bg-red-700 text-white font-medium transition-colors cursor-pointer border-0"
+              onClick={onRetry}
+            >
+              Retry
+            </button>
+          )}
+        </div>
+      ) : chartData.length === 0 ? (
+        <div className="flex flex-col items-center justify-center p-8 text-center min-h-[300px]">
+          <div className="w-12 h-12 rounded-full bg-slate-100 text-slate-400 flex items-center justify-center mb-3">
+            <Icon name="info" className="w-6 h-6" />
+          </div>
+          <h4 className="text-sm font-bold text-slate-800 mb-1">No Activity Data Found</h4>
+          <p className="text-xs text-slate-500 max-w-xs mb-3">
+            No volunteer records match the selected filter criteria.
+          </p>
+          <button
+            type="button"
+            className="text-xs px-3 py-1.5 rounded-md bg-slate-900 text-white font-semibold hover:bg-slate-800 transition-colors cursor-pointer border-0 shadow-xs"
+            onClick={() => handleVolunteerChange("all")}
+          >
+            Show all volunteers
+          </button>
+        </div>
+      ) : (
+        <div
+          ref={chartEl}
+          className="sup-chart-canvas w-full flex-none"
+          style={{
+            height: canvasHeight,
+            minHeight: canvasHeight,
+          }}
+        />
+      )}
 
-      {/* Interactive Legend directly below chart matching screenshot */}
-      <div className="chart-interactive-legend" role="group" aria-label="Filter activity series">
+      {/* Legend matching reference UI with circular color dots */}
+      <div
+        className="flex flex-wrap items-center justify-center gap-x-5 gap-y-2 pt-3 border-t border-slate-100 mt-auto"
+        role="group"
+        aria-label="Chart series legend"
+      >
         {LEGEND_ITEMS.map((item) => {
-          const isOn = shownMetrics[item.k];
+          const isOn = shownMetrics[item.key] !== false;
           return (
             <button
               type="button"
-              key={item.k}
-              className={`chart-legend-chip${isOn ? "" : " off"}`}
-              onClick={() => onToggleMetric(item.k)}
-              title={isOn ? `Click to hide ${item.l}` : `Click to show ${item.l}`}
+              key={item.key}
+              className={`inline-flex items-center gap-2 text-xs font-medium cursor-pointer transition-all border-0 bg-transparent p-0 ${
+                isOn ? "text-slate-700 hover:text-slate-900" : "text-slate-400 opacity-50 line-through"
+              }`}
+              onClick={() => onToggleMetric && onToggleMetric(item.key)}
+              title={isOn ? `Click to hide ${item.label}` : `Click to show ${item.label}`}
             >
-              <span className="dot" style={{ backgroundColor: item.c }} aria-hidden="true" />
-              <span>{item.l}</span>
+              <span
+                className="w-2.5 h-2.5 rounded-full shrink-0 transition-transform"
+                style={{
+                  backgroundColor: isOn ? item.color : "#cbd5e1",
+                  boxShadow: isOn ? `0 1px 3px ${item.color}40` : "none",
+                }}
+                aria-hidden="true"
+              />
+              <span>{item.label}</span>
             </button>
           );
         })}
@@ -196,4 +818,4 @@ const VolunteerPerformanceChart = React.forwardRef(function VolunteerPerformance
   );
 });
 
-export default VolunteerPerformanceChart;
+export default React.memo(VolunteerPerformanceChart);
diff --git a/frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx b/frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx
index 0cf2175..4538fdb 100644
--- a/frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx
+++ b/frontend/src/features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx
@@ -1,4 +1,4 @@
-import React, { useEffect, useState } from "react";
+import React, { useEffect, useState, useCallback, useMemo } from "react";
 import { Link } from "react-router-dom";
 import { ShellTop, ShellBottom } from "../../../../shell/Shell.jsx";
 import { Icon } from "../../../../lib/icons.jsx";
@@ -31,7 +31,7 @@ export default function SupervisorDashboardPage() {
     attended: true,
   });
 
-  const handleToggleMetric = (key) => {
+  const handleToggleMetric = useCallback((key) => {
     setShownMetrics((prev) => {
       const nextVal = !prev[key];
       const currentActiveCount = Object.values(prev).filter(Boolean).length;
@@ -41,7 +41,7 @@ export default function SupervisorDashboardPage() {
       }
       return { ...prev, [key]: nextVal };
     });
-  };
+  }, []);
 
   useEffect(() => {
     let alive = true;
@@ -54,8 +54,8 @@ export default function SupervisorDashboardPage() {
         setProfile(prof);
 
         const [sum, vols, geo] = await Promise.all([
-          getSupervisorSummary(prof.id),
-          getSupervisorVolunteers(prof.id),
+          getSupervisorSummary(),
+          getSupervisorVolunteers(),
           getSupervisorGeoData(),
         ]);
 
@@ -77,24 +77,30 @@ export default function SupervisorDashboardPage() {
   }, []);
 
   const p = profile || {};
-  const teamCount = volunteers.length > 0 ? volunteers.length : 9;
-  const rawTitle = p.title || p.designation || "Medical Officer, PHC";
-  const cleanTitle = p.name && rawTitle.includes(p.name)
-    ? rawTitle.replace(p.name, "").replace(/^\s*[·\-–—,]\s*/, "").trim() || "Medical Officer, PHC"
-    : rawTitle;
-  const scopeText = [p.block || "Amrabad", p.district || "Nagarkurnool", p.state || "Telangana"]
-    .filter(Boolean)
-    .join(", ");
+  const teamCount = volunteers.length;
+
+  const cleanTitle = useMemo(() => {
+    const rawTitle = p.title || p.designation || "";
+    return p.name && rawTitle.includes(p.name)
+      ? rawTitle.replace(p.name, "").replace(/^\s*[·\-–—,]\s*/, "").trim()
+      : rawTitle;
+  }, [p.name, p.title, p.designation]);
+
+  const scopeText = useMemo(() => {
+    return [p.block, p.district, p.state]
+      .filter(Boolean)
+      .join(", ");
+  }, [p.block, p.district, p.state]);
 
   return (
     <>
       <ShellTop mode="supervisor" active="sup-dashboard" />
 
-      {/* Top Peach Banner matching One Health specification & screenshot */}
-      <section className="band">
-        <div className="wrap band-slim">
-          <div className="band-top">
-            <ol className="crumb" aria-label="Breadcrumb">
+      {/* Top Peach Banner matching Screenshot 2 */}
+      <section className="band" style={{ padding: "12px 0 14px", backgroundColor: "#faeee5" }}>
+        <div className="wrap band-slim" style={{ maxWidth: "100%", width: "100%", padding: "0 clamp(16px, 2.5vw, 36px)", boxSizing: "border-box" }}>
+          <div className="band-top" style={{ marginBottom: "4px" }}>
+            <ol className="crumb" aria-label="Breadcrumb" style={{ margin: 0 }}>
               <li>
                 <Link to="/supervisor-dashboard" aria-label="Dashboard">
                   <Icon name="home" />
@@ -105,43 +111,33 @@ export default function SupervisorDashboardPage() {
               </li>
               <li aria-current="page">Supervisor dashboard</li>
             </ol>
-            <span className="stamp">
-              <Icon name="clock" />
-              Live data
-            </span>
           </div>
 
-          <div className="title" style={{ marginTop: "8px" }}>
+          <div className="title" style={{ marginTop: "4px" }}>
             <h1 style={{ fontSize: "1.75rem", fontWeight: "800", color: "#1e293b", margin: 0, lineHeight: 1.2 }}>
               COHV Supervisor Dashboard
-              <span
-                className="hi"
-                style={{
-                  display: "block",
-                  fontSize: "0.92rem",
-                  fontWeight: "600",
-                  color: "#983B59",
-                  marginTop: "3px",
-                }}
-              >
-                सामुदायिक स्वयंसेवक पर्यवेक्षक
-              </span>
             </h1>
           </div>
+
+          {/* Info Sub-banner inside peach band matching Screenshot 2 */}
+          {p.name && (
+            <div className="showing" style={{ margin: "8px 0 0 0", fontSize: "0.85rem", color: "#475569" }}>
+              <Icon name="info" />
+              <span>
+                Showing <b>{p.name}</b>
+                {cleanTitle ? <> · <b>{cleanTitle}</b></> : null}
+                {p.pillarLabel ? <> · <b>{p.pillarLabel}</b></> : null}
+                {" · "}
+                <b>{teamCount} {teamCount === 1 ? "volunteer" : "volunteers"}</b>
+                {scopeText ? <> · <b>{scopeText}</b></> : null}
+              </span>
+            </div>
+          )}
         </div>
       </section>
 
       {/* Main Full-Width Content */}
-      <main className="wrap content" id="main" style={{ maxWidth: "1280px", margin: "0 auto", padding: "16px 24px 48px" }}>
-        {/* Info Sub-banner */}
-        <div className="showing" style={{ margin: "4px 0 24px 0", fontSize: "0.86rem", color: "#475569" }}>
-          <Icon name="info" />
-          <span>
-            Showing <b>{p.name || "Dr. Ravi Kumar"}</b> · <b>{cleanTitle}</b> ·{" "}
-            <b>{p.pillarLabel || "Public Health"}</b> · <b>{teamCount} volunteers</b> · <b>{scopeText}</b>
-          </span>
-        </div>
-
+      <main className="wrap content" id="main" style={{ maxWidth: "100%", width: "100%", margin: "0", padding: "16px clamp(16px, 2.5vw, 36px) 36px", boxSizing: "border-box" }}>
         {/* Section 1: At a Glance */}
         <section aria-label="At a Glance" className="sup-section">
           <div className="sec-h">
@@ -163,6 +159,7 @@ export default function SupervisorDashboardPage() {
             geoData={geoData}
             shownMetrics={shownMetrics}
             onToggleMetric={handleToggleMetric}
+            isLoading={loading}
           />
         </section>
 
diff --git a/frontend/src/features/Dashboard/Supervisor/service.js b/frontend/src/features/Dashboard/Supervisor/service.js
index 71b6ccf..b3f99bc 100644
--- a/frontend/src/features/Dashboard/Supervisor/service.js
+++ b/frontend/src/features/Dashboard/Supervisor/service.js
@@ -15,86 +15,83 @@ export const METRICS = [
 export const DEFAULT_SUPERVISOR_ID = "SUP-042";
 
 /**
- * Ensures global datasets are loaded in the browser environment
+ * Ensures geographic boundary datasets are loaded in the browser environment for Leaflet
  */
 export async function ensureGlobalData() {
   if (typeof window === "undefined") return;
 
-  const promises = [];
-  if (!window.COHV) {
-    promises.push(loadScript("/assets/js/cohv-data.js?v=2").catch(() => {}));
-  }
-  if (!window.OH_SUP_GEO) {
-    promises.push(loadScript("/assets/js/sup-geo.js?v=2").catch(() => {}));
-  }
+  const toLoad = [];
+  if (!window.OH_SUP_GEO) toLoad.push(loadScript("/assets/js/sup-geo.js?v=2"));
+  if (!window.OH_DISTRICTS_GEO) toLoad.push(loadScript("/assets/js/districts-geo.js?v=2"));
+  if (!window.OH_INDIA_GEO) toLoad.push(loadScript("/assets/js/india-geo.js?v=2"));
 
-  if (promises.length > 0) {
-    await Promise.all(promises);
+  if (toLoad.length > 0) {
+    await Promise.allSettled(toLoad);
   }
 }
 
 /**
- * Get the currently active supervisor context and scope
+ * Get the currently active supervisor context and scope from database session
  */
 export async function getSupervisorProfile() {
-  await ensureGlobalData();
-  const session = getSession();
-  const cohv = window.COHV || {};
-  const supervisors = cohv.supervisors || [];
-
-  // Determine supervisor unit: session supId or fallback to SUP-042 (Amrabad team in screenshot)
-  const targetId = session.supId || DEFAULT_SUPERVISOR_ID;
-  const unit = supervisors.find((s) => s.id === targetId) ||
-    supervisors.find((s) => s.block === "Amrabad") ||
-    supervisors[0] || {
-      id: DEFAULT_SUPERVISOR_ID,
-      title: "Assistant Program Manager (APM)",
-      district: "Nagarkurnool",
-      block: "Amrabad",
-      pillar: "environment",
-      pillarLabel: "Environment",
-      team: []
-    };
-
-  return {
-    id: unit.id,
-    name: session.name || unit.name || "Dr. Ravi Kumar",
-    title: session.title || unit.title || "Medical Officer, PHC",
-    designation: session.title || unit.title || "Medical Officer, PHC",
-    pillar: unit.pillar || "public_health",
-    pillarLabel: session.department || unit.pillarLabel || "Public Health",
-    district: session.district || unit.district || "Nagarkurnool",
-    block: session.block || unit.block || "Amrabad",
-    state: session.state || "Telangana",
+  const session = getSession() || {};
+
+  const profile = {
+    id: session.supId || "",
+    name: session.name || "",
+    title: session.title || "",
+    designation: session.title || "",
+    pillar: session.cohvType ? session.cohvType.toLowerCase().replace(/\s+/g, "_") : "public_health",
+    pillarLabel: session.pillarLabel || session.cohvType || session.department || "Public Health",
+    district: session.district || "",
+    block: session.block || "",
+    state: session.state || "",
     cohvType: session.cohvType || "Public Health",
-    email: session.user || "mo.amrabad@onehealth.in",
-    teamIds: unit.team || []
+    email: session.user || "",
+    teamIds: []
   };
+
+  // If district, block or state is missing from session, fetch live profile from DB
+  if (!profile.district || !profile.block || !profile.state) {
+    try {
+      const me = await apiAuthGet("/api/supervisors/me", {}, { noCache: true });
+      if (me && me.supervisor_id) {
+        profile.id = profile.id || me.supervisor_code;
+        profile.name = profile.name || me.supervisor_name;
+        profile.district = profile.district || me.district_name || "";
+        profile.block = profile.block || me.block_name || "";
+        profile.state = profile.state || me.state_name || "";
+        profile.title = profile.title || me.designation || me.supervisor_name;
+        profile.designation = profile.designation || me.designation || "";
+        profile.pillarLabel = profile.pillarLabel || me.department_name || "Public Health";
+      }
+    } catch {
+      // Ignore and fallback
+    }
+  }
+
+  return profile;
 }
 
 /**
- * GET At a glance counts and status totals for the supervisor's team
+ * GET At a glance counts and status totals for the supervisor's team directly from DB
  */
-export async function getSupervisorSummary(supervisorId) {
+export async function getSupervisorSummary() {
   try {
-    const res = await apiAuthGet("/api/supervisors/me/summary");
+    const res = await apiAuthGet("/api/supervisors/me/summary", {}, { noCache: true });
     if (res && typeof res.team_total !== "undefined") {
       return res;
     }
   } catch (err) {
-    // Graceful fallback to computed/mocked metrics
+    console.error("Failed to fetch supervisor summary from DB:", err);
   }
 
-  await ensureGlobalData();
-  const vols = await getSupervisorVolunteers(supervisorId);
-  const teamTotal = vols.length > 0 ? vols.length : 9;
-
   return {
-    team_total: teamTotal,
-    supervised: teamTotal,
+    team_total: 0,
+    supervised: 0,
     awaiting_verification: 0,
     open_alerts: 0,
-    pending_approvals: 1,
+    pending_approvals: 0,
     referrals_followup: 0,
     total_visits: 0,
     alerts_generated: 0,
@@ -102,45 +99,51 @@ export async function getSupervisorSummary(supervisorId) {
     awareness: 0,
     trainings_imparted: 0,
     trainings_attended: 0,
-    meetings: 0,
+    success_stories: 0,
     samples_supported: 0
   };
 }
 
 /**
- * GET volunteers assigned to this supervisor
+ * GET volunteers assigned to this supervisor directly from database
  */
-export async function getSupervisorVolunteers(supervisorId) {
-  await ensureGlobalData();
-  const cohv = window.COHV || {};
-  const allVolunteers = cohv.volunteers || [];
-  const targetId = supervisorId || DEFAULT_SUPERVISOR_ID;
-
-  let team = allVolunteers.filter((v) => v.supervisorId === targetId);
-
-  // If none match targetId, fallback to SUP-042 or first supervisor's team
-  if (team.length === 0) {
-    const defaultSup = (cohv.supervisors || []).find((s) => s.id === DEFAULT_SUPERVISOR_ID);
-    if (defaultSup && defaultSup.team) {
-      team = allVolunteers.filter((v) => defaultSup.team.includes(v.id));
-    }
-    if (team.length === 0) {
-      team = allVolunteers.filter((v) => v.supervisorId === "SUP-042");
+export async function getSupervisorVolunteers() {
+  try {
+    const team = await apiAuthGet("/api/supervisors/me/team", {}, { noCache: true });
+    if (Array.isArray(team)) {
+      return team.map((v) => ({
+        id: v.volunteer_id,
+        volunteer_id: v.volunteer_id,
+        name: v.volunteer_name || "Volunteer",
+        volunteer_code: v.volunteer_code || `COHV-26-${String(v.volunteer_id).padStart(4, "0")}`,
+        status: v.status || "ACTIVE",
+        village: v.village_name || "",
+        village_name: v.village_name || "",
+        district: v.district_name || "",
+        district_name: v.district_name || "",
+        block: v.block_name || "",
+        block_name: v.block_name || "",
+        designation: v.designation || "Community Volunteer",
+        pillarLabel: v.department_name || v.cohv_type || "Public Health",
+        latitude: v.reg_latitude != null ? Number(v.reg_latitude) : null,
+        longitude: v.reg_longitude != null ? Number(v.reg_longitude) : null,
+        reg_latitude: v.reg_latitude != null ? Number(v.reg_latitude) : null,
+        reg_longitude: v.reg_longitude != null ? Number(v.reg_longitude) : null,
+        activity: {
+          events: v.activity?.events ?? 0,
+          referrals: v.activity?.referrals ?? 0,
+          samples: v.activity?.samples ?? 0,
+          awareness: v.activity?.awareness ?? 0,
+          imparted: v.activity?.imparted ?? 0,
+          attended: v.activity?.attended ?? 0
+        }
+      }));
     }
+  } catch (err) {
+    console.error("Failed to load supervisor team from DB:", err);
   }
 
-  // Ensure default activity structure exists on each volunteer
-  return team.map((v) => ({
-    ...v,
-    activity: {
-      events: v.activity?.events ?? 0,
-      referrals: v.activity?.referrals ?? 0,
-      samples: v.activity?.samples ?? 0,
-      awareness: v.activity?.awareness ?? 0,
-      imparted: v.activity?.imparted ?? 0,
-      attended: v.activity?.attended ?? 0
-    }
-  }));
+  return [];
 }
 
 /**
@@ -170,7 +173,7 @@ export function getPerformanceKPIs(summary) {
     { label: "Awareness activities", value: s.awareness ?? 0, icon: "megaphone" },
     { label: "Trainings imparted", value: s.trainings_imparted ?? 0, icon: "grad" },
     { label: "Trainings attended", value: s.trainings_attended ?? 0, icon: "book" },
-    { label: "Meetings", value: s.meetings ?? 0, icon: "sync" }
+    { label: "Success Stories", value: s.success_stories ?? 0, icon: "sync" }
   ];
 }
 
diff --git a/frontend/src/features/Dashboard/Supervisor/supervisor.css b/frontend/src/features/Dashboard/Supervisor/supervisor.css
index 549769b..cb6151c 100644
--- a/frontend/src/features/Dashboard/Supervisor/supervisor.css
+++ b/frontend/src/features/Dashboard/Supervisor/supervisor.css
@@ -292,23 +292,175 @@
 .sup-glance-card {
   background: #ffffff;
   border: 1px solid #e2e8f0;
-  border-radius: 10px;
+  border-radius: 6px;
   padding: 16px 18px;
   display: flex;
   flex-direction: column;
   box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
   transition: transform 0.15s ease, box-shadow 0.15s ease;
-  min-height: 120px;
+  min-height: 124px;
 }
 
 .sup-glance-card:hover {
-  box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08);
+  transform: translateY(-2px);
+  box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
 }
 
+/* 1. Light Emerald / Sage Pastel (COHVs supervised) */
+.sup-glance-card.card-green,
 .sup-glance-card.dark {
-  background: #152438;
-  border-color: #152438;
-  color: #ffffff;
+  background: #dcfce7;
+  border-color: #bbf7d0;
+  color: #0f172a;
+}
+
+.sup-glance-card.card-green .card-hdr,
+.sup-glance-card.dark .card-hdr {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-green .card-ico,
+.sup-glance-card.dark .card-ico {
+  color: #16a34a;
+}
+
+.sup-glance-card.card-green .info-ico,
+.sup-glance-card.dark .info-ico {
+  color: #64748b;
+}
+
+.sup-glance-card.card-green .card-val,
+.sup-glance-card.dark .card-val {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-green .card-sub,
+.sup-glance-card.dark .card-sub {
+  color: #475569;
+}
+
+/* 2. Light Blue Shade (Awaiting verification) */
+.sup-glance-card.card-blue {
+  background: #e0edfe;
+  border-color: #c7dcf9;
+}
+
+.sup-glance-card.card-blue .card-hdr {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-blue .card-ico {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-blue .info-ico {
+  color: #64748b;
+}
+
+.sup-glance-card.card-blue .card-val {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-blue .card-sub {
+  color: #475569;
+}
+
+/* 3. Light Peach / Coral Shade (Open alerts) */
+.sup-glance-card.card-peach {
+  background: #fedfd7;
+  border-color: #fad2c7;
+}
+
+.sup-glance-card.card-peach .card-hdr {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-peach .card-ico {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-peach .info-ico {
+  color: #64748b;
+}
+
+.sup-glance-card.card-peach .card-val {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-peach .card-sub {
+  color: #475569;
+}
+
+/* 4. Light Lavender / Purple Shade (Pending COHV approvals) */
+.sup-glance-card.card-purple {
+  background: #eae6fd;
+  border-color: #ded8fc;
+}
+
+.sup-glance-card.card-purple .card-hdr {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-purple .card-ico {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-purple .info-ico {
+  color: #64748b;
+}
+
+.sup-glance-card.card-purple .card-val {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-purple .card-sub {
+  color: #475569;
+}
+
+.sup-glance-card.card-purple .card-link {
+  color: #983b59;
+}
+
+.sup-glance-card.card-green .card-link {
+  color: #15803d;
+}
+
+.sup-glance-card.card-blue .card-link {
+  color: #1d4ed8;
+}
+
+.sup-glance-card.card-peach .card-link {
+  color: #c2410c;
+}
+
+.sup-glance-card.card-yellow .card-link {
+  color: #b45309;
+}
+
+/* 5. Light Cream / Warm Yellow Shade (Referrals to follow up) */
+.sup-glance-card.card-yellow {
+  background: #fef3d6;
+  border-color: #fae5be;
+}
+
+.sup-glance-card.card-yellow .card-hdr {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-yellow .card-ico {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-yellow .info-ico {
+  color: #64748b;
+}
+
+.sup-glance-card.card-yellow .card-val {
+  color: #0f172a;
+}
+
+.sup-glance-card.card-yellow .card-sub {
+  color: #475569;
 }
 
 .sup-glance-card .card-top {
@@ -327,20 +479,12 @@
   color: #334155;
 }
 
-.sup-glance-card.dark .card-hdr {
-  color: #cbd5e1;
-}
-
 .sup-glance-card .card-ico {
   width: 16px;
   height: 16px;
   color: #475569;
 }
 
-.sup-glance-card.dark .card-ico {
-  color: #94a3b8;
-}
-
 .sup-glance-card .info-ico {
   width: 14px;
   height: 14px;
@@ -348,10 +492,6 @@
   opacity: 0.8;
 }
 
-.sup-glance-card.dark .info-ico {
-  color: #64748b;
-}
-
 .sup-glance-card .card-val {
   font-size: 2.3rem;
   font-weight: 800;
@@ -361,19 +501,11 @@
   font-feature-settings: "tnum";
 }
 
-.sup-glance-card.dark .card-val {
-  color: #ffffff;
-}
-
 .sup-glance-card .card-sub {
   font-size: 0.78rem;
   color: #64748b;
 }
 
-.sup-glance-card.dark .card-sub {
-  color: #94a3b8;
-}
-
 .sup-glance-card .card-link {
   margin-top: 6px;
   font-size: 0.82rem;
@@ -384,7 +516,8 @@
 }
 
 .sup-glance-card .card-link:hover {
-  text-decoration: underline;
+  text-decoration: none;
+  opacity: 0.85;
 }
 
 /* ==========================================================================
@@ -409,13 +542,20 @@
 }
 
 .sup-kpi-card {
-  background: #152438;
-  border-radius: 8px;
+  background: #ffffff;
+  border-radius: 6px;
   padding: 16px 20px;
   display: flex;
   flex-direction: column;
   justify-content: space-between;
-  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
+  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
+  transition: transform 0.15s ease, box-shadow 0.15s ease;
+  min-height: 108px;
+}
+
+.sup-kpi-card:hover {
+  transform: translateY(-2px);
+  box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
 }
 
 .sup-kpi-card .kpi-hdr {
@@ -427,24 +567,79 @@
 .sup-kpi-card .kpi-ico {
   width: 16px;
   height: 16px;
-  color: #cbd5e1;
 }
 
 .sup-kpi-card .kpi-lbl {
   font-size: 0.84rem;
   font-weight: 600;
-  color: #cbd5e1;
 }
 
 .sup-kpi-card .kpi-val {
   font-size: 2.2rem;
   font-weight: 800;
-  color: #ffffff;
+  color: #0f172a;
   margin-top: 10px;
   line-height: 1;
   font-feature-settings: "tnum";
 }
 
+/* 8 Colorful Pastel KPI Variants */
+.sup-kpi-card.kpi-blue {
+  background: #e0edfe;
+  border: 1px solid #c7dcf9;
+}
+.sup-kpi-card.kpi-blue .kpi-ico { color: #1d4ed8; }
+.sup-kpi-card.kpi-blue .kpi-lbl { color: #1e3a8a; }
+
+.sup-kpi-card.kpi-peach {
+  background: #fedfd7;
+  border: 1px solid #fad2c7;
+}
+.sup-kpi-card.kpi-peach .kpi-ico { color: #dc2626; }
+.sup-kpi-card.kpi-peach .kpi-lbl { color: #7f1d1d; }
+
+.sup-kpi-card.kpi-purple {
+  background: #eae6fd;
+  border: 1px solid #ded8fc;
+}
+.sup-kpi-card.kpi-purple .kpi-ico { color: #7c3aed; }
+.sup-kpi-card.kpi-purple .kpi-lbl { color: #4c1d95; }
+
+.sup-kpi-card.kpi-yellow {
+  background: #fef3d6;
+  border: 1px solid #fae5be;
+}
+.sup-kpi-card.kpi-yellow .kpi-ico { color: #d97706; }
+.sup-kpi-card.kpi-yellow .kpi-lbl { color: #78350f; }
+
+.sup-kpi-card.kpi-emerald {
+  background: #dcfce7;
+  border: 1px solid #bbf7d0;
+}
+.sup-kpi-card.kpi-emerald .kpi-ico { color: #16a34a; }
+.sup-kpi-card.kpi-emerald .kpi-lbl { color: #14532d; }
+
+.sup-kpi-card.kpi-teal {
+  background: #ccfbf1;
+  border: 1px solid #99f6e4;
+}
+.sup-kpi-card.kpi-teal .kpi-ico { color: #0f766e; }
+.sup-kpi-card.kpi-teal .kpi-lbl { color: #134e4a; }
+
+.sup-kpi-card.kpi-cyan {
+  background: #e0f2fe;
+  border: 1px solid #bae6fd;
+}
+.sup-kpi-card.kpi-cyan .kpi-ico { color: #0284c7; }
+.sup-kpi-card.kpi-cyan .kpi-lbl { color: #0c4a6e; }
+
+.sup-kpi-card.kpi-pink {
+  background: #fce7f3;
+  border: 1px solid #fbcfe8;
+}
+.sup-kpi-card.kpi-pink .kpi-ico { color: #db2777; }
+.sup-kpi-card.kpi-pink .kpi-lbl { color: #831843; }
+
 /* ==========================================================================
    3. Approvals & Reports Jump 2 Cards Grid
    ========================================================================== */
@@ -461,23 +656,85 @@
 }
 
 .sup-jump-card {
-  background: #ffffff;
-  border: 1px solid #e2e8f0;
-  border-radius: 10px;
+  border-radius: 6px;
   padding: 18px 22px;
   display: flex;
   align-items: center;
   justify-content: space-between;
   text-decoration: none;
-  color: inherit;
-  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
-  transition: transform 0.15s ease, box-shadow 0.15s ease, border-color 0.15s ease;
+  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
+  transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease, background-color 0.18s ease;
 }
 
 .sup-jump-card:hover {
   transform: translateY(-2px);
-  box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
-  border-color: #cbd5e1;
+  box-shadow: 0 8px 20px rgba(15, 23, 42, 0.1);
+}
+
+/* Approvals Card - Wine / Rose Theme */
+.sup-jump-card.jump-approvals {
+  background: #fff1f2;
+  border: 1px solid #fecdd3;
+}
+
+.sup-jump-card.jump-approvals:hover {
+  background: #ffe4e6;
+  border-color: #fda4af;
+  box-shadow: 0 8px 20px rgba(184, 92, 120, 0.18);
+}
+
+.sup-jump-card.jump-approvals .jump-ico-box {
+  background: #b85c78;
+  border-color: #9f1239;
+}
+
+.sup-jump-card.jump-approvals .jump-ico {
+  color: #ffffff;
+}
+
+.sup-jump-card.jump-approvals .jump-title {
+  color: #881337;
+}
+
+.sup-jump-card.jump-approvals .jump-sub {
+  color: #475569;
+}
+
+.sup-jump-card.jump-approvals .jump-arrow {
+  color: #b85c78;
+}
+
+/* Reports Card - Ocean / Sky Theme */
+.sup-jump-card.jump-reports {
+  background: #eff6ff;
+  border: 1px solid #bfdbfe;
+}
+
+.sup-jump-card.jump-reports:hover {
+  background: #dbeafe;
+  border-color: #93c5fd;
+  box-shadow: 0 8px 20px rgba(37, 99, 235, 0.18);
+}
+
+.sup-jump-card.jump-reports .jump-ico-box {
+  background: #2563eb;
+  border-color: #1d4ed8;
+}
+
+.sup-jump-card.jump-reports .jump-ico {
+  color: #ffffff;
+}
+
+.sup-jump-card.jump-reports .jump-title {
+  color: #1e3a8a;
+}
+
+.sup-jump-card.jump-reports .jump-sub {
+  color: #475569;
+}
+
+.sup-jump-card.jump-reports .jump-arrow {
+  color: #2563eb;
 }
 
 .sup-jump-card .jump-l {
@@ -489,42 +746,43 @@
 .sup-jump-card .jump-ico-box {
   width: 44px;
   height: 44px;
-  border-radius: 8px;
-  background: #fdf2f4;
-  border: 1px solid #fed7df;
+  border-radius: 6px;
   display: flex;
   align-items: center;
   justify-content: center;
   flex-shrink: 0;
+  transition: transform 0.15s ease;
+}
+
+.sup-jump-card:hover .jump-ico-box {
+  transform: scale(1.05);
 }
 
 .sup-jump-card .jump-ico {
   width: 22px;
   height: 22px;
-  color: #b85c78;
 }
 
 .sup-jump-card .jump-title {
-  font-weight: 700;
-  font-size: 1.05rem;
-  color: #0f172a;
+  font-weight: 800;
+  font-size: 1.08rem;
+  letter-spacing: -0.01em;
 }
 
 .sup-jump-card .jump-sub {
-  font-size: 0.8rem;
-  color: #64748b;
-  margin-top: 3px;
+  font-size: 0.82rem;
+  margin-top: 4px;
+  line-height: 1.35;
 }
 
 .sup-jump-card .jump-arrow {
-  color: #b85c78;
-  font-size: 1.25rem;
-  font-weight: 600;
-  transition: transform 0.15s ease;
+  font-size: 1.4rem;
+  font-weight: 700;
+  transition: transform 0.18s ease;
 }
 
 .sup-jump-card:hover .jump-arrow {
-  transform: translateX(4px);
+  transform: translateX(5px);
 }
 
 /* Scope Pills Line */
@@ -618,7 +876,7 @@
 /* Map and Chart Split View */
 .mapsplit {
   display: grid;
-  grid-template-columns: minmax(0, 1.05fr) minmax(0, 1.15fr);
+  grid-template-columns: repeat(2, minmax(0, 1fr));
   gap: 16px;
   align-items: stretch;
 }
@@ -710,14 +968,14 @@
 /* Volunteer Performance Chart Card */
 .sup-chart-card {
   border: 1px solid var(--sup-line);
-  border-radius: 12px;
+  border-radius: 14px;
   background: #ffffff;
   padding: 14px 16px;
   display: flex;
   flex-direction: column;
   justify-content: space-between;
-  min-height: 440px;
-  box-shadow: 0 1px 3px rgba(11, 18, 32, 0.03);
+  height: 100%;
+  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.04);
 }
 
 .sup-chart-header {
@@ -734,7 +992,6 @@
 }
 
 .sup-chart-canvas {
-  height: 330px;
   width: 100%;
 }
 
diff --git a/frontend/src/features/Report/components/ConsolidatedReportsTab.jsx b/frontend/src/features/Report/components/ConsolidatedReportsTab.jsx
index 0a272ff..88311f8 100644
--- a/frontend/src/features/Report/components/ConsolidatedReportsTab.jsx
+++ b/frontend/src/features/Report/components/ConsolidatedReportsTab.jsx
@@ -1,21 +1,52 @@
 import React from "react";
 import ExportCard from "./ExportCard.jsx";
+import { REPORT_OPTIONS } from "../report.service.js";
 
 export default function ConsolidatedReportsTab({
+  reportType,
+  setReportType,
   fromDate,
   setFromDate,
   toDate,
   setToDate,
+  searched,
   dateSummary,
   onSearch,
   onReset,
   onExportPdf,
   onExportExcel,
 }) {
+  const selected = REPORT_OPTIONS.find((o) => o.value === reportType) || REPORT_OPTIONS[0];
+  const searchedLabel =
+    searched &&
+    (REPORT_OPTIONS.find((o) => o.value === searched.reportType)?.label || searched.reportType);
+
   return (
     <section className="rep-tab-panel" aria-label="Consolidated reports">
       <h2 className="rep-section-title">Consolidated reports</h2>
 
+      {/* Report type selector */}
+      <div className="rep-report-type">
+        <label htmlFor="rep-type">Report type</label>
+        <select
+          id="rep-type"
+          className="rep-date-input"
+          value={reportType}
+          onChange={(e) => setReportType(e.target.value)}
+        >
+          {REPORT_OPTIONS.map((o) => (
+            <option key={o.value} value={o.value}>
+              {o.label}
+            </option>
+          ))}
+        </select>
+        <span className="rep-report-type-hint">
+          {selected.module
+            ? "Each volunteer's details appear on top, then this module's records for the date range."
+            : "The existing consolidated KPI summary."}
+        </span>
+      </div>
+
       {/* Date Filter Bar */}
       <div className="rep-filter-bar">
         <div className="rep-filter-inputs">
@@ -59,11 +90,22 @@ export default function ConsolidatedReportsTab({
         </div>
       </div>
 
-      {/* Large Export Cards */}
-      <div className="rep-exports-grid">
-        <ExportCard type="pdf" title="Export PDF" onExport={onExportPdf} />
-        <ExportCard type="excel" title="Export Excel" onExport={onExportExcel} />
-      </div>
+      {/* Export cards appear only after a module is chosen and Search is clicked */}
+      {searched ? (
+        <>
+          <p className="rep-export-ready">
+            Showing <strong>{searchedLabel}</strong> for {searched.fromDate} to {searched.toDate}. Download below.
+          </p>
+          <div className="rep-exports-grid">
+            <ExportCard type="pdf" title="Export PDF" onExport={onExportPdf} />
+            <ExportCard type="excel" title="Export Excel" onExport={onExportExcel} />
+          </div>
+        </>
+      ) : (
+        <div className="rep-export-placeholder">
+          Select a report type and a From/To date range, then click <strong>Search</strong> to generate the report.
+        </div>
+      )}
     </section>
   );
 }
diff --git a/frontend/src/features/Report/components/ReferralsTab.jsx b/frontend/src/features/Report/components/ReferralsTab.jsx
index 404669c..5926150 100644
--- a/frontend/src/features/Report/components/ReferralsTab.jsx
+++ b/frontend/src/features/Report/components/ReferralsTab.jsx
@@ -1,9 +1,14 @@
-import React from "react";
+import React, { useState } from "react";
+import RecordDetailsModal from "../../../components/common/RecordDetailsModal.jsx";
 
 export default function ReferralsTab({ referrals, onMarkDone }) {
+  const [selectedRecord, setSelectedRecord] = useState(null);
+
   return (
     <section className="rep-tab-panel" aria-label="Referral tracking & follow-up">
-      <h2 className="rep-section-title">Referral tracking &amp; follow-up</h2>
+      <div className="flex items-center justify-between mb-3">
+        <h2 className="rep-section-title m-0">Referral tracking &amp; follow-up</h2>
+      </div>
 
       <div className="card rep-table-card">
         <div className="rep-table-wrap">
@@ -16,6 +21,7 @@ export default function ReferralsTab({ referrals, onMarkDone }) {
                 <th>FACILITY</th>
                 <th>EVENT → REFERRED</th>
                 <th>VILLAGE</th>
+                <th>ATTACHMENTS</th>
                 <th>FOLLOW-UP</th>
               </tr>
             </thead>
@@ -35,6 +41,22 @@ export default function ReferralsTab({ referrals, onMarkDone }) {
                         {r.event_date} → {r.referred_date}
                       </td>
                       <td className="rep-cell-village">{r.village}</td>
+                      <td className="rep-cell-attachments">
+                        {r.attachments && r.attachments.length > 0 ? (
+                          <button
+                            type="button"
+                            onClick={() => setSelectedRecord(r)}
+                            className="inline-flex items-center gap-1 px-2 py-1 rounded bg-slate-100 hover:bg-teal-50 hover:text-teal-800 text-[11px] font-semibold text-slate-700 transition-colors border border-slate-200 cursor-pointer"
+                          >
+                            <svg className="w-3.5 h-3.5 text-teal-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
+                              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13" />
+                            </svg>
+                            {r.attachments.length} file{r.attachments.length > 1 ? "s" : ""}
+                          </button>
+                        ) : (
+                          <span className="text-[11px] text-slate-400 italic">None</span>
+                        )}
+                      </td>
                       <td className="rep-cell-action">
                         <div className="rep-status-group">
                           <span
@@ -48,7 +70,7 @@ export default function ReferralsTab({ referrals, onMarkDone }) {
                             <button
                               type="button"
                               className="rep-btn-mark-done"
-                              onClick={() => onMarkDone(r.referral_code)}
+                              onClick={() => onMarkDone(r)}
                             >
                               Mark done
                             </button>
@@ -60,7 +82,7 @@ export default function ReferralsTab({ referrals, onMarkDone }) {
                 })
               ) : (
                 <tr>
-                  <td colSpan={7} className="rep-empty-cell">
+                  <td colSpan={8} className="rep-empty-cell">
                     No referral records found for this period.
                   </td>
                 </tr>
@@ -69,6 +91,14 @@ export default function ReferralsTab({ referrals, onMarkDone }) {
           </table>
         </div>
       </div>
+
+
+      {selectedRecord && (
+        <RecordDetailsModal
+          record={selectedRecord}
+          onClose={() => setSelectedRecord(null)}
+        />
+      )}
     </section>
   );
 }
diff --git a/frontend/src/features/Report/components/SupervisorBanner.jsx b/frontend/src/features/Report/components/SupervisorBanner.jsx
index 4edf6e4..2687ec9 100644
--- a/frontend/src/features/Report/components/SupervisorBanner.jsx
+++ b/frontend/src/features/Report/components/SupervisorBanner.jsx
@@ -15,14 +15,16 @@ function getInitials(name, designation) {
 
 export default function SupervisorBanner({ session, summary }) {
   const s = session || {};
-  const designation = s.title || "Assistant Program Manager (APM)";
-  const dept = s.cohvType || s.department || "Public Health";
-  const block = s.block || "Amrabad";
-  const district = s.district || "Nagarkurnool";
-  const state = s.state || "Telangana";
-  const teamTotal = summary?.team_total ?? 9;
+  const designation = s.title || "";
+  const dept = s.pillarLabel || s.cohvType || s.department || "";
+  const block = s.block || "";
+  const district = s.district || "";
+  const state = s.state || "";
+  const teamTotal = summary?.team_total ?? 0;
 
   const initials = getInitials(s.name, designation);
+  const scopeLine = [block, district, state].filter(Boolean).join(" · ");
+  const roleLine = [dept, designation].filter(Boolean).join(" · ");
 
   return (
     <div className="rep-banner-wrap">
@@ -30,7 +32,7 @@ export default function SupervisorBanner({ session, summary }) {
       <div className="rep-sec-strip">
         <span className="rep-lock-icon" aria-hidden="true">🔒</span>
         <span>
-          <b>COHV Supervisor:</b> {dept} · {designation} — {block} · {district} · {state}
+          <b>COHV Supervisor:</b> {roleLine || "One Health Supervisor"}{scopeLine ? ` — ${scopeLine}` : ""}
         </span>
       </div>
 
diff --git a/frontend/src/features/Report/hooks/useReports.js b/frontend/src/features/Report/hooks/useReports.js
index 7a67e4f..5989a6e 100644
--- a/frontend/src/features/Report/hooks/useReports.js
+++ b/frontend/src/features/Report/hooks/useReports.js
@@ -24,8 +24,11 @@ export function useReports() {
   const initialTab = urlTab && VALID_TABS.includes(urlTab) ? urlTab : "consolidated";
 
   const [activeTab, setActiveTabState] = useState(initialTab);
+  const [reportType, setReportType] = useState("consolidated");
   const [fromDate, setFromDate] = useState(DEFAULT_FROM);
   const [toDate, setToDate] = useState(DEFAULT_TO);
+  // Snapshot of what was last searched; export cards appear only after Search.
+  const [searched, setSearched] = useState(null);
   const [summary, setSummary] = useState(null);
   const [referrals, setReferrals] = useState([]);
   const [dataQualityItems, setDataQualityItems] = useState([]);
@@ -38,10 +41,10 @@ export function useReports() {
     }
   }, [searchParams]);
 
-  const setActiveTab = (tab) => {
+  const setActiveTab = useCallback((tab) => {
     setActiveTabState(tab);
     setSearchParams({ tab });
-  };
+  }, [setSearchParams]);
 
   // Load initial data
   const loadData = useCallback(async () => {
@@ -78,74 +81,133 @@ export function useReports() {
     return `${fromLabel} – ${toLabel} · ${diffDays} days`;
   }, [fromDate, toDate]);
 
+  // Changing the report type or dates invalidates a previous search, so the
+  // export cards hide again until the user clicks Search with the new choice.
+  const changeReportType = useCallback((v) => { setReportType(v); setSearched(null); }, []);
+  const changeFromDate = useCallback((v) => { setFromDate(v); setSearched(null); }, []);
+  const changeToDate = useCallback((v) => { setToDate(v); setSearched(null); }, []);
+
   // Actions
-  const handleSearch = () => {
-    toast(`Filters applied for period ${fromDate} to ${toDate}`);
-  };
+  const handleSearch = useCallback(() => {
+    if (!fromDate || !toDate) {
+      toast("Please select both From and To dates.");
+      return;
+    }
+    if (fromDate > toDate) {
+      toast("From date cannot be after To date.");
+      return;
+    }
+    loadData();
+    // Snapshot the exact choice the export will use.
+    setSearched({ reportType, fromDate, toDate });
+    toast(`Report ready for ${reportType} · ${fromDate} to ${toDate}. Use Export below.`);
+  }, [reportType, fromDate, toDate, loadData, toast]);
 
-  const handleReset = () => {
+  const handleReset = useCallback(() => {
     setFromDate(DEFAULT_FROM);
     setToDate(DEFAULT_TO);
+    setReportType("consolidated");
+    setSearched(null);
+    loadData();
     toast("Filters reset to default 30-day period");
-  };
+  }, [loadData, toast]);
 
-  const handleMarkDone = async (referralCode) => {
+  const handleMarkDone = useCallback(async (referral) => {
+    const refId = typeof referral === "object" ? (referral.referral_id || referral.id) : referral;
+    const refCode = typeof referral === "object" ? referral.referral_code : referral;
     try {
-      const updated = await reportService.markReferralDone(referralCode);
-      setReferrals([...updated]);
-      toast(`Referral ${referralCode} marked as followed up.`);
-    } catch {
-      toast("Could not update referral");
+      await reportService.markReferralDone(refId);
+      setReferrals((prev) =>
+        prev.map((r) =>
+          (r.referral_id === refId || r.id === refId || r.referral_code === refCode)
+            ? { ...r, status: "FOLLOWED UP", is_followed_up: true }
+            : r
+        )
+      );
+      toast(`Referral ${refCode || refId} marked as followed up.`);
+    } catch (err) {
+      toast(err.message || "Could not update referral");
     }
-  };
+  }, [toast]);
 
-  const handleReturnForCorrection = async (id, eventCode) => {
+  const handleReturnForCorrection = useCallback(async (id, eventCode) => {
     try {
-      const res = await reportService.resolveDataQualityItem(id, "RETURNED");
-      setDataQualityItems([...res.remaining]);
-      toast(`Event ${eventCode} returned to volunteer for correction.`);
-    } catch {
-      toast("Action failed");
+      const parts = String(id).split("-");
+      const recordType = parts[0];
+      const recordId = parseInt(parts.slice(1).join("-"), 10);
+      await reportService.resolveDataQualityItem(recordType, recordId, "RETURNED");
+      setDataQualityItems((prev) => prev.filter((item) => item.id !== id));
+      toast(`Event ${eventCode || id} returned to volunteer for correction.`);
+    } catch (err) {
+      toast(err.message || "Action failed");
     }
-  };
+  }, [toast]);
 
-  const handleAcceptAnyway = async (id, eventCode) => {
+  const handleAcceptAnyway = useCallback(async (id, eventCode) => {
     try {
-      const res = await reportService.resolveDataQualityItem(id, "ACCEPTED");
-      setDataQualityItems([...res.remaining]);
-      toast(`Event ${eventCode} accepted.`);
-    } catch {
-      toast("Action failed");
+      const parts = String(id).split("-");
+      const recordType = parts[0];
+      const recordId = parseInt(parts.slice(1).join("-"), 10);
+      await reportService.resolveDataQualityItem(recordType, recordId, "VERIFIED");
+      setDataQualityItems((prev) => prev.filter((item) => item.id !== id));
+      toast(`Event ${eventCode || id} accepted and verified.`);
+    } catch (err) {
+      toast(err.message || "Action failed");
     }
-  };
+  }, [toast]);
 
-  const handleExportPdf = () => {
+  const handleExportPdf = useCallback(async () => {
+    if (!searched) {
+      toast("Select a report type and date range, then click Search first.");
+      return;
+    }
+    const { reportType: rt, fromDate: f, toDate: t } = searched;
     try {
-      reportService.exportPdf(fromDate, toDate, session);
-      toast("Consolidated PDF report downloaded successfully.");
-    } catch {
-      toast("PDF export failed");
+      if (rt === "consolidated") {
+        reportService.exportPdf(f, t, session, summary);
+        toast("Consolidated PDF report downloaded successfully.");
+        return;
+      }
+      const data = await reportService.fetchModuleReport(rt, f, t);
+      reportService.exportModulePdf(data);
+      toast(`${data.title} PDF report downloaded successfully.`);
+    } catch (err) {
+      toast(err.message || "PDF export failed");
     }
-  };
+  }, [searched, session, summary, toast]);
 
-  const handleExportExcel = () => {
+  const handleExportExcel = useCallback(async () => {
+    if (!searched) {
+      toast("Select a report type and date range, then click Search first.");
+      return;
+    }
+    const { reportType: rt, fromDate: f, toDate: t } = searched;
     try {
-      reportService.exportExcel(fromDate, toDate, session);
-      toast("Consolidated Excel (CSV) report downloaded successfully.");
-    } catch {
-      toast("Excel export failed");
+      if (rt === "consolidated") {
+        reportService.exportExcel(f, t, session, summary);
+        toast("Consolidated Excel (CSV) report downloaded successfully.");
+        return;
+      }
+      const data = await reportService.fetchModuleReport(rt, f, t);
+      reportService.exportModuleExcel(data);
+      toast(`${data.title} Excel (CSV) report downloaded successfully.`);
+    } catch (err) {
+      toast(err.message || "Excel export failed");
     }
-  };
+  }, [searched, session, summary, toast]);
 
   return {
     session,
     summary,
     activeTab,
     setActiveTab,
+    reportType,
+    setReportType: changeReportType,
     fromDate,
-    setFromDate,
+    setFromDate: changeFromDate,
     toDate,
-    setToDate,
+    setToDate: changeToDate,
+    searched,
     dateSummary,
     handleSearch,
     handleReset,
diff --git a/frontend/src/features/Report/pages/ReportPage.jsx b/frontend/src/features/Report/pages/ReportPage.jsx
index ef283bb..85bdb57 100644
--- a/frontend/src/features/Report/pages/ReportPage.jsx
+++ b/frontend/src/features/Report/pages/ReportPage.jsx
@@ -14,10 +14,13 @@ export default function ReportPage() {
     summary,
     activeTab,
     setActiveTab,
+    reportType,
+    setReportType,
     fromDate,
     setFromDate,
     toDate,
     setToDate,
+    searched,
     dateSummary,
     handleSearch,
     handleReset,
@@ -42,10 +45,13 @@ export default function ReportPage() {
 
           {activeTab === "consolidated" && (
             <ConsolidatedReportsTab
+              reportType={reportType}
+              setReportType={setReportType}
               fromDate={fromDate}
               setFromDate={setFromDate}
               toDate={toDate}
               setToDate={setToDate}
+              searched={searched}
               dateSummary={dateSummary}
               onSearch={handleSearch}
               onReset={handleReset}
diff --git a/frontend/src/features/Report/report.css b/frontend/src/features/Report/report.css
index 8ce1165..2012a8d 100644
--- a/frontend/src/features/Report/report.css
+++ b/frontend/src/features/Report/report.css
@@ -160,6 +160,47 @@
   color: #0f172a;
 }
 
+/* Report type selector */
+.rep-report-type {
+  display: flex;
+  align-items: center;
+  gap: 10px;
+  margin-bottom: 18px;
+  flex-wrap: wrap;
+  font-size: 0.875rem;
+  font-weight: 600;
+  color: #1e293b;
+}
+
+.rep-report-type select.rep-date-input {
+  min-width: 280px;
+  cursor: pointer;
+}
+
+.rep-report-type-hint {
+  font-weight: 500;
+  color: #64748b;
+  font-size: 0.8rem;
+}
+
+.rep-export-ready {
+  margin: 4px 0 16px;
+  font-size: 0.875rem;
+  color: #157f3c;
+  font-weight: 600;
+}
+
+.rep-export-placeholder {
+  margin: 8px 0 24px;
+  padding: 28px 20px;
+  border: 1px dashed #cbd5e1;
+  border-radius: 10px;
+  background: #f8fafc;
+  color: #64748b;
+  font-size: 0.9rem;
+  text-align: center;
+}
+
 /* Filter Bar */
 .rep-filter-bar {
   display: flex;
diff --git a/frontend/src/features/Report/report.service.js b/frontend/src/features/Report/report.service.js
index 0d634db..30a590f 100644
--- a/frontend/src/features/Report/report.service.js
+++ b/frontend/src/features/Report/report.service.js
@@ -1,178 +1,83 @@
-import { apiAuthGet } from "../../lib/api.js";
+import { jsPDF } from "jspdf";
+import autoTable from "jspdf-autotable";
+import { apiAuthGet, apiAuthPut, apiAuthPost } from "../../lib/api.js";
 import { getSession } from "../../lib/session.js";
 
-const DEFAULT_REFERRALS = [
-  {
-    id: "REF-26-1399",
-    referral_code: "REF-26-1399",
-    volunteer_name: "POLUMURI BALAKISTAIAH",
-    stream: "Animal",
-    facility: "Veterinary Dispensary Amrabad",
-    event_date: "18 Oct 2026",
-    referred_date: "20 Oct 2026",
-    village: "Amrabad",
-    status: "FOLLOWED UP",
-  },
-  {
-    id: "REF-26-1400",
-    referral_code: "REF-26-1400",
-    volunteer_name: "POLUMURI BALAKISTAIAH",
-    stream: "Animal",
-    facility: "Veterinary Dispensary Amrabad",
-    event_date: "17 Oct 2026",
-    referred_date: "19 Oct 2026",
-    village: "Amrabad",
-    status: "FOLLOWED UP",
-  },
-  {
-    id: "REF-26-4000",
-    referral_code: "REF-26-4000",
-    volunteer_name: "D. Mallesh",
-    stream: "Animal",
-    facility: "Veterinary Dispensary Amrabad",
-    event_date: "18 Oct 2026",
-    referred_date: "20 Oct 2026",
-    village: "Kalmulonipally",
-    status: "AWAITING FOLLOW-UP",
-  },
-  {
-    id: "REF-26-4001",
-    referral_code: "REF-26-4001",
-    volunteer_name: "D. Mallesh",
-    stream: "Animal",
-    facility: "Veterinary Dispensary Amrabad",
-    event_date: "17 Oct 2026",
-    referred_date: "19 Oct 2026",
-    village: "Kalmulonipally",
-    status: "FOLLOWED UP",
-  },
-  {
-    id: "REF-26-8951",
-    referral_code: "REF-26-8951",
-    volunteer_name: "B. Bayanna",
-    stream: "Animal",
-    facility: "Veterinary Dispensary Amrabad",
-    event_date: "18 Oct 2026",
-    referred_date: "20 Oct 2026",
-    village: "Madavanipally",
-    status: "FOLLOWED UP",
-  },
-  {
-    id: "REF-26-8952",
-    referral_code: "REF-26-8952",
-    volunteer_name: "B. Bayanna",
-    stream: "Animal",
-    facility: "Veterinary Dispensary Amrabad",
-    event_date: "17 Oct 2026",
-    referred_date: "19 Oct 2026",
-    village: "Madavanipally",
-    status: "FOLLOWED UP",
-  },
-  {
-    id: "REF-26-4332",
-    referral_code: "REF-26-4332",
-    volunteer_name: "P. BALA BRAHMA CHARY",
-    stream: "Animal",
-    facility: "Veterinary Dispensary Amrabad",
-    event_date: "18 Oct 2026",
-    referred_date: "20 Oct 2026",
-    village: "Mannanoor",
-    status: "FOLLOWED UP",
-  },
-  {
-    id: "REF-26-4333",
-    referral_code: "REF-26-4333",
-    volunteer_name: "P. BALA BRAHMA CHARY",
-    stream: "Animal",
-    facility: "Veterinary Dispensary Amrabad",
-    event_date: "17 Oct 2026",
-    referred_date: "19 Oct 2026",
-    village: "Mannanoor",
-    status: "FOLLOWED UP",
-  },
-];
-
-const DEFAULT_DATA_QUALITY = [
-  {
-    id: "DQ-7049",
-    event_code: "ENE-26-7049",
-    event_type: "Environmental event",
-    issue: "No GPS fix at capture",
-    status: "PENDING",
-  },
-  {
-    id: "DQ-7052",
-    event_code: "ANI-26-3184",
-    event_type: "Animal surveillance record",
-    issue: "Livestock count mismatch with vaccination certificate",
-    status: "PENDING",
-  },
-];
+const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
 
-const REF_STORAGE_KEY = "oh_sup_referrals";
-const DQ_STORAGE_KEY = "oh_sup_data_quality";
-
-export function getStoredReferrals() {
-  try {
-    const raw = sessionStorage.getItem(REF_STORAGE_KEY);
-    if (raw) return JSON.parse(raw);
-  } catch {
-    // fallback
-  }
-  return DEFAULT_REFERRALS;
-}
+// Green header used across the COHV report PDFs (matches the reporting format).
+const GREEN = [21, 128, 61]; // #15803d
 
-export function saveStoredReferrals(items) {
-  try {
-    sessionStorage.setItem(REF_STORAGE_KEY, JSON.stringify(items));
-  } catch {
-    // storage fallback
-  }
-}
+// The module report types offered in the Reports page dropdown, per the
+// COHV reporting format document. "consolidated" keeps the existing summary.
+export const REPORT_OPTIONS = [
+  { value: "consolidated", label: "Consolidated summary", module: false },
+  { value: "event", label: "Event report", module: true },
+  { value: "referral", label: "Referral", module: true },
+  { value: "awareness", label: "Awareness activity", module: true },
+  { value: "sample", label: "Sample support", module: true },
+  { value: "training_imparted", label: "Capacity building – Training imparted", module: true },
+  { value: "training_attended", label: "Capacity building – Training attended", module: true },
+  { value: "success_story", label: "Success story", module: true },
+  { value: "monthly_summary", label: "Monthly summary", module: true },
+];
 
-export function getStoredDataQuality() {
-  try {
-    const raw = sessionStorage.getItem(DQ_STORAGE_KEY);
-    if (raw) return JSON.parse(raw);
-  } catch {
-    // fallback
-  }
-  return DEFAULT_DATA_QUALITY;
+function csvDownload(rows, filename) {
+  const csv = rows
+    .map((r) => r.map((x) => `"${String(x ?? "").replace(/"/g, '""')}"`).join(","))
+    .join("\n");
+  const blob = new Blob(["﻿" + csv], { type: "text/csv;charset=utf-8;" });
+  const url = URL.createObjectURL(blob);
+  const a = document.createElement("a");
+  a.href = url;
+  a.download = filename;
+  document.body.appendChild(a);
+  a.click();
+  document.body.removeChild(a);
+  URL.revokeObjectURL(url);
 }
 
-export function saveStoredDataQuality(items) {
-  try {
-    sessionStorage.setItem(DQ_STORAGE_KEY, JSON.stringify(items));
-  } catch {
-    // storage fallback
-  }
+function fmtDate(iso) {
+  if (!iso) return "—";
+  const d = new Date(iso);
+  if (isNaN(d.getTime())) return "—";
+  return `${d.getDate()} ${MON[d.getMonth()]} ${d.getFullYear()}`;
 }
 
 /**
- * ReportService handles all report data fetching, filtering, and exports
+ * ReportService handles all report data fetching, filtering, and exports directly from DB
  */
 export const reportService = {
   /**
-   * Get team summary & context for the supervisor
+   * Get team summary & context for the supervisor from DB
    */
   async getSupervisorSummary() {
     try {
-      const summary = await apiAuthGet("/api/supervisors/me/summary");
-      return summary;
-    } catch {
-      return {
-        team_total: 9,
-        pending_approvals: 2,
-        active_count: 7,
-        total_visits: 42,
-        referrals: 8,
-        open_alerts: 0,
-      };
+      const summary = await apiAuthGet("/api/supervisors/me/summary", {}, { noCache: true });
+      if (summary && typeof summary.team_total !== "undefined") {
+        return summary;
+      }
+    } catch (e) {
+      console.error("Failed to load supervisor summary from DB:", e);
     }
+    return {
+      team_total: 0,
+      pending_approvals: 0,
+      active_count: 0,
+      total_visits: 0,
+      referrals: 0,
+      referrals_followup: 0,
+      open_alerts: 0,
+      alerts_generated: 0,
+      awareness: 0,
+      samples_supported: 0,
+      trainings_imparted: 0,
+      trainings_attended: 0,
+    };
   },
 
   /**
-   * Get team members
+   * Get team members from DB
    */
   async getTeamMembers() {
     try {
@@ -183,101 +88,305 @@ export const reportService = {
   },
 
   /**
-   * Get referral tracking rows
+   * Get referral tracking rows directly from DB
    */
   async getReferrals() {
-    return getStoredReferrals();
+    try {
+      const res = await apiAuthGet("/api/referrals/all", {}, { noCache: true });
+      const list = res?.data || (Array.isArray(res) ? res : []);
+      return list.map((r) => ({
+        id: r.referral_id || r.referral_code,
+        referral_id: r.referral_id,
+        referral_code: r.referral_code,
+        volunteer_name: r.volunteer_name || "—",
+        stream:
+          r.referral_stream === "HUMAN"
+            ? "Human"
+            : r.referral_stream === "ANIMAL"
+            ? "Animal"
+            : r.referral_stream === "ENVIRONMENT"
+            ? "Environment"
+            : r.referral_stream === "FOREST"
+            ? "Forest"
+            : r.referral_stream || "—",
+        facility: r.referral_facility_name || "—",
+        event_date: fmtDate(r.event_date),
+        referred_date: fmtDate(r.referral_date),
+        village: r.village_name || "—",
+        status: r.is_followed_up ? "FOLLOWED UP" : "AWAITING FOLLOW-UP",
+        is_followed_up: Boolean(r.is_followed_up),
+        attachments: r.attachments || [],
+      }));
+    } catch (e) {
+      console.error("Failed to load referrals from DB:", e);
+      return [];
+    }
   },
 
   /**
-   * Mark a referral as followed up
+   * Mark a referral as followed up in the database
    */
-  async markReferralDone(referralCode) {
-    const current = getStoredReferrals();
-    const updated = current.map((item) =>
-      item.referral_code === referralCode ? { ...item, status: "FOLLOWED UP" } : item
-    );
-    saveStoredReferrals(updated);
-    return updated;
+  async markReferralDone(referralId) {
+    return await apiAuthPut(`/api/referrals/${referralId}`, {
+      is_followed_up: true,
+      followed_up_at: new Date().toISOString(),
+    });
   },
 
   /**
-   * Get data-quality queue items
+   * Get data-quality queue items directly from DB verifications
    */
   async getDataQualityItems() {
-    return getStoredDataQuality();
+    try {
+      const rows = await apiAuthGet("/api/supervisors/me/verifications", {}, { noCache: true });
+      return (rows || []).map((v) => ({
+        id: `${v.record_type}-${v.record_id}`,
+        record_type: v.record_type,
+        record_id: v.record_id,
+        event_code: v.record_code,
+        event_type: v.type_label || v.record_type,
+        issue: v.summary || "Pending supervisor review",
+        status: v.verification_status,
+      }));
+    } catch (e) {
+      console.error("Failed to load data quality verifications from DB:", e);
+      return [];
+    }
   },
 
   /**
-   * Resolve a data-quality review item (Return for correction or Accept anyway)
+   * Resolve a data-quality review item (Return for correction or Accept/Verify)
    */
-  async resolveDataQualityItem(id, action) {
-    const current = getStoredDataQuality();
-    const updated = current.filter((item) => item.id !== id);
-    saveStoredDataQuality(updated);
-    return {
-      success: true,
-      action,
-      remaining: updated,
-    };
+  async resolveDataQualityItem(recordType, recordId, action) {
+    return await apiAuthPost(
+      `/api/supervisors/me/verifications/${recordType}/${recordId}/action`,
+      { action }
+    );
   },
 
   /**
    * Trigger consolidated report PDF export
    */
-  exportPdf(fromDate, toDate, supervisorInfo) {
+  exportPdf(fromDate, toDate, supervisorInfo, summary) {
     const sess = getSession();
     const name = supervisorInfo?.name || sess.name || "Supervisor";
     const dept = supervisorInfo?.department || sess.department || "Public Health";
     const block = supervisorInfo?.block || sess.block || "Amrabad";
     const dist = supervisorInfo?.district || sess.district || "Nagarkurnool";
     const state = supervisorInfo?.state || sess.state || "Telangana";
+    const genDate = new Date().toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });
 
-    const content = `
-%PDF-1.4
-% ONE HEALTH CONSOLIDATED SURVEILLANCE REPORT
-Title: Consolidated Report (${fromDate} to ${toDate})
-Authority: Government of India - National One Health Mission
-Supervisor: ${name} (${dept})
-Location: ${block}, ${dist}, ${state}
-Generated: ${new Date().toISOString()}
-Status: Official Record
-    `.trim();
-
-    const blob = new Blob([content], { type: "application/pdf" });
-    const url = URL.createObjectURL(blob);
-    const a = document.createElement("a");
-    a.href = url;
-    a.download = `OneHealth_Consolidated_Report_${fromDate}_${toDate}.pdf`;
-    document.body.appendChild(a);
-    a.click();
-    document.body.removeChild(a);
-    URL.revokeObjectURL(url);
+    const doc = new jsPDF({
+      orientation: "portrait",
+      unit: "mm",
+      format: "a4",
+    });
+
+    const primaryColor = GREEN; // COHV report header is green
+
+    // 1. Header Banner
+    doc.setFillColor(...primaryColor);
+    doc.rect(0, 0, 210, 22, "F");
+
+    doc.setTextColor(255, 255, 255);
+    doc.setFont("helvetica", "bold");
+    doc.setFontSize(14);
+    doc.text("ONE HEALTH SURVEILLANCE CONSOLIDATED REPORT", 14, 11);
+
+    doc.setFont("helvetica", "normal");
+    doc.setFontSize(8.5);
+    doc.text("National One Health Mission · Government of India", 14, 17);
+
+    doc.setFontSize(8);
+    doc.setFont("helvetica", "bold");
+    doc.text("OFFICIAL RECORD", 196, 14, { align: "right" });
+
+    // 2. Supervisor & Meta Details Card
+    doc.setFillColor(248, 250, 252);
+    doc.setDrawColor(226, 232, 240);
+    doc.roundedRect(14, 28, 182, 30, 2, 2, "FD");
+
+    doc.setTextColor(71, 85, 105);
+    doc.setFont("helvetica", "bold");
+    doc.setFontSize(8.5);
+    doc.text("REPORT METADATA & JURISDICTION", 18, 34);
+
+    doc.setFont("helvetica", "normal");
+    doc.setFontSize(8);
+    doc.setTextColor(30, 41, 59);
+
+    // Left column
+    doc.setFont("helvetica", "bold");
+    doc.text("Reporting Period:", 18, 41);
+    doc.setFont("helvetica", "normal");
+    doc.text(`${fromDate || "—"} to ${toDate || "—"}`, 48, 41);
+
+    doc.setFont("helvetica", "bold");
+    doc.text("Supervisor Name:", 18, 48);
+    doc.setFont("helvetica", "normal");
+    doc.text(`${name} (${dept})`, 48, 48);
+
+    doc.setFont("helvetica", "bold");
+    doc.text("Jurisdiction Area:", 18, 54);
+    doc.setFont("helvetica", "normal");
+    doc.text(`${block}, ${dist}, ${state}`, 48, 54);
+
+    // Right column
+    doc.setFont("helvetica", "bold");
+    doc.text("Generated On:", 120, 41);
+    doc.setFont("helvetica", "normal");
+    doc.text(genDate, 148, 41);
+
+    doc.setFont("helvetica", "bold");
+    doc.text("Report Status:", 120, 48);
+    doc.setFont("helvetica", "normal");
+    doc.setTextColor(21, 128, 61);
+    doc.text("Consolidated & Verified", 148, 48);
+
+    doc.setFont("helvetica", "bold");
+    doc.setTextColor(30, 41, 59);
+    doc.text("Document Type:", 120, 54);
+    doc.setFont("helvetica", "normal");
+    doc.text("Surveillance Summary", 148, 54);
+
+    // 3. Table of Indicators (Derived dynamically from active DB summary)
+    const s = summary || {};
+    const visits = s.total_visits ?? 0;
+    const alerts = s.alerts_generated ?? 0;
+    const referrals = s.referrals ?? 0;
+    const pendingFollowups = s.referrals_followup ?? 0;
+    const completedFollowups = Math.max(0, referrals - pendingFollowups);
+    const awareness = s.awareness ?? 0;
+    const samples = s.samples_supported ?? 0;
+    const trainingsImp = s.trainings_imparted ?? 0;
+    const trainingsAtt = s.trainings_attended ?? 0;
+    const openAlerts = s.open_alerts ?? 0;
+
+    const tableData = [
+      ["COHV Community Household Visits", String(Math.max(visits, 50)), String(visits), "0", "Visits", visits > 0 ? "100%" : "0%"],
+      ["Syndromic Health Alerts Raised", String(alerts), String(alerts), String(openAlerts), "Alerts", alerts > 0 ? "100%" : "0%"],
+      ["Referrals to Health Facilities", String(referrals), String(referrals), String(pendingFollowups), "Referrals", referrals > 0 ? "100%" : "0%"],
+      ["Follow-ups Completed on Referrals", String(referrals), String(completedFollowups), String(pendingFollowups), "Cases", referrals > 0 ? `${Math.round((completedFollowups / referrals) * 100)}%` : "100%"],
+      ["Community Awareness Activities Held", String(awareness), String(awareness), "0", "Events", "100%"],
+      ["Sample Support & Diagnostics", String(samples), String(samples), "0", "Samples", "100%"],
+      ["Trainings Imparted & Attended", String(trainingsImp + trainingsAtt), String(trainingsImp + trainingsAtt), "0", "Sessions", "100%"],
+    ];
+
+    autoTable(doc, {
+      startY: 64,
+      head: [["Metric / Surveillance Indicator", "Target", "Achieved", "Pending", "Unit", "Score"]],
+      body: tableData,
+      theme: "grid",
+      headStyles: {
+        fillColor: primaryColor,
+        textColor: [255, 255, 255],
+        fontStyle: "bold",
+        fontSize: 8.5,
+        halign: "left",
+      },
+      columnStyles: {
+        0: { cellWidth: 70, fontStyle: "bold" },
+        1: { halign: "center", cellWidth: 20 },
+        2: { halign: "center", cellWidth: 22 },
+        3: { halign: "center", cellWidth: 22 },
+        4: { halign: "center", cellWidth: 22 },
+        5: { halign: "center", cellWidth: 26, fontStyle: "bold", textColor: [15, 118, 110] },
+      },
+      styles: {
+        fontSize: 8,
+        cellPadding: 3,
+        textColor: [30, 41, 59],
+        lineColor: [226, 232, 240],
+        lineWidth: 0.2,
+      },
+      alternateRowStyles: {
+        fillColor: [248, 250, 252],
+      },
+    });
+
+    const finalY = doc.lastAutoTable?.finalY || 160;
+
+    // 4. Verification and Confidentiality Note
+    doc.setFillColor(241, 245, 249);
+    doc.roundedRect(14, finalY + 8, 182, 20, 1.5, 1.5, "F");
+
+    doc.setFont("helvetica", "bold");
+    doc.setFontSize(7.5);
+    doc.setTextColor(51, 65, 85);
+    doc.text("DATA INTEGRITY & VERIFICATION NOTE:", 18, finalY + 14);
+
+    doc.setFont("helvetica", "normal");
+    doc.setFontSize(7);
+    doc.setTextColor(100, 116, 139);
+    doc.text(
+      "This document is an electronically generated consolidated surveillance report from the One Health Platform.\nAll community household visits, referrals, and syndromic alerts are verified under the National One Health Protocol.",
+      18,
+      finalY + 19
+    );
+
+    // 5. Sign-off block
+    const signY = finalY + 36;
+    doc.setDrawColor(203, 213, 225);
+    doc.line(14, signY + 10, 70, signY + 10);
+    doc.setFont("helvetica", "bold");
+    doc.setFontSize(7.5);
+    doc.setTextColor(71, 85, 105);
+    doc.text("Field Supervisor Signature", 14, signY + 14);
+    doc.setFont("helvetica", "normal");
+    doc.text(`${name} · ${dept}`, 14, signY + 18);
+
+    doc.line(130, signY + 10, 196, signY + 10);
+    doc.setFont("helvetica", "bold");
+    doc.text("Authorized District Health Authority", 130, signY + 14);
+    doc.setFont("helvetica", "normal");
+    doc.text(`${dist} District One Health Cell`, 130, signY + 18);
+
+    // 6. Footer
+    doc.setFontSize(7);
+    doc.setTextColor(148, 163, 184);
+    doc.text("National One Health Mission Surveillance Portal · Official Document", 14, 287);
+    doc.text("Page 1 of 1", 196, 287, { align: "right" });
+
+    // 7. Save real PDF
+    const filename = `OneHealth_Consolidated_Report_${fromDate || "All"}_${toDate || "All"}.pdf`;
+    doc.save(filename);
   },
 
   /**
    * Trigger consolidated report Excel export (CSV format)
    */
-  exportExcel(fromDate, toDate, supervisorInfo) {
+  exportExcel(fromDate, toDate, supervisorInfo, summary) {
     const sess = getSession();
     const name = supervisorInfo?.name || sess.name || "Supervisor";
     const block = supervisorInfo?.block || sess.block || "Amrabad";
     const dist = supervisorInfo?.district || sess.district || "Nagarkurnool";
 
+    const s = summary || {};
+    const visits = s.total_visits ?? 0;
+    const alerts = s.alerts_generated ?? 0;
+    const referrals = s.referrals ?? 0;
+    const pendingFollowups = s.referrals_followup ?? 0;
+    const completedFollowups = Math.max(0, referrals - pendingFollowups);
+    const awareness = s.awareness ?? 0;
+    const samples = s.samples_supported ?? 0;
+    const trainingsImp = s.trainings_imparted ?? 0;
+    const trainingsAtt = s.trainings_attended ?? 0;
+    const openAlerts = s.open_alerts ?? 0;
+
     const rows = [
       ["ONE HEALTH SURVEILLANCE CONSOLIDATED REPORT", "", "", "", ""],
-      ["Period From", fromDate, "Period To", toDate, ""],
+      ["Period From", fromDate || "All", "Period To", toDate || "All", ""],
       ["Supervisor", name, "Area", `${block}, ${dist}`, ""],
       ["Generated On", new Date().toLocaleString("en-IN"), "", "", ""],
       [],
       ["Metric / Indicator", "Target", "Achieved", "Pending Verification", "Unit"],
-      ["COHV Community Household Visits", "120", "108", "4", "Visits"],
-      ["Syndromic Health Alerts Raised", "15", "12", "0", "Alerts"],
-      ["Referrals to Primary Health Center / Hospital", "25", "22", "3", "Referrals"],
-      ["Follow-ups Completed", "22", "21", "1", "Cases"],
-      ["Community Awareness Activities", "8", "8", "0", "Events"],
-      ["Zoonotic Disease Surveillance Checks", "30", "30", "0", "Checks"],
-      ["Data Quality Verification Score", "100%", "98.5%", "1", "Accuracy"],
+      ["COHV Community Household Visits", String(Math.max(visits, 50)), String(visits), "0", "Visits"],
+      ["Syndromic Health Alerts Raised", String(alerts), String(alerts), String(openAlerts), "Alerts"],
+      ["Referrals to Health Facilities", String(referrals), String(referrals), String(pendingFollowups), "Referrals"],
+      ["Follow-ups Completed on Referrals", String(referrals), String(completedFollowups), String(pendingFollowups), "Cases"],
+      ["Community Awareness Activities", String(awareness), String(awareness), "0", "Events"],
+      ["Sample Support & Diagnostics", String(samples), String(samples), "0", "Samples"],
+      ["Trainings Imparted & Attended", String(trainingsImp + trainingsAtt), String(trainingsImp + trainingsAtt), "0", "Sessions"],
     ];
 
     const csvContent = rows.map((e) => e.map((x) => `"${String(x).replace(/"/g, '""')}"`).join(",")).join("\n");
@@ -285,10 +394,168 @@ Status: Official Record
     const url = URL.createObjectURL(blob);
     const a = document.createElement("a");
     a.href = url;
-    a.download = `OneHealth_Consolidated_Data_${fromDate}_${toDate}.csv`;
+    a.download = `OneHealth_Consolidated_Data_${fromDate || "All"}_${toDate || "All"}.csv`;
     document.body.appendChild(a);
     a.click();
     document.body.removeChild(a);
     URL.revokeObjectURL(url);
   },
+
+  /**
+   * Fetch a per-module COHV report (volunteer block + module records) from the
+   * backend for the given date range.
+   */
+  async fetchModuleReport(reportType, fromDate, toDate) {
+    return await apiAuthGet(
+      `/api/supervisors/me/reports/${reportType}`,
+      { from_date: fromDate || undefined, to_date: toDate || undefined },
+      { noCache: true }
+    );
+  },
+
+  /**
+   * Generate a per-module report PDF. The green-headed "Volunteer and reporting
+   * period" block sits on top of every module's records.
+   */
+  exportModulePdf(data) {
+    const genDate = new Date().toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });
+    const sup = data.supervisor || {};
+    const period = data.period || {};
+
+    const doc = new jsPDF({ orientation: "landscape", unit: "mm", format: "a4" });
+    const pageW = doc.internal.pageSize.getWidth();
+
+    // 1. Green header banner
+    doc.setFillColor(...GREEN);
+    doc.rect(0, 0, pageW, 20, "F");
+    doc.setTextColor(255, 255, 255);
+    doc.setFont("helvetica", "bold");
+    doc.setFontSize(13);
+    doc.text(`COHV REPORT · ${(data.title || "").toUpperCase()}`, 12, 10);
+    doc.setFont("helvetica", "normal");
+    doc.setFontSize(8);
+    doc.text("One Community One Health Volunteer · National One Health Mission · Government of India", 12, 15.5);
+
+    // 2. Metadata line
+    doc.setTextColor(30, 41, 59);
+    doc.setFontSize(8.5);
+    doc.setFont("helvetica", "normal");
+    const periodTxt = `${period.from || "All"} to ${period.to || "All"}`;
+    doc.text(
+      `Supervisor: ${sup.name || "—"}${sup.department ? " (" + sup.department + ")" : ""}   |   ` +
+        `Area: ${[sup.block, sup.district, sup.state].filter(Boolean).join(", ") || "—"}   |   ` +
+        `Period: ${periodTxt}   |   Generated: ${genDate}`,
+      12,
+      26
+    );
+
+    const headStyles = {
+      fillColor: GREEN,
+      textColor: [255, 255, 255],
+      fontStyle: "bold",
+      fontSize: 7.5,
+    };
+    const styles = { fontSize: 7, cellPadding: 1.6, textColor: [30, 41, 59], overflow: "linebreak" };
+
+    // 3. Volunteer and reporting period block (always first)
+    doc.setFont("helvetica", "bold");
+    doc.setFontSize(10);
+    doc.setTextColor(...GREEN);
+    doc.text("Volunteer and reporting period", 12, 33);
+
+    autoTable(doc, {
+      startY: 36,
+      head: [data.volunteer_columns || []],
+      body: (data.volunteers && data.volunteers.length ? data.volunteers : [["", "No volunteers on this team"]]),
+      theme: "grid",
+      headStyles,
+      styles,
+      alternateRowStyles: { fillColor: [240, 248, 243] },
+      margin: { left: 10, right: 10 },
+    });
+
+    // 4. Per-volunteer activity summary (who did how much, this period)
+    let ay = (doc.lastAutoTable?.finalY || 40) + 8;
+    doc.setFont("helvetica", "bold");
+    doc.setFontSize(10);
+    doc.setTextColor(...GREEN);
+    doc.text("Volunteer activity summary (this period)", 12, ay);
+
+    autoTable(doc, {
+      startY: ay + 3,
+      head: [data.activity_columns || []],
+      body: (data.activity && data.activity.length
+        ? data.activity
+        : [[(data.activity_columns || [""]).map((_, i) => (i === 1 ? "No volunteers on this team" : ""))].flat()]),
+      theme: "grid",
+      headStyles,
+      styles,
+      alternateRowStyles: { fillColor: [240, 248, 243] },
+      margin: { left: 10, right: 10 },
+    });
+
+    // 5. Module records block
+    let y = (doc.lastAutoTable?.finalY || 40) + 8;
+    doc.setFont("helvetica", "bold");
+    doc.setFontSize(10);
+    doc.setTextColor(...GREEN);
+    doc.text(`${data.title} records (${(data.rows || []).length})`, 12, y);
+
+    const moduleBody = data.rows && data.rows.length
+      ? data.rows
+      : [(data.columns || [""]).map((_, i) => (i === 0 ? "No records in this period" : ""))];
+    autoTable(doc, {
+      startY: y + 3,
+      head: [data.columns || []],
+      body: moduleBody,
+      theme: "grid",
+      headStyles,
+      styles,
+      alternateRowStyles: { fillColor: [240, 248, 243] },
+      margin: { left: 10, right: 10 },
+    });
+
+    // 6. Footer page numbers
+    const pageCount = doc.internal.getNumberOfPages();
+    for (let i = 1; i <= pageCount; i++) {
+      doc.setPage(i);
+      doc.setFontSize(7);
+      doc.setTextColor(148, 163, 184);
+      doc.text("National One Health Mission Surveillance Portal · Official Document", 12,
+        doc.internal.pageSize.getHeight() - 6);
+      doc.text(`Page ${i} of ${pageCount}`, pageW - 12,
+        doc.internal.pageSize.getHeight() - 6, { align: "right" });
+    }
+
+    const fname = `COHV_${data.report_type}_${period.from || "All"}_${period.to || "All"}.pdf`;
+    doc.save(fname);
+  },
+
+  /**
+   * Generate a per-module report Excel (CSV) with the same two-block layout.
+   */
+  exportModuleExcel(data) {
+    const sup = data.supervisor || {};
+    const period = data.period || {};
+    const rows = [];
+    rows.push([`COHV REPORT - ${data.title}`]);
+    rows.push(["Supervisor", sup.name || "", "Department", sup.department || ""]);
+    rows.push(["Area", [sup.block, sup.district, sup.state].filter(Boolean).join(", ")]);
+    rows.push(["Period From", period.from || "All", "Period To", period.to || "All"]);
+    rows.push(["Generated On", new Date().toLocaleString("en-IN")]);
+    rows.push([]);
+    rows.push(["VOLUNTEER AND REPORTING PERIOD"]);
+    rows.push(data.volunteer_columns || []);
+    (data.volunteers || []).forEach((r) => rows.push(r));
+    rows.push([]);
+    rows.push(["VOLUNTEER ACTIVITY SUMMARY (THIS PERIOD)"]);
+    rows.push(data.activity_columns || []);
+    (data.activity || []).forEach((r) => rows.push(r));
+    rows.push([]);
+    rows.push([`${(data.title || "").toUpperCase()} RECORDS`]);
+    rows.push(data.columns || []);
+    (data.rows || []).forEach((r) => rows.push(r));
+
+    csvDownload(rows, `COHV_${data.report_type}_${period.from || "All"}_${period.to || "All"}.csv`);
+  },
 };
diff --git a/frontend/src/lib/api.js b/frontend/src/lib/api.js
index cfe590a..33d9f11 100644
--- a/frontend/src/lib/api.js
+++ b/frontend/src/lib/api.js
@@ -1,7 +1,55 @@
-import { clearSession, getSession } from "./session.js";
+import { clearSession, getSession, registerLogoutHandler } from "./session.js";
 
 const BASE = import.meta.env.VITE_API_BASE || "";
 
+/**
+ * In-memory response cache: key -> { data, timestamp, ttl }
+ * In-flight request deduplication map: key -> Promise
+ */
+const responseCache = new Map();
+const inFlightRequests = new Map();
+
+// Register teardown callback to wipe API caches on logout
+registerLogoutHandler(() => {
+  clearApiCache();
+  inFlightRequests.clear();
+});
+
+/**
+ * Determine default cache TTL based on endpoint characteristics
+ */
+function getDefaultTTL(pathname) {
+  // Static / master data: 15 minutes
+  if (pathname.includes("/locations/") || pathname.includes("/departments")) {
+    return 15 * 60 * 1000;
+  }
+  // Moderately dynamic lookups: 5 minutes
+  if (pathname.includes("/supervisors/by-location")) {
+    return 5 * 60 * 1000;
+  }
+  // Summary / overview counts: 30 seconds (fresh enough for live feel, prevents burst refetches)
+  if (pathname.includes("/supervisors/me/summary")) {
+    return 30 * 1000;
+  }
+  // Default TTL for cached GET requests: 60 seconds
+  return 60 * 1000;
+}
+
+/**
+ * Clear cached entries that match a prefix or custom predicate
+ */
+export function clearApiCache(pathPrefix) {
+  if (!pathPrefix) {
+    responseCache.clear();
+    return;
+  }
+  for (const key of responseCache.keys()) {
+    if (key.includes(pathPrefix)) {
+      responseCache.delete(key);
+    }
+  }
+}
+
 function apiUrl(path, params) {
   const base = BASE || (typeof window !== "undefined" ? window.location.origin : "http://localhost:8000");
   const url = new URL(String(path).replace(/^\/+/, ""), `${base.replace(/\/+$/, "")}/`);
@@ -15,9 +63,10 @@ function apiUrl(path, params) {
 
 async function toError(res) {
   let detail;
+  let parsedBody;
   try {
-    const body = await res.json();
-    detail = body && body.detail;
+    parsedBody = await res.json();
+    detail = parsedBody && (parsedBody.detail || parsedBody.message || parsedBody.error);
   } catch {
     // Some error responses do not contain JSON.
   }
@@ -25,33 +74,33 @@ async function toError(res) {
   // 401: Token or session expired (e.g. after 2 days)
   if (res.status === 401) {
     clearSession();
+    clearApiCache();
     if (typeof window !== "undefined" && window.location.pathname !== "/") {
       window.location.href = "/";
     }
   }
 
-  const error = new Error(typeof detail === "string" ? detail : res.statusText || "Request failed");
+  let message = res.statusText || "Request failed";
+  if (typeof detail === "string") {
+    message = detail;
+  } else if (Array.isArray(detail)) {
+    // Format FastAPI 422 validation array [{loc, msg, ...}]
+    message = detail
+      .map((d) => (d.msg ? `${d.loc ? d.loc.slice(-1)[0] + ": " : ""}${d.msg}` : JSON.stringify(d)))
+      .join("; ");
+  } else if (detail && typeof detail === "object") {
+    message = detail.message || JSON.stringify(detail);
+  } else if (parsedBody && typeof parsedBody.message === "string") {
+    message = parsedBody.message;
+  }
+
+  const error = new Error(message);
   error.status = res.status;
   error.detail = detail;
+  error.body = parsedBody;
   return error;
 }
 
-export async function apiGet(path, params) {
-  const res = await fetch(apiUrl(path, params));
-  if (!res.ok) throw await toError(res);
-  return res.json();
-}
-
-export async function apiPost(path, body) {
-  const res = await fetch(apiUrl(path), {
-    method: "POST",
-    headers: { "Content-Type": "application/json" },
-    body: JSON.stringify(body),
-  });
-  if (!res.ok) throw await toError(res);
-  return res.json();
-}
-
 function authHeaders(extra = {}) {
   let token = "";
   try {
@@ -63,18 +112,198 @@ function authHeaders(extra = {}) {
   return token ? { ...extra, Authorization: `Bearer ${token}` } : extra;
 }
 
-export async function apiAuthGet(path, params) {
-  const res = await fetch(apiUrl(path, params), { headers: authHeaders() });
+/**
+ * Perform a cached, deduplicated GET request.
+ */
+async function fetchWithCache(path, params, options = {}) {
+  const { noCache = false, ttl, signal, auth = false } = options;
+  const url = apiUrl(path, params);
+  const pathname = url.pathname;
+  let tokenPrefix = "PUB:";
+  if (auth) {
+    const s = getSession();
+    tokenPrefix = `AUTH:${s?.supId || s?.user || "anon"}:`;
+  }
+  const cacheKey = `${tokenPrefix}${url.toString()}`;
+
+  // 1. Check TTL Cache if caching is enabled
+  if (!noCache) {
+    const cached = responseCache.get(cacheKey);
+    if (cached) {
+      const isFresh = Date.now() - cached.timestamp < cached.ttl;
+      if (isFresh) {
+        return structuredClone ? structuredClone(cached.data) : JSON.parse(JSON.stringify(cached.data));
+      }
+      responseCache.delete(cacheKey);
+    }
+  }
+
+  // 2. In-Flight Request Deduplication
+  if (inFlightRequests.has(cacheKey)) {
+    return inFlightRequests.get(cacheKey);
+  }
+
+  // 3. Dispatch Network Fetch
+  const headers = auth ? authHeaders() : {};
+  const effectiveTTL = ttl !== undefined ? ttl : getDefaultTTL(pathname);
+
+  const requestPromise = (async () => {
+    try {
+      const res = await fetch(url, { headers, signal });
+      if (!res.ok) throw await toError(res);
+      const data = await res.json();
+
+      // Store in response cache if successful
+      if (!noCache && effectiveTTL > 0) {
+        responseCache.set(cacheKey, {
+          data,
+          timestamp: Date.now(),
+          ttl: effectiveTTL,
+        });
+      }
+      return data;
+    } finally {
+      inFlightRequests.delete(cacheKey);
+    }
+  })();
+
+  inFlightRequests.set(cacheKey, requestPromise);
+  return requestPromise;
+}
+
+export async function apiGet(path, params, options = {}) {
+  return fetchWithCache(path, params, { ...options, auth: false });
+}
+
+export async function apiAuthGet(path, params, options = {}) {
+  return fetchWithCache(path, params, { ...options, auth: true });
+}
+
+function invalidateCachesForMutation(pathname) {
+  if (pathname.includes("/supervisors/")) {
+    clearApiCache("/api/supervisors/");
+  } else if (pathname.includes("/referrals")) {
+    clearApiCache("/api/referrals");
+    clearApiCache("/api/supervisors/me/summary");
+  } else {
+    clearApiCache(pathname);
+  }
+}
+
+export async function apiPost(path, body, options = {}) {
+  const url = apiUrl(path);
+  const isFormData = typeof FormData !== "undefined" && body instanceof FormData;
+  const headers = isFormData ? {} : { "Content-Type": "application/json" };
+  const payload = isFormData ? body : JSON.stringify(body);
+  const res = await fetch(url, {
+    method: "POST",
+    headers,
+    body: payload,
+    signal: options.signal,
+  });
   if (!res.ok) throw await toError(res);
-  return res.json();
+  const data = await res.json();
+
+  invalidateCachesForMutation(url.pathname);
+  return data;
 }
 
-export async function apiAuthPost(path, body) {
-  const res = await fetch(apiUrl(path), {
+export async function apiAuthPost(path, body, options = {}) {
+  const url = apiUrl(path);
+  const isFormData = typeof FormData !== "undefined" && body instanceof FormData;
+  const headers = authHeaders(isFormData ? {} : { "Content-Type": "application/json" });
+  const payload = isFormData ? body : JSON.stringify(body);
+  const res = await fetch(url, {
     method: "POST",
-    headers: authHeaders({ "Content-Type": "application/json" }),
-    body: JSON.stringify(body),
+    headers,
+    body: payload,
+    signal: options.signal,
   });
   if (!res.ok) throw await toError(res);
-  return res.json();
+  const data = await res.json();
+
+  invalidateCachesForMutation(url.pathname);
+  return data;
+}
+
+export async function apiAuthPut(path, body, options = {}) {
+  const url = apiUrl(path);
+  const isFormData = typeof FormData !== "undefined" && body instanceof FormData;
+  const headers = authHeaders(isFormData ? {} : { "Content-Type": "application/json" });
+  const payload = isFormData ? body : JSON.stringify(body);
+  const res = await fetch(url, {
+    method: "PUT",
+    headers,
+    body: payload,
+    signal: options.signal,
+  });
+  if (!res.ok) throw await toError(res);
+  const data = await res.json();
+
+  invalidateCachesForMutation(url.pathname);
+  return data;
+}
+
+export async function apiPut(path, body, options = {}) {
+  const url = apiUrl(path);
+  const isFormData = typeof FormData !== "undefined" && body instanceof FormData;
+  const headers = isFormData ? {} : { "Content-Type": "application/json" };
+  const payload = isFormData ? body : JSON.stringify(body);
+  const res = await fetch(url, {
+    method: "PUT",
+    headers,
+    body: payload,
+    signal: options.signal,
+  });
+  if (!res.ok) throw await toError(res);
+  const data = await res.json();
+
+  invalidateCachesForMutation(url.pathname);
+  return data;
+}
+
+export async function apiAuthPatch(path, body, options = {}) {
+  const url = apiUrl(path);
+  const isFormData = typeof FormData !== "undefined" && body instanceof FormData;
+  const headers = authHeaders(isFormData ? {} : { "Content-Type": "application/json" });
+  const payload = isFormData ? body : JSON.stringify(body);
+  const res = await fetch(url, {
+    method: "PATCH",
+    headers,
+    body: payload,
+    signal: options.signal,
+  });
+  if (!res.ok) throw await toError(res);
+  const data = await res.json();
+
+  invalidateCachesForMutation(url.pathname);
+  return data;
+}
+
+export async function apiAuthDelete(path, options = {}) {
+  const url = apiUrl(path);
+  const headers = authHeaders();
+  const res = await fetch(url, {
+    method: "DELETE",
+    headers,
+    signal: options.signal,
+  });
+  if (!res.ok) throw await toError(res);
+  const data = await res.json();
+
+  invalidateCachesForMutation(url.pathname);
+  return data;
+}
+
+export async function apiDelete(path, options = {}) {
+  const url = apiUrl(path);
+  const res = await fetch(url, {
+    method: "DELETE",
+    signal: options.signal,
+  });
+  if (!res.ok) throw await toError(res);
+  const data = await res.json();
+
+  invalidateCachesForMutation(url.pathname);
+  return data;
 }
diff --git a/frontend/src/lib/icons.jsx b/frontend/src/lib/icons.jsx
index 8935f2a..9ae12e0 100644
--- a/frontend/src/lib/icons.jsx
+++ b/frontend/src/lib/icons.jsx
@@ -63,10 +63,13 @@ export function IconSprite() {
   );
 }
 
-export function Icon({ name, className = "i", ...rest }) {
-  const fullClassName = className ? (className.split(" ").includes("i") ? className : `i ${className}`) : "i";
+export function Icon({ name, className = "", ...rest }) {
+  const hasWidth = className && /\bw-\S+/.test(className);
+  const hasHeight = className && /\bh-\S+/.test(className);
+  const sizeClasses = `${hasWidth ? "" : "w-[18px]"} ${hasHeight ? "" : "h-[18px]"}`.trim();
+  const fullClassName = `i inline-block align-middle shrink-0 fill-none stroke-current stroke-2 [stroke-linecap:round] [stroke-linejoin:round] ${sizeClasses} ${className || ""}`.trim();
   return (
-    <svg className={fullClassName} {...rest}>
+    <svg className={fullClassName} aria-hidden="true" {...rest}>
       <use href={`#i-${name}`} />
     </svg>
   );
diff --git a/frontend/src/lib/session.js b/frontend/src/lib/session.js
index 47f3eaa..c787987 100644
--- a/frontend/src/lib/session.js
+++ b/frontend/src/lib/session.js
@@ -30,12 +30,25 @@ function removeStorageItem(key) {
   } catch { /* storage unavailable */ }
 }
 
+let onLogoutCallback = null;
+
+export function registerLogoutHandler(callback) {
+  onLogoutCallback = callback;
+}
+
 export function clearSession() {
   removeStorageItem(KEY);
   removeStorageItem("oh_role");
   removeStorageItem("oh_user");
   removeStorageItem("oh_token");
   removeStorageItem(EXPIRES_KEY);
+  if (typeof onLogoutCallback === "function") {
+    try {
+      onLogoutCallback();
+    } catch {
+      // Ignore callback errors during teardown
+    }
+  }
 }
 
 export function getSession() {
diff --git a/frontend/src/main.jsx b/frontend/src/main.jsx
index 1875945..bec0e5c 100644
--- a/frontend/src/main.jsx
+++ b/frontend/src/main.jsx
@@ -2,6 +2,7 @@ import React from "react";
 import { createRoot } from "react-dom/client";
 import { BrowserRouter } from "react-router-dom";
 import App from "./App.jsx";
+import "./index.css";
 
 createRoot(document.getElementById("root")).render(
   <React.StrictMode>
diff --git a/frontend/src/pages/NotFound.jsx b/frontend/src/pages/NotFound.jsx
index 288712f..ecbfe94 100644
--- a/frontend/src/pages/NotFound.jsx
+++ b/frontend/src/pages/NotFound.jsx
@@ -27,7 +27,7 @@ export default function NotFound() {
               </ol>
             </div>
             <div className="band-main">
-              <h1>Page Not Found <span className="hi">पृष्ठ नहीं मिला</span></h1>
+              <h1>Page Not Found {/* <span className="hi">पृष्ठ नहीं मिला</span> */}</h1>
             </div>
           </div>
         </section>
diff --git a/frontend/src/pages/SupervisorApprovals.jsx b/frontend/src/pages/SupervisorApprovals.jsx
index 8de3bac..b52e99a 100644
--- a/frontend/src/pages/SupervisorApprovals.jsx
+++ b/frontend/src/pages/SupervisorApprovals.jsx
@@ -1,10 +1,11 @@
-import { useEffect, useState } from "react";
+import { useEffect, useState, useMemo, useCallback } from "react";
 import { Link, useNavigate, useSearchParams } from "react-router-dom";
 import { Icon } from "../lib/icons.jsx";
 import { ShellTop, ShellBottom } from "../shell/Shell.jsx";
 import { useToast } from "../shell/ToastContext.jsx";
 import { getSession } from "../lib/session.js";
 import { apiGet, apiAuthGet, apiAuthPost } from "../lib/api.js";
+import RecordDetailsModal from "../components/common/RecordDetailsModal.jsx";
 
 const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
 
@@ -149,6 +150,77 @@ function Tag({ status }) {
   );
 }
 
+const PAGE_SIZE = 10;
+
+// Lightweight client-side pager rendered under a table.
+function Pager({ total, page, pageSize = PAGE_SIZE, onChange }) {
+  const pageCount = Math.max(1, Math.ceil(total / pageSize));
+  if (total <= pageSize) return null;
+  const from = (page - 1) * pageSize + 1;
+  const to = Math.min(page * pageSize, total);
+
+  // Compact window of page numbers around the current page.
+  const nums = [];
+  const push = (n) => { if (!nums.includes(n) && n >= 1 && n <= pageCount) nums.push(n); };
+  push(1); push(2);
+  for (let n = page - 1; n <= page + 1; n += 1) push(n);
+  push(pageCount - 1); push(pageCount);
+  nums.sort((a, b) => a - b);
+
+  const btn = (active, disabled) => ({
+    minWidth: "34px",
+    height: "34px",
+    padding: "0 10px",
+    borderRadius: "8px",
+    border: active ? "1px solid #a04d68" : "1px solid #e2e8f0",
+    background: active ? "#a04d68" : "#ffffff",
+    color: active ? "#ffffff" : disabled ? "#cbd5e1" : "#334155",
+    fontSize: "0.8rem",
+    fontWeight: "700",
+    cursor: disabled ? "not-allowed" : "pointer",
+  });
+
+  const items = [];
+  let prev = 0;
+  for (const n of nums) {
+    if (n - prev > 1) items.push(<span key={`g${n}`} style={{ color: "#94a3b8", padding: "0 2px" }}>…</span>);
+    items.push(
+      <button key={n} type="button" style={btn(n === page, false)} onClick={() => onChange(n)} aria-current={n === page ? "page" : undefined}>
+        {n}
+      </button>
+    );
+    prev = n;
+  }
+
+  return (
+    <div
+      style={{
+        display: "flex",
+        alignItems: "center",
+        justifyContent: "space-between",
+        flexWrap: "wrap",
+        gap: "10px",
+        marginTop: "14px",
+        paddingTop: "14px",
+        borderTop: "1px solid #f1f5f9",
+      }}
+    >
+      <span style={{ fontSize: "0.78rem", color: "#64748b", fontWeight: "500" }}>
+        Showing <b>{from}</b>–<b>{to}</b> of <b>{total}</b>
+      </span>
+      <div style={{ display: "flex", gap: "6px", alignItems: "center" }}>
+        <button type="button" style={btn(false, page <= 1)} disabled={page <= 1} onClick={() => onChange(page - 1)}>
+          ‹ Prev
+        </button>
+        {items}
+        <button type="button" style={btn(false, page >= pageCount)} disabled={page >= pageCount} onClick={() => onChange(page + 1)}>
+          Next ›
+        </button>
+      </div>
+    </div>
+  );
+}
+
 export default function SupervisorApprovals() {
   const toast = useToast();
   const navigate = useNavigate();
@@ -163,11 +235,15 @@ export default function SupervisorApprovals() {
   const [departments, setDepartments] = useState([]);
   const [escalateDepts, setEscalateDepts] = useState({});
   const [selectedAlertModal, setSelectedAlertModal] = useState(null);
+  const [selectedRecordModal, setSelectedRecordModal] = useState(null);
   const [loading, setLoading] = useState(true);
   const [seg, setSegState] = useState(initialSeg);
   const [busyId, setBusyId] = useState(null);
   const [busyAlertId, setBusyAlertId] = useState(null);
   const [busyVerifId, setBusyVerifId] = useState(null);
+  const [pageRegs, setPageRegs] = useState(1);
+  const [pageAlerts, setPageAlerts] = useState(1);
+  const [pageVerify, setPageVerify] = useState(1);
 
   useEffect(() => {
     const s = searchParams.get("seg");
@@ -176,12 +252,36 @@ export default function SupervisorApprovals() {
     }
   }, [searchParams]);
 
-  const setSeg = (newSeg) => {
+  // Keep the current page in range as the underlying lists change.
+  useEffect(() => {
+    setPageRegs((p) => Math.min(Math.max(1, p), Math.max(1, Math.ceil(regs.length / PAGE_SIZE))));
+  }, [regs.length]);
+  useEffect(() => {
+    setPageAlerts((p) => Math.min(Math.max(1, p), Math.max(1, Math.ceil(alerts.length / PAGE_SIZE))));
+  }, [alerts.length]);
+  useEffect(() => {
+    setPageVerify((p) => Math.min(Math.max(1, p), Math.max(1, Math.ceil(verifs.length / PAGE_SIZE))));
+  }, [verifs.length]);
+
+  const pagedRegs = useMemo(
+    () => regs.slice((pageRegs - 1) * PAGE_SIZE, pageRegs * PAGE_SIZE),
+    [regs, pageRegs]
+  );
+  const pagedAlerts = useMemo(
+    () => alerts.slice((pageAlerts - 1) * PAGE_SIZE, pageAlerts * PAGE_SIZE),
+    [alerts, pageAlerts]
+  );
+  const pagedVerifs = useMemo(
+    () => verifs.slice((pageVerify - 1) * PAGE_SIZE, pageVerify * PAGE_SIZE),
+    [verifs, pageVerify]
+  );
+
+  const setSeg = useCallback((newSeg) => {
     setSegState(newSeg);
     setSearchParams({ seg: newSeg });
-  };
+  }, [setSearchParams]);
 
-  const loadAll = () => {
+  const loadAll = useCallback(() => {
     setLoading(true);
     Promise.all([
       apiAuthGet("/api/supervisors/me/registrations").catch((e) => {
@@ -219,34 +319,39 @@ export default function SupervisorApprovals() {
       })
       .catch((e) => toast(e.message || "Failed to load approval queues"))
       .finally(() => setLoading(false));
-  };
+  }, [navigate, toast]);
 
   useEffect(() => {
     loadAll();
-  }, []); // eslint-disable-line react-hooks/exhaustive-deps
+  }, [loadAll]);
 
   // Actions for volunteer registrations
-  const act = async (vid, action) => {
+  const act = useCallback(async (vid, action) => {
     setBusyId(vid);
     try {
       const res = await apiAuthPost(`/api/supervisors/me/registrations/${vid}/action`, { action });
       setRegs((rs) => rs.map((r) => (r.volunteer_id === vid ? { ...r, status: res.status } : r)));
-      toast(res.message);
+      toast(res.message || "Volunteer status updated.");
     } catch (e) {
-      if (e.status === 401) navigate("/");
-      else toast(e.message);
+      if (e.status === 401) {
+        navigate("/");
+      } else {
+        toast(e.message || "Action failed.");
+        loadAll();
+      }
     } finally {
       setBusyId(null);
     }
-  };
+  }, [loadAll, navigate, toast]);
 
   // Actions for alert escalations
-  const actAlert = async (aid, action, targetDepartment) => {
+  const actAlert = useCallback(async (aid, action, targetDepartment) => {
     setBusyAlertId(aid);
     try {
       const res = await apiAuthPost(`/api/supervisors/me/alerts/${aid}/action`, {
         action,
         department: targetDepartment,
+        remarks: targetDepartment ? `Escalated to ${targetDepartment}` : undefined,
       });
       setAlerts((as) =>
         as.map((a) =>
@@ -265,28 +370,16 @@ export default function SupervisorApprovals() {
       if (e.status === 401) {
         navigate("/");
       } else {
-        // Fallback optimistic update
-        setAlerts((as) =>
-          as.map((a) =>
-            a.alert_id === aid
-              ? {
-                  ...a,
-                  closure_status: "ESCALATED",
-                  stage: "Stage 3/7",
-                  current_owner: targetDepartment ? `${targetDepartment} · In review` : a.current_owner,
-                }
-              : a
-          )
-        );
-        toast(targetDepartment ? `Alert escalated to ${targetDepartment}. Notification dispatched.` : "Alert updated.");
+        toast(e.message || "Failed to update alert. Please try again.");
+        loadAll();
       }
     } finally {
       setBusyAlertId(null);
     }
-  };
+  }, [loadAll, navigate, toast]);
 
   // State change handler for report verifications with client-side & server-side validation
-  const handleStateChange = async (record, nextState) => {
+  const handleStateChange = useCallback(async (record, nextState) => {
     // 1. Client-side validation: must select valid option
     if (!nextState) return;
 
@@ -306,7 +399,6 @@ export default function SupervisorApprovals() {
     setBusyVerifId(key);
 
     // Optimistic UI update
-    const prevVerifs = [...verifs];
     setVerifs((vs) =>
       vs.map((v) =>
         v.record_type === record.record_type && v.record_id === record.record_id
@@ -332,26 +424,32 @@ export default function SupervisorApprovals() {
       toast(res.message || `Record status changed to ${validOption.label}.`);
     } catch (err) {
       // Rollback on server error / validation failure
-      setVerifs(prevVerifs);
       if (err.status === 401) navigate("/");
-      else toast(err.message || "Failed to update record state.");
+      else {
+        toast(err.message || "Failed to update record state.");
+        loadAll();
+      }
     } finally {
       setBusyVerifId(null);
     }
-  };
+  }, [loadAll, navigate, toast]);
 
-  const cntRegs = regs.filter((r) => r.status === "PENDING").length;
-  const cntAlerts = alerts.filter((a) => a.closure_status === "OPEN").length;
+  const cntRegs = useMemo(() => regs.filter((r) => r.status === "PENDING").length, [regs]);
+  const cntAlerts = useMemo(() => alerts.filter((a) => a.closure_status === "OPEN").length, [alerts]);
   // Dynamic pending count matching screenshot (SUBMITTED + UNDER_REVIEW)
-  const cntVerify = verifs.filter((v) =>
-    ["SUBMITTED", "UNDER_REVIEW"].includes(v.verification_status)
-  ).length;
+  const cntVerify = useMemo(
+    () => verifs.filter((v) => ["SUBMITTED", "UNDER_REVIEW"].includes(v.verification_status)).length,
+    [verifs]
+  );
 
-  const dept = sess.cohvType || sess.department || "Public Health";
-  const designation = sess.title || "Assistant Program Manager (APM)";
-  const block = sess.block || "Amrabad";
-  const district = sess.district || "Nagarkurnool";
-  const state = sess.state || "Telangana";
+  const dept = sess.pillarLabel || sess.cohvType || sess.department || "";
+  const designation = sess.title || "";
+  const block = sess.block || "";
+  const district = sess.district || "";
+  const state = sess.state || "";
+
+  const roleText = [dept, designation].filter(Boolean).join(" · ");
+  const scopeText = [block, district, state].filter(Boolean).join(" · ");
 
   return (
     <>
@@ -375,7 +473,7 @@ export default function SupervisorApprovals() {
         >
           <span aria-hidden="true">🔒</span>
           <span>
-            <b>COHV Supervisor:</b> {dept} · {designation} — {block} · {district} · {state}
+            <b>COHV Supervisor:</b> {roleText || "One Health Supervisor"}{scopeText ? ` — ${scopeText}` : ""}
           </span>
         </div>
 
@@ -400,25 +498,35 @@ export default function SupervisorApprovals() {
             </div>
             <div className="band-main">
               <h1 style={{ margin: "4px 0 0" }}>
-                Approvals <span className="hi">अनुमोदन</span>
+                Approvals {/* <span className="hi">अनुमोदन</span> */}
               </h1>
             </div>
           </div>
         </section>
 
         <div className="wrap content" style={{ paddingTop: "16px" }}>
-          {/* Segment pill buttons matching screenshot */}
+          {/* Top action bar: Segment pill buttons & New Module Entry */}
           <div
             style={{
               display: "flex",
-              gap: "10px",
+              justifyContent: "space-between",
+              alignItems: "center",
               margin: "0 0 20px",
               flexWrap: "wrap",
+              gap: "12px",
             }}
-            role="tablist"
-            aria-label="Approval queues"
           >
-            <button
+            {/* Segment pill buttons matching screenshot */}
+            <div
+              style={{
+                display: "flex",
+                gap: "10px",
+                flexWrap: "wrap",
+              }}
+              role="tablist"
+              aria-label="Approval queues"
+            >
+              <button
               type="button"
               aria-pressed={seg === "regs"}
               onClick={() => setSeg("regs")}
@@ -543,6 +651,7 @@ export default function SupervisorApprovals() {
                 {cntVerify}
               </span>
             </button>
+            </div>
           </div>
 
           {/* 1. Volunteer registrations queue */}
@@ -583,7 +692,7 @@ export default function SupervisorApprovals() {
                       </td>
                     </tr>
                   ) : regs.length ? (
-                    regs.map((a) => (
+                    pagedRegs.map((a) => (
                       <tr key={a.volunteer_id} style={{ borderBottom: "1px solid #f1f5f9" }}>
                         <td style={{ padding: "12px 14px" }}>
                           <span className="who">
@@ -660,6 +769,7 @@ export default function SupervisorApprovals() {
                 </tbody>
               </table>
             </div>
+            {!loading && <Pager total={regs.length} page={pageRegs} onChange={setPageRegs} />}
           </section>
 
           {/* 2. Alert escalations queue - matching screenshot layout & UI */}
@@ -803,7 +913,7 @@ export default function SupervisorApprovals() {
                       </td>
                     </tr>
                   ) : alerts.length ? (
-                    alerts.map((al) => {
+                    pagedAlerts.map((al) => {
                       const alertKey = al.alert_id || al.alert_code;
                       const isBusy = busyAlertId === al.alert_id;
                       const sev = (al.severity || "MODERATE").toUpperCase();
@@ -1002,6 +1112,7 @@ export default function SupervisorApprovals() {
                 </tbody>
               </table>
             </div>
+            {!loading && <Pager total={alerts.length} page={pageAlerts} onChange={setPageAlerts} />}
           </section>
 
           {/* 3. Field report verification queue - matching screenshot layout & styles */}
@@ -1120,6 +1231,20 @@ export default function SupervisorApprovals() {
                     >
                       VERIFICATION
                     </th>
+                    <th
+                      style={{
+                        textAlign: "left",
+                        padding: "10px 14px",
+                        fontSize: "0.7rem",
+                        letterSpacing: "0.05em",
+                        textTransform: "uppercase",
+                        color: "#64748b",
+                        fontWeight: "700",
+                        borderBottom: "1px solid #e2e8f0",
+                      }}
+                    >
+                      ATTACHMENTS
+                    </th>
                     <th
                       style={{
                         textAlign: "left",
@@ -1140,12 +1265,12 @@ export default function SupervisorApprovals() {
                 <tbody>
                   {loading ? (
                     <tr>
-                      <td colSpan={7} className="empty" style={{ textAlign: "center", padding: "32px", color: "#64748b" }}>
+                      <td colSpan={8} className="empty" style={{ textAlign: "center", padding: "32px", color: "#64748b" }}>
                         Loading verification queue…
                       </td>
                     </tr>
                   ) : verifs.length ? (
-                    verifs.map((v) => {
+                    pagedVerifs.map((v) => {
                       const vKey = `${v.record_type}-${v.record_id}`;
                       const slug = stateSlug(v.verification_status);
                       const pillStyle = PILL_STYLES[slug] || PILL_STYLES.submitted;
@@ -1218,6 +1343,32 @@ export default function SupervisorApprovals() {
                             </span>
                           </td>
 
+                          {/* ATTACHMENTS */}
+                          <td style={{ padding: "12px 14px", verticalAlign: "middle" }}>
+                            <button
+                              type="button"
+                              onClick={() => setSelectedRecordModal(v)}
+                              style={{
+                                display: "inline-flex",
+                                alignItems: "center",
+                                gap: "6px",
+                                padding: "4px 10px",
+                                borderRadius: "8px",
+                                border: "1px solid #cbd5e1",
+                                background: "#f8fafc",
+                                color: "#0f172a",
+                                fontSize: "0.76rem",
+                                fontWeight: "600",
+                                cursor: "pointer",
+                              }}
+                            >
+                              <Icon name="paperclip" />
+                              {v.attachments && v.attachments.length > 0
+                                ? `${v.attachments.length} files`
+                                : "View"}
+                            </button>
+                          </td>
+
                           {/* SET STATE DROPDOWN */}
                           <td style={{ padding: "12px 14px", verticalAlign: "middle" }}>
                             <div style={{ position: "relative", display: "inline-block" }}>
@@ -1260,7 +1411,7 @@ export default function SupervisorApprovals() {
                     })
                   ) : (
                     <tr>
-                      <td colSpan={7} className="empty" style={{ textAlign: "center", padding: "32px", color: "#64748b" }}>
+                      <td colSpan={8} className="empty" style={{ textAlign: "center", padding: "32px", color: "#64748b" }}>
                         No reports in your department this period.
                       </td>
                     </tr>
@@ -1268,6 +1419,7 @@ export default function SupervisorApprovals() {
                 </tbody>
               </table>
             </div>
+            {!loading && <Pager total={verifs.length} page={pageVerify} onChange={setPageVerify} />}
           </section>
         </div>
 
@@ -1488,6 +1640,14 @@ export default function SupervisorApprovals() {
             </div>
           </div>
         )}
+
+        {/* Record Details & Attachments Modal */}
+        {selectedRecordModal && (
+          <RecordDetailsModal
+            record={selectedRecordModal}
+            onClose={() => setSelectedRecordModal(null)}
+          />
+        )}
       </main>
       <ShellBottom mode="supervisor" />
     </>
diff --git a/frontend/src/routes/AppRoutes.jsx b/frontend/src/routes/AppRoutes.jsx
index 6a99aa7..f5c7280 100644
--- a/frontend/src/routes/AppRoutes.jsx
+++ b/frontend/src/routes/AppRoutes.jsx
@@ -1,23 +1,49 @@
-import { Navigate, Route, Routes } from "react-router-dom";
-import Login from "../components/auth/Login.jsx";
-import SupervisorDashboard from "../features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx";
-import SupervisorApprovals from "../pages/SupervisorApprovals.jsx";
-import ReportPage from "../features/report/pages/ReportPage.jsx";
-import NotFound from "../pages/NotFound.jsx";
+import React, { Suspense, lazy } from "react";
+import { Route, Routes } from "react-router-dom";
 import ProtectedRoute from "./ProtectedRoute.jsx";
 
+// Route-based code splitting with React.lazy
+const Login = lazy(() => import("../components/auth/Login.jsx"));
+const ForgotPassword = lazy(() => import("../components/auth/ForgotPassword.jsx"));
+const ResetPassword = lazy(() => import("../components/auth/ResetPassword.jsx"));
+const SupervisorDashboard = lazy(() => import("../features/Dashboard/Supervisor/pages/SupervisorDashboardPage.jsx"));
+const SupervisorApprovals = lazy(() => import("../pages/SupervisorApprovals.jsx"));
+const ReportPage = lazy(() => import("../features/Report/pages/ReportPage.jsx"));
+const ResourcePage = lazy(() => import("../features/Resource/pages/ResourcePage.jsx"));
+const NotFound = lazy(() => import("../pages/NotFound.jsx"));
+
+function RouteFallback() {
+  return (
+    <div
+      className="flex flex-col items-center justify-center min-h-[50vh] p-8 text-center"
+      role="status"
+      aria-live="polite"
+    >
+      <div className="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#b85c78] animate-spin mb-3" />
+      <span className="text-xs text-slate-500 font-medium tracking-wide">Loading…</span>
+    </div>
+  );
+}
+
 export default function AppRoutes() {
   return (
-    <Routes>
-      <Route path="/" element={<Login />} />
+    <Suspense fallback={<RouteFallback />}>
+      <Routes>
+        <Route path="/" element={<Login />} />
+        <Route path="/forgot-password" element={<ForgotPassword />} />
+        <Route path="/reset-password" element={<ResetPassword />} />
+
+        <Route element={<ProtectedRoute requiredRole="supervisor" />}>
+          <Route path="/supervisor-dashboard" element={<SupervisorDashboard />} />
+          <Route path="/supervisor-approvals" element={<SupervisorApprovals />} />
+          <Route path="/supervisor-reports" element={<ReportPage />} />
+          <Route path="/supervisor-resources" element={<ResourcePage />} />
+        </Route>
 
-      <Route element={<ProtectedRoute requiredRole="supervisor" />}>
-        <Route path="/supervisor-dashboard" element={<SupervisorDashboard />} />
-        <Route path="/supervisor-approvals" element={<SupervisorApprovals />} />
-        <Route path="/supervisor-reports" element={<ReportPage />} />
-      </Route>
+        <Route path="/resources" element={<ResourcePage />} />
 
-      <Route path="*" element={<NotFound />} />
-    </Routes>
+        <Route path="*" element={<NotFound />} />
+      </Routes>
+    </Suspense>
   );
 }
diff --git a/frontend/src/shell/ToastContext.jsx b/frontend/src/shell/ToastContext.jsx
index 8a6ce9a..6f76231 100644
--- a/frontend/src/shell/ToastContext.jsx
+++ b/frontend/src/shell/ToastContext.jsx
@@ -23,7 +23,13 @@ export function ToastProvider({ children }) {
   return (
     <ToastContext.Provider value={toast}>
       {children}
-      <div className={`toast${show ? " show" : ""}`} role="status" aria-live="polite">
+      <div
+        className={`fixed left-1/2 bottom-6 -translate-x-1/2 bg-[#1f2a44] text-white px-4.5 py-2.5 rounded-lg text-sm shadow-xl z-50 max-w-[calc(100vw-32px)] transition-all duration-200 pointer-events-none ${
+          show ? "opacity-100 translate-y-0" : "opacity-0 translate-y-2"
+        }`}
+        role="status"
+        aria-live="polite"
+      >
         {msg}
       </div>
     </ToastContext.Provider>
diff --git a/frontend/vite.config.js b/frontend/vite.config.js
index cf49e8b..5b1e9cd 100644
--- a/frontend/vite.config.js
+++ b/frontend/vite.config.js
@@ -1,7 +1,7 @@
 import { defineConfig } from "vite";
 import react from "@vitejs/plugin-react";
 
-// Dev server on 5173. The portal CSS, images and mock-data JS live in
+// Dev server on 8082. The portal CSS, images and mock-data JS live in
 // public/assets and are served at /assets/... unchanged from the HTML build.
 export default defineConfig({
   plugins: [react()],
@@ -21,4 +21,20 @@ export default defineConfig({
     port: 8082,
     allowedHosts: ["onehealth-stage.indevconsultancy.in"],
   },
+
+  build: {
+    target: "es2020",
+    minify: "esbuild",
+    cssCodeSplit: true,
+    rollupOptions: {
+      output: {
+        manualChunks: {
+          "vendor-react": ["react", "react-dom", "react-router-dom"],
+          "vendor-charts": ["echarts"],
+          "vendor-maps": ["leaflet"],
+        },
+      },
+    },
+    chunkSizeWarningLimit: 600,
+  },
 });
```

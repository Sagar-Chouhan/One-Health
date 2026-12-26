"""Existing startup database compatibility checks."""
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy import text
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Self-healing startup checks: ensures tables/views/columns expected by the API exist."""
    from app.database.session import engine
    try:
        with engine.begin() as conn:
            # 1. Ensure department_name exists in volunteer_registration
            conn.execute(text("""
                DO $$
                BEGIN
                    IF EXISTS (
                        SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'volunteer_registration'
                    ) AND NOT EXISTS (
                        SELECT 1 FROM information_schema.columns 
                        WHERE table_schema = 'public' AND table_name = 'volunteer_registration' AND column_name = 'department_name'
                    ) THEN
                        ALTER TABLE public.volunteer_registration ADD COLUMN department_name VARCHAR(150);
                        
                        IF EXISTS (
                            SELECT 1 FROM information_schema.columns 
                            WHERE table_schema = 'public' AND table_name = 'volunteer_registration' AND column_name = 'cohv_type'
                        ) THEN
                            UPDATE public.volunteer_registration SET department_name = cohv_type::text WHERE department_name IS NULL;
                        ELSIF EXISTS (
                            SELECT 1 FROM information_schema.columns 
                            WHERE table_schema = 'public' AND table_name = 'volunteer_registration' AND column_name = 'department_id'
                        ) THEN
                            UPDATE public.volunteer_registration v
                            SET department_name = dm.department_name
                            FROM public.department_master dm
                            WHERE v.department_id = dm.department_id AND v.department_name IS NULL;
                        END IF;
                    END IF;
                END $$;
            """))

            # 1b. Ensure cohv_supervisor has department_id column
            conn.execute(text("""
                DO $$
                BEGIN
                    IF EXISTS (
                        SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'cohv_supervisor'
                    ) THEN
                        IF NOT EXISTS (
                            SELECT 1 FROM information_schema.columns 
                            WHERE table_schema = 'public' AND table_name = 'cohv_supervisor' AND column_name = 'department_id'
                        ) THEN
                            ALTER TABLE public.cohv_supervisor ADD COLUMN department_id SMALLINT REFERENCES public.department_master (department_id);
                        END IF;

                        UPDATE public.cohv_supervisor SET department_id = 1, department_name = 'Public Health Department' WHERE (department_name ILIKE '%Public Health%' OR department_name = '1') AND department_id IS NULL;
                        UPDATE public.cohv_supervisor SET department_id = 2, department_name = 'Animal Husbandry Department' WHERE (department_name ILIKE '%Animal%' OR department_name = '2') AND department_id IS NULL;
                        UPDATE public.cohv_supervisor SET department_id = 3, department_name = 'Wildlife Department' WHERE (department_name ILIKE '%Wildlife%' OR department_name = '3') AND department_id IS NULL;
                        UPDATE public.cohv_supervisor SET department_id = 4, department_name = 'Environment Department' WHERE (department_name ILIKE '%Environment%' OR department_name = '4') AND department_id IS NULL;
                        UPDATE public.cohv_supervisor SET department_id = 5, department_name = 'Rural Department' WHERE (department_name ILIKE '%Rural%' OR department_name = '5') AND department_id IS NULL;
                        UPDATE public.cohv_supervisor SET department_id = 6, department_name = 'Urban Department' WHERE (department_name ILIKE '%Urban%' OR department_name = '6') AND department_id IS NULL;
                    END IF;
                END $$;
            """))

            # 2. Ensure profession_master view exists if only Designation_master exists
            conn.execute(text("""
                DO $$
                BEGIN
                    IF NOT EXISTS (
                        SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'profession_master'
                    ) AND NOT EXISTS (
                        SELECT 1 FROM information_schema.views WHERE table_schema = 'public' AND table_name = 'profession_master'
                    ) AND EXISTS (
                        SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'Designation_master'
                    ) THEN
                        CREATE OR REPLACE VIEW public.profession_master AS SELECT * FROM public."Designation_master";
                    END IF;
                END $$;
            """))

            # 3. Ensure sector_master has 'human' and migrate from legacy 'public' if needed
            conn.execute(text("""
                DO $$
                BEGIN
                    IF EXISTS (
                        SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'sector_master'
                    ) THEN
                        IF EXISTS (SELECT 1 FROM public.sector_master WHERE sector_code = 'public') 
                           AND NOT EXISTS (SELECT 1 FROM public.sector_master WHERE sector_code = 'human') THEN
                            INSERT INTO public.sector_master (
                                sector_code, sector_name, section_code, population_label,
                                accent_color, sort_order
                            )
                            SELECT
                                'human', 'Public Health', section_code, population_label,
                                accent_color, sort_order
                            FROM public.sector_master
                            WHERE sector_code = 'public';

                            UPDATE public.population_type_master
                               SET sector_code = 'human'
                             WHERE sector_code = 'public';

                            DELETE FROM public.sector_master
                             WHERE sector_code = 'public';
                        END IF;

                        INSERT INTO public.sector_master (sector_code, sector_name, section_code, population_label, accent_color, sort_order)
                        VALUES 
                            ('human',       'Human Health',  'C1', 'Human Population',     '#5B8BB8', 1),
                            ('animal',      'Animal Health', 'C2', 'Animal Population', '#8B7EC4', 2),
                            ('wildlife',    'Wildlife',      'C3', 'Wildlife Population',  '#7FA88C', 3),
                            ('environment', 'Environmental', 'C4', 'Environment Population',   '#D18F6F', 4)
                        ON CONFLICT (sector_code) DO NOTHING;
                    END IF;
                END $$;
            """))

            # 4. Ensure population_subcategory_master table exists
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS public.population_subcategory_master (
                    subcategory_id SMALLINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
                    population_type_id SMALLINT NOT NULL REFERENCES public.population_type_master (population_type_id),
                    subcategory_name VARCHAR(100) NOT NULL,
                    is_other BOOLEAN NOT NULL DEFAULT FALSE,
                    sort_order SMALLINT NOT NULL DEFAULT 0,
                    is_active BOOLEAN NOT NULL DEFAULT TRUE,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
                CREATE INDEX IF NOT EXISTS ix_population_subcategory_type ON public.population_subcategory_master (population_type_id);
            """))

            # 4b. Ensure event_report has subcategory_id column
            conn.execute(text("""
                DO $$
                BEGIN
                    IF EXISTS (
                        SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'event_report'
                    ) AND NOT EXISTS (
                        SELECT 1 FROM information_schema.columns 
                        WHERE table_schema = 'public' AND table_name = 'event_report' AND column_name = 'subcategory_id'
                    ) THEN
                        ALTER TABLE public.event_report ADD COLUMN subcategory_id INTEGER REFERENCES public.population_subcategory_master (subcategory_id);
                    END IF;
                END $$;
            """))

            # 5. Ensure referral_facility_master and referral support HUMAN, ANIMAL, ENVIRONMENT, FOREST
            conn.execute(text("""
                DO $$
                DECLARE renamed_facilities jsonb := '[]'::jsonb;
                BEGIN
                    -- Alter referral_facility_master.referral_stream to VARCHAR(20) and update check constraint
                    IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'referral_facility_master') THEN
                        ALTER TABLE public.referral_facility_master ALTER COLUMN referral_stream TYPE VARCHAR(20);
                        
                        ALTER TABLE public.referral_facility_master DROP CONSTRAINT IF EXISTS referral_facility_master_referral_stream_check;
                        ALTER TABLE public.referral_facility_master ADD CONSTRAINT referral_facility_master_referral_stream_check 
                            CHECK (referral_stream IN ('HUMAN', 'ANIMAL', 'ENVIRONMENT', 'FOREST'));

                        IF to_regclass('public.master_original_label') IS NOT NULL THEN
                            SELECT COALESCE(jsonb_agg(facility), '[]'::jsonb)
                            INTO renamed_facilities
                            FROM (
                                SELECT jsonb_build_array(COALESCE(old_stream.label, f.referral_stream),
                                    COALESCE(old_name.label, f.referral_facility_name)) AS facility
                                FROM public.referral_facility_master f
                                LEFT JOIN public.master_original_label old_name
                                  ON old_name.table_name = 'referral_facility_master'
                                 AND old_name.record_key = f.referral_facility_id::text
                                 AND old_name.field = 'referral_facility_name'
                                LEFT JOIN public.master_original_label old_stream
                                  ON old_stream.table_name = 'referral_facility_master'
                                 AND old_stream.record_key = f.referral_facility_id::text
                                 AND old_stream.field = 'referral_stream'
                                WHERE old_name.label IS NOT NULL OR old_stream.label IS NOT NULL
                                UNION
                                SELECT jsonb_build_array(COALESCE(old_stream.label, audit.old_values->>'referral_stream'),
                                    COALESCE(old_name.label, audit.old_values->>'referral_facility_name'))
                                FROM public.master_data_audit audit
                                LEFT JOIN public.master_original_label old_name
                                  ON old_name.table_name = audit.table_name AND old_name.record_key = audit.record_key
                                 AND old_name.field = 'referral_facility_name'
                                LEFT JOIN public.master_original_label old_stream
                                  ON old_stream.table_name = audit.table_name AND old_stream.record_key = audit.record_key
                                 AND old_stream.field = 'referral_stream'
                                WHERE audit.table_name = 'referral_facility_master' AND audit.new_values = '{}'::jsonb
                            ) AS changed_facilities;
                        END IF;

                        -- Preserve changes made to the original facility defaults.
                        INSERT INTO public.referral_facility_master (referral_stream, referral_facility_name, is_other, sort_order)
                        SELECT seed.stream, seed.label, seed.is_other, seed.sort_order
                        FROM (VALUES
                            ('ENVIRONMENT', 'Sub-Centre / HWC', FALSE, 1),
                            ('ENVIRONMENT', 'PHC', FALSE, 2),
                            ('ENVIRONMENT', 'CHC', FALSE, 3),
                            ('ENVIRONMENT', 'District Hospital', FALSE, 4),
                            ('ENVIRONMENT', 'Medical College / Tertiary Facility', FALSE, 5),
                            ('ENVIRONMENT', 'Mobile Health Unit', FALSE, 6),
                            ('ENVIRONMENT', 'Emergency Referral', FALSE, 7),
                            ('ENVIRONMENT', 'Veterinary Dispensary', FALSE, 8),
                            ('ENVIRONMENT', 'Veterinary Hospital', FALSE, 9),
                            ('ENVIRONMENT', 'Veterinary Polyclinic', FALSE, 10),
                            ('ENVIRONMENT', 'Other', TRUE, 99),
                            ('FOREST', 'Veterinary Dispensary', FALSE, 1),
                            ('FOREST', 'Veterinary Hospital', FALSE, 2),
                            ('FOREST', 'Veterinary Polyclinic', FALSE, 3),
                            ('FOREST', 'Other', TRUE, 99)
                        ) AS seed(stream, label, is_other, sort_order)
                        WHERE NOT renamed_facilities @> jsonb_build_array(jsonb_build_array(seed.stream, seed.label))
                        ON CONFLICT (referral_stream, referral_facility_name) DO NOTHING;
                    END IF;

                    -- Alter referral.referral_stream to VARCHAR(20) and update check constraint
                    IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'referral') THEN
                        ALTER TABLE public.referral ALTER COLUMN referral_stream TYPE VARCHAR(20);
                        
                        ALTER TABLE public.referral DROP CONSTRAINT IF EXISTS referral_referral_stream_check;
                        ALTER TABLE public.referral ADD CONSTRAINT referral_referral_stream_check 
                            CHECK (referral_stream IN ('HUMAN', 'ANIMAL', 'ENVIRONMENT', 'FOREST'));
                    END IF;
                END $$;
            """))

            # 6. Ensure alert escalation routing supports STATE_AUTHORITY and target metadata
            conn.execute(text("""
                DO $$
                BEGIN
                    IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'alert') THEN
                        ALTER TABLE public.alert DROP CONSTRAINT IF EXISTS alert_current_stage_check;
                        ALTER TABLE public.alert ADD CONSTRAINT alert_current_stage_check
                            CHECK (current_stage::text = ANY (ARRAY[
                                'COHV'::text, 'SUPERVISOR'::text, 'DEPARTMENT'::text,
                                'DISTRICT_AUTHORITY'::text, 'STATE_AUTHORITY'::text,
                                'RESPONSE'::text, 'FOLLOW_UP'::text, 'CLOSURE'::text
                            ]));
                    END IF;

                    IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'alert_escalation_log') THEN
                        ALTER TABLE public.alert_escalation_log DROP CONSTRAINT IF EXISTS alert_escalation_log_stage_check;
                        ALTER TABLE public.alert_escalation_log ADD CONSTRAINT alert_escalation_log_stage_check
                            CHECK (stage::text = ANY (ARRAY[
                                'COHV'::text, 'SUPERVISOR'::text, 'DEPARTMENT'::text,
                                'DISTRICT_AUTHORITY'::text, 'STATE_AUTHORITY'::text,
                                'RESPONSE'::text, 'FOLLOW_UP'::text, 'CLOSURE'::text
                            ]));

                        ALTER TABLE public.alert_escalation_log
                            ADD COLUMN IF NOT EXISTS escalation_type VARCHAR(30),
                            ADD COLUMN IF NOT EXISTS from_supervisor_id INTEGER REFERENCES public.cohv_supervisor (supervisor_id),
                            ADD COLUMN IF NOT EXISTS target_admin_id INTEGER REFERENCES public.master_admin_account (admin_id),
                            ADD COLUMN IF NOT EXISTS seen_at TIMESTAMPTZ;

                        CREATE INDEX IF NOT EXISTS ix_alert_escalation_unseen_sup
                            ON public.alert_escalation_log (supervisor_id)
                            WHERE supervisor_id IS NOT NULL AND seen_at IS NULL;

                        ALTER TABLE public.alert_escalation_log DROP CONSTRAINT IF EXISTS alert_escalation_log_type_check;
                        ALTER TABLE public.alert_escalation_log ADD CONSTRAINT alert_escalation_log_type_check
                            CHECK (escalation_type IS NULL OR escalation_type IN ('INTER_DEPARTMENT', 'DISTRICT_NODAL', 'STATE_NODAL'));

                        CREATE INDEX IF NOT EXISTS ix_alert_escalation_target_sup
                            ON public.alert_escalation_log (supervisor_id, action_at DESC)
                            WHERE supervisor_id IS NOT NULL;
                        CREATE INDEX IF NOT EXISTS ix_alert_escalation_target_admin
                            ON public.alert_escalation_log (target_admin_id, action_at DESC)
                            WHERE target_admin_id IS NOT NULL;
                        CREATE INDEX IF NOT EXISTS ix_alert_escalation_dept
                            ON public.alert_escalation_log (department_id, action_at DESC)
                            WHERE department_id IS NOT NULL;
                    END IF;

                    IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'record_verification_log') THEN
                        ALTER TABLE public.record_verification_log
                            ADD COLUMN IF NOT EXISTS escalation_type VARCHAR(30),
                            ADD COLUMN IF NOT EXISTS target_supervisor_id INTEGER REFERENCES public.cohv_supervisor (supervisor_id),
                            ADD COLUMN IF NOT EXISTS target_department_id SMALLINT REFERENCES public.department_master (department_id),
                            ADD COLUMN IF NOT EXISTS target_admin_id INTEGER REFERENCES public.master_admin_account (admin_id),
                            ADD COLUMN IF NOT EXISTS seen_at TIMESTAMPTZ;

                        ALTER TABLE public.record_verification_log DROP CONSTRAINT IF EXISTS record_verification_log_esc_type_check;
                        ALTER TABLE public.record_verification_log ADD CONSTRAINT record_verification_log_esc_type_check
                            CHECK (escalation_type IS NULL OR escalation_type IN ('INTER_DEPARTMENT', 'DISTRICT_NODAL', 'STATE_NODAL'));

                        CREATE INDEX IF NOT EXISTS ix_verification_log_target_sup
                            ON public.record_verification_log (target_supervisor_id, changed_at DESC)
                            WHERE target_supervisor_id IS NOT NULL;
                        CREATE INDEX IF NOT EXISTS ix_verification_log_target_admin
                            ON public.record_verification_log (target_admin_id, changed_at DESC)
                            WHERE target_admin_id IS NOT NULL;
                        CREATE INDEX IF NOT EXISTS ix_verification_log_unseen_sup
                            ON public.record_verification_log (target_supervisor_id)
                            WHERE target_supervisor_id IS NOT NULL AND seen_at IS NULL;
                    END IF;
                END $$;
            """))
    except Exception as exc:
        logger.warning("Could not execute db compatibility startup checks: %s", exc)
    
    yield

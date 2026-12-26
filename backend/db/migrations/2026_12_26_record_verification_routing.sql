-- Migration: Enable inter-department (same state/district), District Nodal, and State Nodal
-- escalation routing and read tracking on public.record_verification_log.
BEGIN;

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

COMMIT;

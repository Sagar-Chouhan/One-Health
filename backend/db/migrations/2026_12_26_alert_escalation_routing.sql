-- Migration: Enable inter-department (same state/district), District Nodal, and State Nodal alert escalations.
-- Reuses public.alert_escalation_log and expands stage constraints to include STATE_AUTHORITY.
BEGIN;

ALTER TABLE public.alert DROP CONSTRAINT IF EXISTS alert_current_stage_check;
ALTER TABLE public.alert ADD CONSTRAINT alert_current_stage_check
    CHECK (current_stage::text = ANY (ARRAY[
        'COHV'::text,
        'SUPERVISOR'::text,
        'DEPARTMENT'::text,
        'DISTRICT_AUTHORITY'::text,
        'STATE_AUTHORITY'::text,
        'RESPONSE'::text,
        'FOLLOW_UP'::text,
        'CLOSURE'::text
    ]));

ALTER TABLE public.alert_escalation_log DROP CONSTRAINT IF EXISTS alert_escalation_log_stage_check;
ALTER TABLE public.alert_escalation_log ADD CONSTRAINT alert_escalation_log_stage_check
    CHECK (stage::text = ANY (ARRAY[
        'COHV'::text,
        'SUPERVISOR'::text,
        'DEPARTMENT'::text,
        'DISTRICT_AUTHORITY'::text,
        'STATE_AUTHORITY'::text,
        'RESPONSE'::text,
        'FOLLOW_UP'::text,
        'CLOSURE'::text
    ]));

ALTER TABLE public.alert_escalation_log
    ADD COLUMN IF NOT EXISTS escalation_type VARCHAR(30),
    ADD COLUMN IF NOT EXISTS from_supervisor_id INTEGER REFERENCES public.cohv_supervisor (supervisor_id),
    ADD COLUMN IF NOT EXISTS target_admin_id INTEGER REFERENCES public.master_admin_account (admin_id);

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

COMMIT;

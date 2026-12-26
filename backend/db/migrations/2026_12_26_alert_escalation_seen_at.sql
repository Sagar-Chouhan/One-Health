-- Migration: Track when a receiving supervisor has viewed escalated alerts.
BEGIN;

ALTER TABLE public.alert_escalation_log
    ADD COLUMN IF NOT EXISTS seen_at TIMESTAMPTZ;

CREATE INDEX IF NOT EXISTS ix_alert_escalation_unseen_sup
    ON public.alert_escalation_log (supervisor_id)
    WHERE supervisor_id IS NOT NULL AND seen_at IS NULL;

COMMIT;

-- Add 'EDITED' to awareness_activity verification_status check constraint
ALTER TABLE public.awareness_activity 
    DROP CONSTRAINT IF EXISTS awareness_activity_verification_status_check;

ALTER TABLE public.awareness_activity 
    ADD CONSTRAINT awareness_activity_verification_status_check 
    CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED', 'EDITED'));


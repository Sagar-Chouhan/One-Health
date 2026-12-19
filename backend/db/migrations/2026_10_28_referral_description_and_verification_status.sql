-- Add description to referral if it does not already exist
ALTER TABLE public.referral ADD COLUMN IF NOT EXISTS description TEXT DEFAULT NULL;

-- Add 'EDITED' to referral verification_status check constraint
ALTER TABLE public.referral DROP CONSTRAINT IF EXISTS referral_verification_status_check;

ALTER TABLE public.referral ADD CONSTRAINT referral_verification_status_check
    CHECK (verification_status IN ('SUBMITTED', 'UNDER_REVIEW', 'VERIFIED', 'RETURNED', 'ESCALATED', 'CLOSED', 'EDITED'));


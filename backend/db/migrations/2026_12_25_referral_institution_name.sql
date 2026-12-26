ALTER TABLE public.referral
    ADD COLUMN IF NOT EXISTS referral_institution_name TEXT;

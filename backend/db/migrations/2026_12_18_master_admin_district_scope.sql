-- District nodal users share master_admin_account; geography comes from the account.
-- Existing Super Admin accounts retain NULL district scope.
BEGIN;

ALTER TABLE public.master_admin_account
    ADD COLUMN IF NOT EXISTS district_lgd_code integer,
    ADD COLUMN IF NOT EXISTS updated_at timestamptz NOT NULL DEFAULT clock_timestamp();

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'fk_master_admin_account_district'
          AND conrelid = 'public.master_admin_account'::regclass
    ) THEN
        ALTER TABLE public.master_admin_account
            ADD CONSTRAINT fk_master_admin_account_district
            FOREIGN KEY (district_lgd_code)
            REFERENCES public.district_master (district_lgd_code)
            ON DELETE RESTRICT;
    END IF;
END $$;

-- Uses the versioning function installed by app.master_module.
CREATE OR REPLACE TRIGGER trg_master_admin_account_updated_at
BEFORE UPDATE ON public.master_admin_account
FOR EACH ROW EXECUTE FUNCTION public.bump_master_updated_at();

COMMIT;

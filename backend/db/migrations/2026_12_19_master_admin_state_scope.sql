-- State nodal users share master_admin_account; geography comes from the account.
BEGIN;

ALTER TABLE public.master_admin_account
    ADD COLUMN IF NOT EXISTS state_lgd_code integer;

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'fk_master_admin_account_state'
          AND conrelid = 'public.master_admin_account'::regclass
    ) THEN
        ALTER TABLE public.master_admin_account
            ADD CONSTRAINT fk_master_admin_account_state
            FOREIGN KEY (state_lgd_code)
            REFERENCES public.state_master (state_lgd_code)
            ON DELETE RESTRICT;
    END IF;
END $$;

COMMIT;

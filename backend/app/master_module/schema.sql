CREATE TABLE IF NOT EXISTS public.master_admin_account (
    admin_id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    email varchar(254) NOT NULL UNIQUE CHECK (email = lower(btrim(email))),
    account_name varchar(150) NOT NULL CHECK (length(btrim(account_name)) > 0),
    password_hash text NOT NULL,
    role_id smallint NOT NULL REFERENCES public.role_master (role_id) ON DELETE RESTRICT,
    state_lgd_code integer CONSTRAINT fk_master_admin_account_state
        REFERENCES public.state_master (state_lgd_code) ON DELETE RESTRICT,
    district_lgd_code integer CONSTRAINT fk_master_admin_account_district
        REFERENCES public.district_master (district_lgd_code) ON DELETE RESTRICT,
    is_active boolean NOT NULL DEFAULT true,
    failed_attempts smallint NOT NULL DEFAULT 0,
    retry_after timestamptz,
    updated_at timestamptz NOT NULL DEFAULT clock_timestamp()
);

ALTER TABLE public.master_admin_account
    ADD COLUMN IF NOT EXISTS state_lgd_code integer CONSTRAINT fk_master_admin_account_state
        REFERENCES public.state_master (state_lgd_code) ON DELETE RESTRICT,
    ADD COLUMN IF NOT EXISTS district_lgd_code integer CONSTRAINT fk_master_admin_account_district
        REFERENCES public.district_master (district_lgd_code) ON DELETE RESTRICT,
    ADD COLUMN IF NOT EXISTS updated_at timestamptz NOT NULL DEFAULT clock_timestamp();

CREATE TABLE IF NOT EXISTS public.master_admin_session (
    token_hash char(64) PRIMARY KEY,
    admin_id integer NOT NULL REFERENCES public.master_admin_account (admin_id) ON DELETE RESTRICT,
    expires_at timestamptz NOT NULL,
    revoked_at timestamptz
);

CREATE TABLE IF NOT EXISTS public.master_data_audit (
    audit_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    table_name text NOT NULL,
    record_key text NOT NULL,
    old_values jsonb NOT NULL,
    new_values jsonb NOT NULL,
    updated_by integer NOT NULL REFERENCES public.master_admin_account (admin_id) ON DELETE RESTRICT,
    updated_at timestamptz NOT NULL DEFAULT clock_timestamp()
);

ALTER TABLE public.master_data_audit
    ADD COLUMN IF NOT EXISTS operation text NOT NULL DEFAULT 'UPDATE'
    CHECK (operation IN ('CREATE', 'UPDATE', 'DELETE'));

CREATE INDEX IF NOT EXISTS master_data_audit_record_idx
    ON public.master_data_audit (table_name, record_key, audit_id);

CREATE OR REPLACE FUNCTION public.bump_master_updated_at()
RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    NEW.updated_at := GREATEST(clock_timestamp(), OLD.updated_at + INTERVAL '1 microsecond');
    RETURN NEW;
END;
$$;

CREATE OR REPLACE VIEW public.master_original_label AS
SELECT DISTINCT ON (audit.table_name, audit.record_key, entry.key)
       audit.table_name, audit.record_key, entry.key AS field, entry.value AS label
FROM public.master_data_audit audit
CROSS JOIN LATERAL jsonb_each_text(audit.old_values) AS entry
WHERE audit.operation = 'UPDATE'
  AND NOT EXISTS (
      SELECT 1 FROM public.master_data_audit newer
      WHERE newer.table_name = audit.table_name AND newer.record_key = audit.record_key
        AND newer.operation = 'CREATE' AND newer.audit_id > audit.audit_id
  )
ORDER BY audit.table_name, audit.record_key, entry.key, audit.audit_id;

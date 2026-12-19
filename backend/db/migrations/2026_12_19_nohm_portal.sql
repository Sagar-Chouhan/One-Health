-- NOHM uses the existing administrator accounts and revocable sessions.
-- Create its national oversight role; credentials are managed by Super Admin.
BEGIN;

INSERT INTO public.role_master (role_code, role_name)
VALUES ('NOHM_ADMIN', 'NOHM / NCDC Administrator')
ON CONFLICT (role_code) DO NOTHING;

COMMIT;

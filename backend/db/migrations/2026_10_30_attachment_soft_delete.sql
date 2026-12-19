-- Migration: Add soft delete columns to public.attachment
ALTER TABLE public.attachment ADD COLUMN IF NOT EXISTS is_deleted BOOLEAN NOT NULL DEFAULT FALSE;
ALTER TABLE public.attachment ADD COLUMN IF NOT EXISTS deleted_at TIMESTAMPTZ NULL;

CREATE INDEX IF NOT EXISTS ix_attachment_entity_active ON public.attachment (entity_type, entity_id) WHERE is_deleted = FALSE;
CREATE INDEX IF NOT EXISTS ix_attachment_is_deleted ON public.attachment (is_deleted);


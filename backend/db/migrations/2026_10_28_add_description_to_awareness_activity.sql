-- Add description column to awareness_activity table
ALTER TABLE public.awareness_activity 
    ADD COLUMN IF NOT EXISTS description TEXT DEFAULT NULL;


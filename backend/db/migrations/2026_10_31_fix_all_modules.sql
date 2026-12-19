-- Migration: Add missing columns for OneHealth modules
-- 1. Sample Support: Add section column
ALTER TABLE public.sample_support ADD COLUMN IF NOT EXISTS section VARCHAR(100) DEFAULT NULL;
ALTER TABLE public.sample_type_master ADD COLUMN IF NOT EXISTS section VARCHAR(100) DEFAULT NULL;

-- 2. Capacity Building: Add description column to training_imparted and training_attended
ALTER TABLE public.training_imparted ADD COLUMN IF NOT EXISTS description TEXT DEFAULT NULL;
ALTER TABLE public.training_attended ADD COLUMN IF NOT EXISTS description TEXT DEFAULT NULL;

-- 3. Success Stories: Add department array and description columns
ALTER TABLE public.success_story ADD COLUMN IF NOT EXISTS department INTEGER[] DEFAULT NULL;
ALTER TABLE public.success_story ADD COLUMN IF NOT EXISTS description TEXT DEFAULT NULL;

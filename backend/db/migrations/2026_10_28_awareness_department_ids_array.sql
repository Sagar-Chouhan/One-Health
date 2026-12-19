-- Migration: Convert awareness_activity.department_id from SMALLINT to SMALLINT[]
ALTER TABLE public.awareness_activity DROP CONSTRAINT IF EXISTS awareness_activity_department_id_fkey;

ALTER TABLE public.awareness_activity 
ALTER COLUMN department_id TYPE smallint[] 
USING CASE 
    WHEN department_id IS NULL THEN NULL 
    ELSE ARRAY[department_id] 
END;


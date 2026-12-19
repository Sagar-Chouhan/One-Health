-- Migration: Add department_id column to cohv_supervisor referencing department_master
BEGIN;

ALTER TABLE public.cohv_supervisor 
    ADD COLUMN IF NOT EXISTS department_id SMALLINT REFERENCES public.department_master (department_id);

UPDATE public.cohv_supervisor
SET department_id = 1, department_name = 'Public Health Department'
WHERE department_name ILIKE '%Public Health%' OR department_name = '1';

UPDATE public.cohv_supervisor
SET department_id = 2, department_name = 'Animal Husbandry Department'
WHERE department_name ILIKE '%Animal%' OR department_name = '2';

UPDATE public.cohv_supervisor
SET department_id = 3, department_name = 'Wildlife Department'
WHERE department_name ILIKE '%Wildlife%' OR department_name = '3';

UPDATE public.cohv_supervisor
SET department_id = 4, department_name = 'Environment Department'
WHERE department_name ILIKE '%Environment%' OR department_name = '4';

UPDATE public.cohv_supervisor
SET department_id = 5, department_name = 'Rural Department'
WHERE department_name ILIKE '%Rural%' OR department_name = '5';

UPDATE public.cohv_supervisor
SET department_id = 6, department_name = 'Urban Department'
WHERE department_name ILIKE '%Urban%' OR department_name = '6';

COMMIT;

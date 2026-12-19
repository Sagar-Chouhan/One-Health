-- Migration: Alter awareness_topic_id from SMALLINT to SMALLINT[] to support multiple topics
ALTER TABLE public.awareness_activity DROP CONSTRAINT IF EXISTS awareness_activity_awareness_topic_id_fkey;

ALTER TABLE public.awareness_activity 
ALTER COLUMN awareness_topic_id TYPE smallint[] 
USING CASE 
    WHEN awareness_topic_id IS NULL THEN '{}'::smallint[] 
    ELSE ARRAY[awareness_topic_id] 
END;

ALTER TABLE public.awareness_activity ALTER COLUMN awareness_topic_id SET DEFAULT '{}'::smallint[];


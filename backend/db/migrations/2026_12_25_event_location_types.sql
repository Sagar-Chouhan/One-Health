BEGIN;

ALTER TABLE public.event_report
    DROP CONSTRAINT IF EXISTS event_report_location_type_check,
    ALTER COLUMN location_type TYPE VARCHAR(32);

ALTER TABLE public.event_report
    ADD CONSTRAINT event_report_location_type_check CHECK (
        location_type IN ('URBAN', 'RURAL', 'FOREST', 'FOREST-FRINGE AREA', 'TRIBAL')
    );

COMMIT;

from dataclasses import dataclass

VOLUNTEER_MASTER = "volunteer_registration"
SUPERVISOR_MASTER = "cohv_supervisor"
ADMIN_MASTER = "master_admin_account"
SECRET_FIELDS = {
    VOLUNTEER_MASTER: {"pin_hash"},
    SUPERVISOR_MASTER: {"password_hash"},
    ADMIN_MASTER: {"password_hash", "failed_attempts", "retry_after"},
}


@dataclass(frozen=True)
class Master:
    label: str
    key: str
    editable: tuple[str, ...]
    filters: tuple[str, ...] = ("is_active",)
    create_fields: tuple[str, ...] = ()
    edit_only_fields: tuple[str, ...] = ()
    columns: tuple[str, ...] = ()
    column_labels: tuple[tuple[str, str], ...] = ()

    @property
    def update_fields(self) -> tuple[str, ...]:
        return (*self.editable, *self.edit_only_fields)


# Primary keys and authorization codes are set only on creation.
MASTERS = {
    "master_admin_account": Master(
        "Master Admin Account", "admin_id",
        ("account_name", "email", "role_id", "state_lgd_code", "district_lgd_code", "is_active"),
        ("role_id", "state_lgd_code", "district_lgd_code", "is_active"),
        ("password",), ("password",),
        ("admin_id", "account_name", "email", "role_id", "state_lgd_code", "district_lgd_code", "is_active"),
        column_labels=(("email", "Username / email"), ("role_id", "Role")),
    ),
    "cohv_supervisor": Master(
        "Supervisors",
        "supervisor_id",
        (
            "supervisor_name", "designation", "mobile_no", "email", "role_id",
            "department_id", "state_lgd_code", "district_lgd_code",
            "block_lgd_code", "is_active",
        ),
        ("department_id", "state_lgd_code", "district_lgd_code", "is_active"),
        ("password",),
        ("password",),
        (
            "supervisor_code", "supervisor_name", "designation",
            "mobile_no", "email", "department_name", "is_active",
        ),
    ),
    "volunteer_registration": Master(
        "Volunteers",
        "volunteer_id",
        (
            "volunteer_name", "gender", "date_of_birth", "mobile_no", "email",
            "department_id", "institution_type_id",
            "other_institution_name", "state_lgd_code", "district_lgd_code",
            "block_lgd_code", "gram_panchayat_lgd_code", "village_lgd_code",
            "date_of_joining", "education_id", "profession_id", "supervisor_id",
        ),
        ("department_id", "status"),
        ("pin",),
        ("pin", "status", "status_remarks"),
        (
            "volunteer_id", "volunteer_code", "volunteer_name", "mobile_no",
            "email", "department_name", "status",
        ),
    ),
    "state_master": Master("States", "state_lgd_code", ("state_name",), create_fields=("state_lgd_code",), edit_only_fields=("is_active",)),
    "district_master": Master(
        "Districts", "district_lgd_code", ("district_name", "division_name"),
        ("state_lgd_code", "is_active"), ("district_lgd_code", "state_lgd_code"), ("state_lgd_code", "is_active"),
    ),
    "block_master": Master(
        "Blocks", "block_lgd_code", ("block_name",),
        ("state_lgd_code", "district_lgd_code", "is_active"), ("block_lgd_code", "district_lgd_code"), ("district_lgd_code", "is_active"),
    ),
    "gram_panchayat_master": Master(
        "Gram Panchayats", "gram_panchayat_lgd_code", ("gram_panchayat_name",),
        ("state_lgd_code", "district_lgd_code", "block_lgd_code", "local_body_type", "is_active"),
        ("gram_panchayat_lgd_code", "block_lgd_code", "local_body_type"), ("block_lgd_code", "local_body_type", "is_active"),
    ),
    "village_master": Master(
        "Villages", "village_lgd_code", ("village_name",),
        ("state_lgd_code", "district_lgd_code", "block_lgd_code", "gram_panchayat_lgd_code", "village_type", "is_active"),
        ("village_lgd_code", "gram_panchayat_lgd_code", "village_type"), ("gram_panchayat_lgd_code", "village_type", "is_active"),
    ),
    "department_master": Master("Departments", "department_id", ("department_name", "sort_order"), edit_only_fields=("is_other", "is_active")),
    "role_master": Master("Roles", "role_id", ("role_name",), ("role_code", "is_active"), ("role_code",), ("is_active",)),
    "education_master": Master("Education", "education_id", ("education_name", "sort_order"), edit_only_fields=("is_active",)),
    "profession_master": Master(
        "Professions", "profession_id", ("profession_name", "sort_order"), ("department_id", "is_active"),
        ("department_id",), ("department_id", "is_active"),
    ),
    "cohv_institution_type_master": Master(
        "Institution Types", "institution_type_id", ("option_name", "field_label", "sort_order"),
        ("department_id", "is_active"), ("department_id",), ("department_id", "is_other", "is_active"),
    ),
    "alert_category_master": Master(
        "Alert Categories", "alert_category_id", ("alert_category_name", "sort_order"),
        ("is_zoonotic", "is_active"), ("applicable_sectors", "is_zoonotic"), ("applicable_sectors", "is_zoonotic", "is_active"),
    ),
    "awareness_activity_master": Master(
        "Awareness Activities", "awareness_activity_id", ("awareness_activity_name", "sort_order"),
        create_fields=("applicable_sectors",), edit_only_fields=("applicable_sectors", "is_other", "is_active"),
    ),
    "awareness_topic_master": Master(
        "Awareness Topics", "awareness_topic_id", ("awareness_topic_name", "sort_order"), edit_only_fields=("is_other", "is_active"),
    ),
    "coverage_parameter_master": Master(
        "Coverage Parameters", "coverage_parameter_id",
        ("coverage_parameter_name", "sort_order"), create_fields=("coverage_parameter_code", "applicable_sectors"),
        edit_only_fields=("coverage_parameter_code", "applicable_sectors", "is_active"),
    ),
    "event_subpicker_master": Master(
        "Event Subpickers", "sub_picker_id", ("sub_picker_name", "sort_order"),
        create_fields=("sub_picker_id",), edit_only_fields=("is_active",),
    ),
    "event_subpicker_option": Master(
        "Event Subpicker Options", "option_id", ("option_name", "sort_order"),
        ("sub_picker_id", "is_active"), ("option_id", "sub_picker_id"), ("sub_picker_id", "is_other", "is_active"),
    ),
    "event_type_master": Master(
        "Event Types", "event_type_id", ("event_type_name", "sort_order"), ("event_kind", "is_zoonotic", "is_active"),
        ("event_kind", "applicable_sectors", "sub_picker_id", "suggested_alert", "is_zoonotic"),
        ("event_kind", "applicable_sectors", "sub_picker_id", "suggested_alert", "is_zoonotic", "is_other", "is_active"),
    ),
    "meeting_type_master": Master(
        "Meeting Types", "meeting_type_id", ("meeting_type_name", "sort_order"),
        create_fields=("applicable_sectors",), edit_only_fields=("applicable_sectors", "is_other", "is_active"),
    ),
    "population_subcategory_master": Master(
        "Population Subcategories", "subcategory_id", ("subcategory_name", "sort_order"),
        ("population_type_id", "is_active"), ("population_type_id",), ("population_type_id", "is_other", "is_active"),
    ),
    "population_type_master": Master(
        "Population Types", "population_type_id", ("population_type_name", "sort_order"),
        ("sector_code", "is_active"), ("sector_code",), ("sector_code", "is_other", "is_active"),
    ),
    "referral_facility_master": Master(
        "Referral Facilities", "referral_facility_id", ("referral_facility_name", "sort_order"),
        ("referral_stream", "is_active"), ("referral_stream",), ("referral_stream", "is_other", "is_active"),
    ),
    "sample_type_master": Master(
        "Sample Types", "sample_type_id", ("sample_type_name", "sort_order"),
        create_fields=("applicable_sectors",), edit_only_fields=("applicable_sectors", "is_other", "is_active"),
    ),
    "sector_master": Master(
        "Sectors", "sector_code", ("sector_name", "population_label", "accent_color", "sort_order"),
        ("section_code",), ("sector_code", "section_code"), ("section_code",),
    ),
    "training_master": Master(
        "Training Types", "training_id", ("training_name", "sort_order"),
        ("training_type", "is_active"), ("training_type",), ("training_type", "is_other", "is_active"),
    ),
}

GEOGRAPHY_PARENTS = {
    "district_master": ("state_master", "state_lgd_code", ()),
    "block_master": ("district_master", "district_lgd_code", ("state_lgd_code",)),
    "gram_panchayat_master": ("block_master", "block_lgd_code", ("district_lgd_code", "state_lgd_code")),
    "village_master": ("gram_panchayat_master", "gram_panchayat_lgd_code", ("block_lgd_code", "district_lgd_code", "state_lgd_code")),
}

FIELD_CHOICES = {
    "gender": ("MALE", "FEMALE", "OTHER", "PREFER_NOT_TO_SAY"),
    "status": ("PENDING", "ACTIVE", "INACTIVE", "SUSPENDED", "REJECTED"),
    "local_body_type": ("GRAM_PANCHAYAT", "NAGAR_PANCHAYAT", "MUNICIPALITY", "MUNICIPAL_CORPORATION"),
    "village_type": ("VILLAGE", "WARD"),
    "event_kind": ("EVENT_BASED", "ROUTINE"),
    "suggested_alert": ("OPTIONAL", "YES", "NO"),
    "referral_stream": ("HUMAN", "ANIMAL", "ENVIRONMENT", "FOREST"),
    "training_type": ("training imparted", "training attended"),
}

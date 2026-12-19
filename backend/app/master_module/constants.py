SECTOR_OF_COHV_TYPE = {
    "Public Health Department": "human",
    "Public Health": "human",
    "Animal Department": "animal",
    "Animal Husbandry Department": "animal",
    "Animal": "animal",
    "Forest and Wildlife Department": "wildlife",
    "Wildlife Department": "wildlife",
    "Wildlife": "wildlife",
    "Environment Department": "environment",
    "Environment": "environment",
    "Rural Department": "rural",
    "Rural": "rural",
    "Urban Department": "urban",
    "Urban": "urban",
}


ALERT_CATEGORY_OF_SECTOR = {
    "human": "Human health alert",
    "animal": "Animal health alert",
    "wildlife": "Wildlife alert",
    "environment": "Environmental alert",
    "rural": "Rural health alert",
    "urban": "Urban health alert",
}


DEFAULT_ALERT_CATEGORY = "Other unusual event"


def sector_of_cohv_type(cohv_type: str | None) -> str | None:
    """Resolve a volunteer's COHV type (department name) to its reporting sector.
    Uses the exact map first, then a keyword fallback so a newly named or
    reworded department still resolves instead of failing the event form."""
    if not cohv_type:
        return None
    key = cohv_type.strip()
    if key in SECTOR_OF_COHV_TYPE:
        return SECTOR_OF_COHV_TYPE[key]
    t = key.lower()
    if "forest" in t or "wildlife" in t:
        return "wildlife"
    if "animal" in t or "husbandry" in t or "veterinary" in t:
        return "animal"
    if "environ" in t:
        return "environment"
    if "rural" in t:
        return "rural"
    if "urban" in t:
        return "urban"
    if "health" in t or "public" in t:
        return "human"
    return None

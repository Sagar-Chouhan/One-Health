from enum import Enum

from pydantic import BaseModel, ConfigDict

class OptionItem(BaseModel):
    id: int
    name: str
    is_other: bool = False


class VillageOption(BaseModel):
    village_lgd_code: int
    village_name: str
    gram_panchayat_name: str
    block_name: str


class SectorInfo(BaseModel):
    sector_code: str
    sector_name: str


class PopulationInfo(BaseModel):
    label: str
    options: list[OptionItem]


class PopulationSubcategoryItem(BaseModel):
    id: int
    name: str
    is_other: bool = False


class PopulationSubcategoriesResponse(BaseModel):
    success: bool = True
    message: str = "Population subcategories fetched successfully"
    population_type_id: int
    data: list[PopulationSubcategoryItem]


class SampleTypeResponse(BaseModel):
    sample_type_id: int
    sample_type_name: str
    applicable_sectors: list[str]
    is_other: bool


class TrainingMasterItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    training_id: int
    training_name: str
    is_other: bool
    sort_order: int


class ReferralStream(str, Enum):
    HUMAN = "HUMAN"
    ANIMAL = "ANIMAL"
    ENVIRONMENT = "ENVIRONMENT"
    FOREST = "FOREST"

    @classmethod
    def _missing_(cls, value):
        if isinstance(value, str):
            val_upper = value.strip().upper()
            for member in cls:
                if member.value == val_upper:
                    return member
        return None


class ReferralFacilityResponse(BaseModel):
    referral_facility_id: int
    referral_stream: ReferralStream
    referral_facility_name: str
    is_other: bool

    model_config = ConfigDict(from_attributes=True)

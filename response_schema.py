
from typing import Literal
from urllib.parse import urlsplit

from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
    field_validator,
    model_validator
)


# -----------------------------------------
# 1. Required South Indian states
# -----------------------------------------

REQUIRED_STATES = {
    "Andhra Pradesh",
    "Telangana",
    "Tamil Nadu",
    "Kerala",
    "Karnataka"
}


# -----------------------------------------
# 2. Website information
# -----------------------------------------

class DataSource(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    website: str = Field(
        min_length=2,
        description="Name of the website or organization"
    )

    url: str = Field(
        min_length=10,
        description="Website URL beginning with https:// or http://"
    )

    data_type: str = Field(
        min_length=3,
        description="Type of information provided by the website"
    )

    relevance: str = Field(
        min_length=5,
        description="Relevance of this website to the identified business region"
    )

    @field_validator("url")
    @classmethod
    def validate_url(cls, value):

        try:
            parsed_url = urlsplit(value)

            if (
                parsed_url.scheme not in ("http", "https")
                or not parsed_url.hostname
            ):
                raise ValueError

        except ValueError:
            raise ValueError(
                "Enter a valid HTTP or HTTPS website URL."
            )

        return value


# -----------------------------------------
# 3. Individual state analysis
# -----------------------------------------

class StateAnalysis(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    state: str = Field(
        description="Name of the South Indian state"
    )

    business_regions: list[str] = Field(
        min_length=1,
        description="Important agricultural, wholesale and retail business regions"
    )

    cultural_insights: list[str] = Field(
        min_length=1,
        description="Cultural traditions and Sankranthi festival activities"
    )

    harvesting_insights: list[str] = Field(
        min_length=1,
        description="Agricultural and harvesting information"
    )

    business_trends: list[str] = Field(
        min_length=1,
        description="Festival-related business activities and opportunities"
    )

    data_sources: list[DataSource] = Field(
        min_length=1,
        description="Websites relevant to the state and its business regions"
    )

    cultural_sentiment: Literal[
        "Positive",
        "Negative",
        "Neutral"
    ]

    business_sentiment: Literal[
        "Positive",
        "Negative",
        "Neutral"
    ]

    harvesting_sentiment: Literal[
        "Positive",
        "Negative",
        "Neutral"
    ]

    confidence_score: float = Field(
        ge=0.0,
        le=1.0,
        description="Model-estimated confidence in the overall state analysis"
    )

    evidence: list[str] = Field(
        min_length=1,
        description="Evidence or supporting information for the analysis"
    )

    @field_validator("state")
    @classmethod
    def validate_state(cls, value):

        if value not in REQUIRED_STATES:
            raise ValueError(
                f"Invalid state name: {value}"
            )

        return value


# -----------------------------------------
# 4. Complete Sankranthi report
# -----------------------------------------

class SankranthiReport(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    festival: str = Field(
        min_length=3,
        description="Festival name and year"
    )

    states: list[StateAnalysis] = Field(
        min_length=5,
        max_length=5,
        description="Analysis of all five required South Indian states"
    )

    methodology: str = Field(
        min_length=10,
        description="Brief explanation of the research and analysis methodology"
    )

    overall_summary: str = Field(
        min_length=10,
        description="Consolidated summary of all five states"
    )

    limitations: list[str] = Field(
        description="Data limitations, assumptions and unavailable information"
    )

    @model_validator(mode="after")
    def validate_all_states(self):

        actual_states = [
            item.state for item in self.states
        ]

        actual_state_set = set(actual_states)

        missing_states = REQUIRED_STATES - actual_state_set

        duplicate_states = (
            len(actual_states) != len(actual_state_set)
        )

        if missing_states:
            raise ValueError(
                f"Missing required states: {missing_states}"
            )

        if duplicate_states:
            raise ValueError(
                "Duplicate states are not allowed."
            )

        return self

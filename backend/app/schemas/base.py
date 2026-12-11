from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class CamelModel(BaseModel):
    """Base class for ALL schemas (DTOs).

    Fields are written in snake_case in Python (gross_price) and are
    automatically exposed as camelCase in JSON (grossPrice) for the frontend.
    """

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        from_attributes=True,
    )

from pydantic import BaseModel as BM, ConfigDict
from pydantic.alias_generators import to_camel


class BaseModel(BM):
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
    )
from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContentType(str, Enum):
    APPLICATION_JSON = "application/json"
    APPLICATION_X_NDJSON = "application/x-ndjson"
    TEXT_CSV = "text/csv"

    __str__ = str.__str__


ContentTypeOrStr: TypeAlias = Annotated[ContentType | str, open_enum_validator(ContentType)]

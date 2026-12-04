from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.format import FormatOrStr
from .enums.status_value import StatusValueOrStr


class V1Async(SdkBaseModel):
    """Programmatic API-key-gated export routes (submit/status/download/cancel) and supported formats (json, ndjson,
    csv)."""

    submit_route: str
    """POST route template to submit an export job. fresh=true asks for a snapshot read after the submit instead of
    reusing a finished one."""

    status_route: str
    """GET route template to poll job status."""

    download_route: str
    """GET route template that 302-redirects to the file."""

    cancel_route: str
    """POST route template to cancel a queued or running job."""

    formats: list[FormatOrStr]
    """Supported ?format= values."""

    status_values: list[StatusValueOrStr]
    """Possible job status values."""

    retention: str
    """How long a finished export is retained before expiry."""


class V1AsyncDict(TypedDict):
    submit_route: str
    status_route: str
    download_route: str
    cancel_route: str
    formats: list[FormatOrStr]
    status_values: list[StatusValueOrStr]
    retention: str

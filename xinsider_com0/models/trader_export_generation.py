from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.product_scope import ProductScopeOrStr
from .trader_export_source_watermarks import TraderExportSourceWatermarks, TraderExportSourceWatermarksDict


class TraderExportGeneration(SdkBaseModel):
    id: UUID
    """Opaque generation identity selected for the coherent read snapshot."""

    selected_at: RFC3339DateTime
    consistency: Literal["repeatable_read"] = "repeatable_read"
    source_watermarks: TraderExportSourceWatermarks
    product_scope: Optional[ProductScopeOrStr] = UNSET
    """The markets the file's trades and markets sections hold: sports and esports markets only
    (export_metadata.scope_note in a JSON or NDJSON file names the sections that still cover every market). Absent on a
    file written before 2026-10-22, which holds every market; a submit never reuses such a file."""


class TraderExportGenerationDict(TypedDict):
    id: UUID
    selected_at: RFC3339DateTime
    consistency: Literal["repeatable_read"]
    source_watermarks: TraderExportSourceWatermarksDict
    product_scope: NotRequired[ProductScopeOrStr]

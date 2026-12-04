from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..explore_group import ExploreGroup, ExploreGroupDict
from ..explore_standalone import ExploreStandalone, ExploreStandaloneDict

ExploreEntry: TypeAlias = Annotated[
    Annotated[ExploreGroup, Tag("group")] | Annotated[ExploreStandalone, Tag("standalone")] | Unknown,
    WireDiscriminator("type"),
]

ExploreEntryDict: TypeAlias = ExploreGroupDict | ExploreStandaloneDict

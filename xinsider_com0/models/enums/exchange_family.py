from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExchangeFamily(str, Enum):
    """Polymarket exchange contract that emitted the execution: ``ctf_v2`` the CTF Exchange v2, ``neg_risk_ctf_v2`` the
    Neg Risk CTF Exchange v2, ``exchange_v3`` ExchangeV3, which settles Polymarket Protocol V2 binary and neg-risk
    markets. Treat an unknown value as another exchange."""

    CTF_V2 = "ctf_v2"
    NEG_RISK_CTF_V2 = "neg_risk_ctf_v2"
    EXCHANGE_V3 = "exchange_v3"

    __str__ = str.__str__


ExchangeFamilyOrStr: TypeAlias = Annotated[ExchangeFamily | str, open_enum_validator(ExchangeFamily)]

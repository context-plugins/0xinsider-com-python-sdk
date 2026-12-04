from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .background_jobs import BackgroundJobs, BackgroundJobsDict


class Subsystems(SdkBaseModel):
    webhook_compatibility: bool
    """Whether the webhook outbox schema validated on this probe. false lowers status to degraded. true during a
    maintenance window, when nothing is probed."""

    background_jobs: BackgroundJobs
    """Public-safe aggregate status for expected background job successful-completion heartbeats. Does not expose Redis
    keys, job names, raw errors, provider payloads, wallet addresses, or condition IDs."""


class SubsystemsDict(TypedDict):
    webhook_compatibility: bool
    background_jobs: BackgroundJobsDict

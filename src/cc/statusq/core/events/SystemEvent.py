from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict


@dataclass(frozen=True, kw_only=True)
class SystemEvent:

    timestamp: datetime = field(default_factory=datetime.now)


@dataclass(frozen=True, kw_only=True)
class DiscoveryStartedEvent(SystemEvent):

    count: int


@dataclass(frozen=True, kw_only=True)
class HealthReportEvent(SystemEvent):

    source: str  # e.g., "CPU", "RAM"
    data: Dict[str, Any]

@dataclass(frozen=True, kw_only=True)
class SystemShutdownEvent(SystemEvent):
    
    reason: str = "User exit"

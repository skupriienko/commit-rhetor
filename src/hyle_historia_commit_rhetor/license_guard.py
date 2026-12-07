"""OSS Apache-2.0 license status guard."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class LicenseStatus:
    """Represents the OSS Apache-2.0 license metadata for the package."""

    spdx_id: str = "Apache-2.0"
    osi_approved: bool = True
    commercial_use_allowed: bool = True
    requires_notice: bool = True

    def to_dict(self) -> dict[str, Any]:
        """Serialize license status to a JSON-compatible dictionary."""
        return {
            "spdx_id": self.spdx_id,
            "osi_approved": self.osi_approved,
            "commercial_use_allowed": self.commercial_use_allowed,
            "requires_notice": self.requires_notice,
        }


def check_license_status() -> LicenseStatus:
    """Return the package's Apache-2.0 license status."""
    return LicenseStatus()

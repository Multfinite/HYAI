"""Adapter interface and registry."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from ..core.schema import AccountSnapshot, ProviderName, ProviderSnapshot


@dataclass
class AuthContext:
    """Per-call auth context. Never persist; never log raw secrets."""

    api_key: str | None = None
    bearer_token: str | None = None
    cookies: str | None = None
    headers: dict[str, str] | None = None

    def redacted(self) -> dict[str, bool]:
        return {
            'api_key': bool(self.api_key),
            'bearer_token': bool(self.bearer_token),
            'cookies': bool(self.cookies),
            'headers': bool(self.headers),
        }


class ProviderAdapter(Protocol):
    provider: ProviderName

    def fetch_public_catalog(self) -> ProviderSnapshot: ...

    def fetch_account_snapshot(self, auth: AuthContext) -> AccountSnapshot: ...

"""Claude API Client."""
from __future__ import annotations

import cloudscraper
import logging

_LOGGER = logging.getLogger(__name__)


class ClaudeAPI:
    """Claude API client for fetching usage data."""

    BASE_URL = "https://claude.ai/api"

    def __init__(self, session_key: str):
        """Initialize the API client."""
        self.session_key = session_key
        self.scraper = cloudscraper.create_scraper(
            browser={'browser': 'chrome', 'platform': 'darwin', 'desktop': True}
        )
        self.scraper.cookies.set('sessionKey', session_key, domain='.claude.ai')
        self.organization_id = None

    def _get_organization_id(self) -> str:
        """Get the organization ID."""
        if self.organization_id:
            return self.organization_id

        response = self.scraper.get(f"{self.BASE_URL}/organizations")
        response.raise_for_status()

        organizations = response.json()
        if not organizations:
            raise ValueError("No organizations found")

        # Use the first organization with chat capabilities
        for org in organizations:
            if 'chat' in org.get('capabilities', []):
                self.organization_id = org["uuid"]
                _LOGGER.debug(f"Found organization ID: {self.organization_id}")
                return self.organization_id

        # Fallback to first org if none have chat
        self.organization_id = organizations[0]["uuid"]
        _LOGGER.debug(f"Found organization ID: {self.organization_id}")
        return self.organization_id

    def get_usage_data(self) -> dict:
        """Fetch usage data from Claude API."""
        org_id = self._get_organization_id()

        # Fetch usage data (correct endpoint is /usage not /subscription)
        response = self.scraper.get(
            f"{self.BASE_URL}/organizations/{org_id}/usage"
        )
        response.raise_for_status()

        data = response.json()
        _LOGGER.debug(f"Received usage data: {data}")

        return data

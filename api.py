"""API client for Mocreo."""
from __future__ import annotations

import asyncio
import logging
from datetime import datetime, timedelta
from typing import Any

import aiohttp
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession

_LOGGER = logging.getLogger(__name__)

API_BASE_URL = "https://api.mocreo.com/v1"


class MocreoAPI:
    """API client for Mocreo."""

    def __init__(self, email: str, password: str, hass: HomeAssistant) -> None:
        """Initialize the API client."""
        self.email = email
        self.password = password
        self.hass = hass
        self.session = async_get_clientsession(hass)
        self.access_token: str | None = None
        self.refresh_token: str | None = None
        self.token_expires_at: datetime | None = None
        self._refresh_task: asyncio.Task | None = None
        self._refresh_lock = asyncio.Lock()

    async def authenticate(self) -> None:
        """Authenticate with the Mocreo API."""
        url = f"{API_BASE_URL}/users/login"
        data = {
            "email": self.email,
            "password": self.password,
        }

        async with self.session.post(
            url,
            data=data,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        ) as response:
            response.raise_for_status()
            result = await response.json()

        result_data = result.get("result", {})
        self.access_token = result_data.get("access_token")
        self.refresh_token = result_data.get("refresh_token")
        refresh_expire_in = result_data.get("refresh_expire_in", 0)

        if not self.access_token or not self.refresh_token:
            raise ValueError("Failed to obtain access token or refresh token")

        # Calculate when the token will be 80% expired
        refresh_seconds = refresh_expire_in / 1000  # Convert ms to seconds
        refresh_at_seconds = refresh_seconds * 0.8
        self.token_expires_at = datetime.now() + timedelta(seconds=refresh_at_seconds)

        _LOGGER.info(
            "Authentication successful. Token will refresh at %s",
            self.token_expires_at,
        )

        # Schedule automatic token refresh
        self._schedule_token_refresh()

    def _schedule_token_refresh(self) -> None:
        """Schedule automatic token refresh."""
        if self._refresh_task and not self._refresh_task.done():
            self._refresh_task.cancel()

        if self.token_expires_at:
            delay = (self.token_expires_at - datetime.now()).total_seconds()
            if delay > 0:
                self._refresh_task = asyncio.create_task(self._auto_refresh_token(delay))

    async def _auto_refresh_token(self, delay: float) -> None:
        """Automatically refresh the token after a delay."""
        try:
            await asyncio.sleep(delay)
            _LOGGER.info("Auto-refreshing access token")
            await self._refresh_access_token()
        except asyncio.CancelledError:
            _LOGGER.debug("Token refresh task was cancelled")
        except Exception as err:
            _LOGGER.error("Failed to auto-refresh token: %s", err)

    async def _refresh_access_token(self) -> None:
        """Refresh the access token using the refresh token."""
        async with self._refresh_lock:
            if not self.refresh_token:
                _LOGGER.error("No refresh token available")
                return

            url = f"{API_BASE_URL}/users/refreshToken"
            headers = {"Authorization": f"Bearer {self.access_token}"}
            params = {"refreshToken": self.refresh_token}

            try:
                async with self.session.get(
                    url, headers=headers, params=params
                ) as response:
                    response.raise_for_status()
                    result = await response.json()

                result_data = result.get("result", {})
                self.access_token = result_data.get("access_token")
                new_refresh_token = result_data.get("refresh_token")
                refresh_expire_in = result_data.get("refresh_expire_in", 0)

                if new_refresh_token:
                    self.refresh_token = new_refresh_token

                # Calculate next refresh time
                refresh_seconds = refresh_expire_in / 1000
                refresh_at_seconds = refresh_seconds * 0.8
                self.token_expires_at = datetime.now() + timedelta(
                    seconds=refresh_at_seconds
                )

                _LOGGER.info(
                    "Token refreshed successfully. Next refresh at %s",
                    self.token_expires_at,
                )

                # Schedule next refresh
                self._schedule_token_refresh()

            except Exception as err:
                _LOGGER.error("Failed to refresh token: %s", err)
                # Try to re-authenticate
                await self.authenticate()

    async def _ensure_valid_token(self) -> None:
        """Ensure we have a valid access token."""
        if not self.access_token:
            await self.authenticate()
        elif self.token_expires_at and datetime.now() >= self.token_expires_at:
            await self._refresh_access_token()

    async def _get_headers(self) -> dict[str, str]:
        """Get headers with valid bearer token."""
        await self._ensure_valid_token()
        return {"Authorization": f"Bearer {self.access_token}"}

    async def get_assets(self) -> list[dict[str, Any]]:
        """Get all assets (homes)."""
        url = f"{API_BASE_URL}/assets"
        headers = await self._get_headers()

        async with self.session.get(url, headers=headers) as response:
            response.raise_for_status()
            result = await response.json()

        return result.get("result", [])

    async def get_devices(self, home_id: str) -> list[dict[str, Any]]:
        """Get all devices for a home."""
        url = f"{API_BASE_URL}/assets/{home_id}/devices"
        headers = await self._get_headers()

        async with self.session.get(url, headers=headers) as response:
            response.raise_for_status()
            result = await response.json()

        return result.get("result", [])

    async def get_device_details(
        self, home_id: str, device_id: str
    ) -> dict[str, Any]:
        """Get device details including temperature."""
        url = f"{API_BASE_URL}/assets/{home_id}/devices/{device_id}"
        headers = await self._get_headers()

        async with self.session.get(url, headers=headers) as response:
            response.raise_for_status()
            result = await response.json()

        return result.get("result", {})

    async def get_all_devices_data(self) -> dict[str, Any]:
        """Get all devices data from all homes."""
        devices_data = {}

        assets = await self.get_assets()

        for asset in assets:
            home_id = asset.get("id")
            if not home_id:
                continue

            devices = await self.get_devices(home_id)

            for device in devices:
                device_id = device.get("id")
                if not device_id:
                    continue

                try:
                    device_details = await self.get_device_details(home_id, device_id)
                    devices_data[device_id] = {
                        "home_id": home_id,
                        "device_info": device,
                        "details": device_details,
                    }
                except Exception as err:
                    _LOGGER.error(
                        "Failed to get details for device %s: %s", device_id, err
                    )

        return devices_data

    async def close(self) -> None:
        """Close the API client and cancel refresh task."""
        if self._refresh_task and not self._refresh_task.done():
            self._refresh_task.cancel()
            try:
                await self._refresh_task
            except asyncio.CancelledError:
                pass

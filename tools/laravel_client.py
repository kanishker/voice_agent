
import os

import httpx
from dotenv import load_dotenv


load_dotenv()


class LaravelAPIError(Exception):
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(message)


class LaravelAPIClient:

    def __init__(self, access_token: str | None = None):

        base_url = os.getenv("LARAVEL_API_BASE_URL")

        if not base_url:
            raise ValueError(
                "LARAVEL_API_BASE_URL is missing"
            )

        self.base_url = base_url.rstrip("/")
        self.access_token = access_token

    async def request(
        self,
        method: str,
        endpoint: str,
        json: dict | None = None,
    ):

        headers = {
            "Accept": "application/json",
        }

        if self.access_token:
            headers["Authorization"] = (
                f"Bearer {self.access_token}"
            )

        async with httpx.AsyncClient(
            base_url=self.base_url,
            timeout=15.0,
        ) as client:

            response = await client.request(
                method=method,
                url=endpoint,
                headers=headers,
                json=json,
            )

        try:
            data = response.json()
        except ValueError:
            data = {"message": "Laravel returned a non-JSON response"}

        if not response.is_success:
            raise LaravelAPIError(
                status_code=response.status_code,
                message="Laravel API request failed",
            )

        return data

    async def get_current_user(self):
        return await self.request(
            "GET",
            "/user/me",
        )

    async def health_check(self):
        return await self.request(
            "GET",
            "/health",
        )

import httpx
from app.config.settings import settings

class BankingClient:
    async def get(self, path: str):
        try:
            async with httpx.AsyncClient(base_url=settings.banking_api_url, timeout=10.0) as client:
                response = await client.get(path)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code == 404:
                raise ValueError('Requested banking record was not found') from exc
            raise RuntimeError('Banking API returned an error') from exc
        except httpx.RequestError as exc:
            raise RuntimeError('Banking API is unavailable') from exc

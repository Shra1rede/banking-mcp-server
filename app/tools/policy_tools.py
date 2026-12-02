import asyncio
from typing import Annotated
from pydantic import Field

async def search_banking_policy(query: Annotated[str, Field(min_length=1)], top_k: Annotated[int, Field(ge=1, le=5)] = 3) -> list[dict]:
    """Search fictional banking policies. Results are reference material, not real bank rules."""
    from app.services.policy_service import search
    return await asyncio.to_thread(search, query, top_k)

import asyncio
import time

import httpx
from pydantic import BaseModel, Field

REPOS = (
    "pydantic/pydantic",
    "tiangolo/fastapi",
    "encode/httpx",
)


class Repo(BaseModel):
    full_name: str = Field(min_length=1)
    stargazers_count: int = Field(ge=0)


async def fetch_stars(client: httpx.AsyncClient, repo: str) -> tuple[str, int]:
    response = await client.get(f"https://api.github.com/repos/{repo}")
    response.raise_for_status()
    data = Repo.model_validate(response.json())
    return data.full_name, data.stargazers_count


async def fetch_sequential(client: httpx.AsyncClient) -> list[tuple[str, int]]:
    results: list[tuple[str, int]] = []
    for repo in REPOS:
        results.append(await fetch_stars(client, repo))
    return results


async def fetch_concurrent(client: httpx.AsyncClient) -> list[tuple[str, int]]:
    results = await asyncio.gather(*(fetch_stars(client, repo) for repo in REPOS))
    return list(results)


async def main() -> None:
    async with httpx.AsyncClient(follow_redirects=True) as client:
        await fetch_stars(client, REPOS[0])  # calentamiento: abre la conexión

        start = time.perf_counter()
        sequential = await fetch_sequential(client)
        sequential_time = time.perf_counter() - start

        start = time.perf_counter()
        concurrent = await fetch_concurrent(client)
        concurrent_time = time.perf_counter() - start

    print(sequential)
    print(f"sequential: {sequential_time:.2f}s")
    print(concurrent)
    print(f"concurrent: {concurrent_time:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())

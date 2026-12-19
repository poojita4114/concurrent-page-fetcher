import httpx, asyncio


async def fetch_one(url: str) -> tuple[str, int]:
    """Fetch one web page and return its URL and response length."""

    async with httpx.AsyncClient(follow_redirects=True) as client:
        response = await client.get(url, timeout=10.0)
        response.raise_for_status()

        return url, len(response.text)
    
    
async def fetch_all(urls: list[str]) -> list[tuple[str, int]]:
    tasks = [fetch_one(url) for url in urls]

    results = await asyncio.gather(*tasks)

    return results


async def fetch_all_limited(
    urls: list[str], limit: int = 3
) -> list[tuple[str, int]]:

    semaphore = asyncio.Semaphore(limit)

    async def limited_fetch(url: str) -> tuple[str, int]:
        async with semaphore:
            return await fetch_one(url)

    tasks = [limited_fetch(url) for url in urls]

    results = await asyncio.gather(*tasks)

    return results


async def fetch_all_safe(
    urls: list[str], timeout: float = 0.5
) -> list[tuple[str, int | None]]:

    async def safe_fetch(url: str) -> tuple[str, int | None]:
        try:
            return await asyncio.wait_for(
                fetch_one(url),
                timeout=timeout
            )
        except TimeoutError:
            return url, None

    tasks = [safe_fetch(url) for url in urls]

    results = await asyncio.gather(*tasks)

    return results
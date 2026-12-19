# Concurrent Page Fetcher

A Python-based asynchronous web page fetcher built using asyncio and HTTPX. It fetches multiple web pages concurrently, controls the number of simultaneous requests, and handles slow responses using timeouts.

## Features

- Fetch individual web pages asynchronously.
- Fetch multiple URLs concurrently using `asyncio.gather()`.
- Limit simultaneous requests using `asyncio.Semaphore`.
- Handle slow requests using `asyncio.wait_for()`.
- Automatically follow HTTP redirects.
- Handle unsuccessful HTTP responses.

## Technologies

- Python
- asyncio
- HTTPX

## Installation

Clone the repository:

```bash
git clone https://github.com/poojita4114/concurrent-page-fetcher
cd concurrent-page-fetcher
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Import the functions from the project:

```python
import asyncio
from src.fetcher.speed_run import (
    fetch_one,
    fetch_all,
    fetch_all_limited,
    fetch_all_safe,
)

urls = [
    "https://example.com",
    "https://www.python.org",
    "https://github.com",
]

results = asyncio.run(fetch_all(urls))
print(results)
```

## Project Structure

```text
concurrent-page-fetcher/
├── src/
│   └── fetcher/
│       ├── __init__.py
│       └── speed_run.py
├── tests/
│   └── test_speed_run.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Key Concepts

- Asynchronous programming
- Coroutines and event loops
- Concurrent execution
- HTTP requests and responses
- Semaphores and concurrency limits
- Timeout handling

## Author

Sree Poojita
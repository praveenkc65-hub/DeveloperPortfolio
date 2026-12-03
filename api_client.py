#!/usr/bin/env python3
"""Fetch one sample post from JSONPlaceholder and save it as JSON."""

import json
from pathlib import Path
from urllib.error import URLError, HTTPError
from urllib.request import Request, urlopen

API_URL = "https://jsonplaceholder.typicode.com/posts/1"
OUTPUT_FILE = Path(__file__).with_name("response.json")


def main():
    request = Request(
        API_URL,
        headers={"User-Agent": "DeveloperPortfolio/1.0"}
    )

    try:
        with urlopen(request, timeout=15) as response:
            if response.status != 200:
                print(f"API request failed with status: {response.status}")
                return
            data = json.loads(response.read().decode("utf-8"))

        OUTPUT_FILE.write_text(
            json.dumps(data, indent=4, ensure_ascii=False) + "\n",
            encoding="utf-8"
        )
        print("API request successful.")
        print(f"Response saved to: {OUTPUT_FILE}")
        print(json.dumps(data, indent=4, ensure_ascii=False))

    except HTTPError as error:
        print(f"HTTP error: {error.code} {error.reason}")
    except URLError as error:
        print(f"Network error: {error.reason}")
    except TimeoutError:
        print("The API request timed out.")


if __name__ == "__main__":
    main()

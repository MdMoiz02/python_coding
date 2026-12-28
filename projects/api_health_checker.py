"""Check HTTP endpoints and report their availability."""

import argparse
import time

import requests


DEFAULT_URLS = (
    "https://api.github.com",
    "https://httpbin.org/status/200",
)


def check_url(url: str, timeout: float = 5.0) -> dict[str, str | int | float]:
    started = time.monotonic()
    try:
        response = requests.get(url, timeout=timeout)
        elapsed_ms = (time.monotonic() - started) * 1000
        return {
            "url": url,
            "status": response.status_code,
            "response_ms": round(elapsed_ms, 1),
            "ok": response.ok,
        }
    except requests.RequestException as error:
        elapsed_ms = (time.monotonic() - started) * 1000
        return {
            "url": url,
            "status": 0,
            "response_ms": round(elapsed_ms, 1),
            "ok": False,
            "error": str(error),
        }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check API endpoint health.")
    parser.add_argument(
        "--urls",
        nargs="+",
        default=DEFAULT_URLS,
        help="One or more URLs to check.",
    )
    parser.add_argument("--timeout", type=float, default=5.0)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    failed = False

    for url in args.urls:
        result = check_url(url, args.timeout)
        state = "UP" if result["ok"] else "DOWN"
        status = result["status"]
        print(f"{state:<4} {status:<4} {result['response_ms']:>7.1f} ms  {url}")
        if "error" in result:
            print(f"      {result['error']}")
        if not result["ok"]:
            failed = True

    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()

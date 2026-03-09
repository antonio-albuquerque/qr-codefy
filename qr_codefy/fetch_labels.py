import re
import time

from curl_cffi import requests


def fetch_label(url: str, retries: int = 3) -> str:
    """Fetch a YouTube page and extract the video title from og:title."""
    for attempt in range(retries):
        try:
            r = requests.get(url, impersonate="chrome", timeout=15)
            m = re.search(r'<meta property="og:title" content="([^"]+)"', r.text)
            if m:
                return m.group(1)
            m = re.search(r"<title>([^<]+)</title>", r.text)
            if m:
                return m.group(1).removesuffix(" - YouTube")
            return url
        except requests.exceptions.RequestsError:
            if attempt < retries - 1:
                time.sleep(2)
    return url

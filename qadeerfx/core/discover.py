# core/discover.py — auto route/endpoint discovery before flood

import urllib.request
import urllib.error
import re
import random
from urllib.parse import urlparse, urljoin

COMMON_PATHS = [
    "/", "/api", "/api/health", "/api/status", "/api/auth", "/api/login",
    "/api/users", "/api/user", "/api/data", "/api/search", "/api/products",
    "/login", "/signup", "/register", "/dashboard", "/admin", "/about",
    "/contact", "/home", "/profile", "/settings", "/search", "/upload",
    "/api/v1", "/api/v2", "/graphql", "/_next/static", "/static", "/assets",
    "/favicon.ico", "/manifest.json", "/sitemap.xml", "/robots.txt",
    "/.well-known/security.txt", "/api/webhook", "/api/payment",
    "/api/upload", "/api/download", "/api/session", "/api/token",
]

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"


def fetch(url, timeout=6):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(50000).decode(errors="ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return None, ""


def parse_sitemap(base, xml_text):
    found = set()
    for m in re.finditer(r"<loc>(.*?)</loc>", xml_text):
        loc = m.group(1).strip()
        p = urlparse(loc)
        if p.path:
            found.add(p.path)
    return found


def parse_robots(base, text):
    found = set()
    for line in text.splitlines():
        line = line.strip()
        if line.lower().startswith(("disallow:", "allow:")):
            path = line.split(":", 1)[1].strip()
            if path and path != "/":
                found.add(path)
    return found


def extract_links_from_html(html):
    found = set()
    for m in re.finditer(r'(?:href|src)=["\'](/[^"\'>\s]*)', html):
        p = m.group(1)
        # strip query/hash, keep path only
        p = p.split("?")[0].split("#")[0]
        if p and len(p) < 200:
            found.add(p)
    return found


def discover(base_url, verbose=True):
    """
    Returns a de-duplicated list of live endpoint paths:
    - sitemap.xml / robots.txt parsed
    - homepage HTML scanned for internal links
    - common-path probe list checked for 2xx/3xx
    """
    base_url = base_url.rstrip("/")
    endpoints = set()

    if verbose:
        print(f"[discover] scanning {base_url} ...")

    # 1. homepage — grab links
    status, html = fetch(base_url + "/")
    if html:
        endpoints |= extract_links_from_html(html)
        if verbose:
            print(f"[discover] homepage → {len(endpoints)} links found")

    # 2. sitemap.xml
    status, sm = fetch(base_url + "/sitemap.xml")
    if sm and status == 200:
        sm_paths = parse_sitemap(base_url, sm)
        endpoints |= sm_paths
        if verbose:
            print(f"[discover] sitemap.xml → {len(sm_paths)} paths")

    # 3. robots.txt
    status, rb = fetch(base_url + "/robots.txt")
    if rb and status == 200:
        rb_paths = parse_robots(base_url, rb)
        endpoints |= rb_paths
        if verbose:
            print(f"[discover] robots.txt → {len(rb_paths)} paths")

    # 4. common path probe — confirm which exist (2xx/3xx/401/403 = real)
    confirmed = set()
    for path in COMMON_PATHS:
        status, _ = fetch(base_url + path, timeout=4)
        if status and status < 500:
            confirmed.add(path)
    endpoints |= confirmed
    if verbose:
        print(f"[discover] common-path probe → {len(confirmed)} confirmed live")

    endpoints.add("/")  # always include root
    result = sorted(endpoints)

    if verbose:
        print(f"[discover] TOTAL unique endpoints: {len(result)}")
        for e in result[:30]:
            print(f"    {e}")
        if len(result) > 30:
            print(f"    ... +{len(result)-30} more")
        print()

    return result

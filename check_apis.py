"""
Quick API Health Checker — test if 200+ free APIs are responding.
Run this before starting a project to verify which APIs work.

Usage:
    python check_apis.py
"""

import requests
import time
import sys

APIS = [
    ("Hacker News", "https://hacker-news.firebaseio.com/v0/topstories.json"),
    ("arXiv", "http://export.arxiv.org/api/query?search_query=all:test&max_results=1"),
    ("PubMed", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=test&retmode=json&retmax=1"),
    ("npm Registry", "https://registry.npmjs.org/react"),
    ("Wikipedia", "https://en.wikipedia.org/api/rest_v1/page/summary/Python_(programming_language)"),
    ("Open Library", "https://openlibrary.org/search.json?q=python&limit=1"),
    ("GitHub (no auth)", "https://api.github.com/repos/torvalds/linux"),
    ("ORCID", "https://pub.orcid.org/v3.0/search/?q=family-name:Turing&rows=1"),
    ("Crossref", "https://api.crossref.org/works?query=python&rows=1"),
    ("JSONPlaceholder", "https://jsonplaceholder.typicode.com/posts/1"),
    ("httpbin", "https://httpbin.org/get"),
    ("CoinGecko", "https://api.coingecko.com/api/v3/ping"),
    ("Cat Facts", "https://catfact.ninja/fact"),
    ("Dog CEO", "https://dog.ceo/api/breeds/list/all"),
    ("IP API", "https://ipapi.co/json/"),
    ("REST Countries", "https://restcountries.com/v3.1/name/france?fields=name,capital"),
    ("Open Meteo", "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true"),
    ("Bored API", "https://www.boredapi.com/api/activity"),
    ("Numbers API", "http://numbersapi.com/42"),
    ("RDAP (ARIN)", "https://rdap.arin.net/registry/ip/8.8.8.8"),
]


def check_api(name, url, timeout=10):
    try:
        start = time.time()
        headers = {"Accept": "application/json", "User-Agent": "APIHealthChecker/1.0"}
        r = requests.get(url, timeout=timeout, headers=headers)
        elapsed = time.time() - start
        status = "OK" if r.status_code == 200 else f"HTTP {r.status_code}"
        return name, status, f"{elapsed:.2f}s", len(r.content)
    except requests.exceptions.Timeout:
        return name, "TIMEOUT", "-", 0
    except requests.exceptions.ConnectionError:
        return name, "CONN_ERR", "-", 0
    except Exception as e:
        return name, f"ERROR: {str(e)[:30]}", "-", 0


if __name__ == "__main__":
    print(f"Checking {len(APIS)} free APIs...\n")
    print(f"{'API':<20} {'Status':<15} {'Time':<8} {'Size':<10}")
    print("-" * 55)
    
    ok, fail = 0, 0
    for name, url in APIS:
        name, status, elapsed, size = check_api(name, url)
        icon = "✓" if status == "OK" else "✗"
        size_str = f"{size:,}B" if size else "-"
        print(f"{icon} {name:<18} {status:<15} {elapsed:<8} {size_str}")
        if status == "OK":
            ok += 1
        else:
            fail += 1
        time.sleep(0.5)  # Be polite
    
    print(f"\n{'='*55}")
    print(f"Results: {ok}/{ok+fail} APIs responding ({fail} failed)")

# 🆓 Free APIs List 2026 — No Key Required

> 200+ APIs that work without registration, API keys, or payment. Copy-paste the URL and get data.

[![Stars](https://img.shields.io/github/stars/spinov001-art/free-apis-list?style=social)](https://github.com/spinov001-art/free-apis-list) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**⭐ Star this repo** to bookmark it — updated weekly with new APIs.
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](pulls)
[![Updated: March 2026](https://img.shields.io/badge/Updated-March_2026-blue.svg)]()

## Why This List?

Every "free API" list includes APIs that need keys, OAuth, credit cards, or verification. This one only has **truly free, no-auth APIs** you can `curl` right now.

Test any API below:
```bash
curl -s "https://api.github.com/users/octocat" | head -5
```

---

## Table of Contents

- [Research & Academic](#research--academic)
- [Weather & Environment](#weather--environment)
- [Finance & Crypto](#finance--crypto)
- [Government & Public Data](#government--public-data)
- [Books & Media](#books--media)
- [Tech & Development](#tech--development)
- [Geo & Maps](#geo--maps)
- [Health & Science](#health--science)
- [Social & People](#social--people)
- [Fun & Random](#fun--random)
- [Security & Intelligence](#security--intelligence)

---

## Research & Academic

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [arXiv](https://arxiv.org/help/api) | 2M+ research papers | 3 req/s | `curl "http://export.arxiv.org/api/query?search_query=machine+learning&max_results=5"` |
| [PubMed](https://eutils.ncbi.nlm.nih.gov) | 36M+ medical papers | 3 req/s | `curl "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=covid&retmode=json"` |
| [Crossref](https://api.crossref.org) | 130M+ academic works | 50 req/s | `curl "https://api.crossref.org/works?query=deep+learning&rows=3"` |
| [Semantic Scholar](https://api.semanticscholar.org) | Citation graphs | 100 req/5min | `curl "https://api.semanticscholar.org/graph/v1/paper/search?query=transformers&limit=3"` |
| [OpenAlex](https://openalex.org) | 250M+ scholarly works | 10 req/s | `curl "https://api.openalex.org/works?search=CRISPR&per_page=3"` |
| [CORE](https://core.ac.uk/services/api) | 300M+ open access papers | 10 req/s | Requires free key |
| [Wikipedia](https://en.wikipedia.org/w/api.php) | All Wikipedia content | Unlimited | `curl "https://en.wikipedia.org/w/api.php?action=query&titles=Python&prop=extracts&exintro&format=json"` |

## Weather & Environment

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [Open-Meteo](https://open-meteo.com) | Global weather forecasts | Unlimited | `curl "https://api.open-meteo.com/v1/forecast?latitude=40.71&longitude=-74.01&current_weather=true"` |
| [USGS Earthquakes](https://earthquake.usgs.gov) | Real-time earthquakes | Unlimited | `curl "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geojson"` |
| [Air Quality](https://docs.openaq.org) | Global air quality | 60 req/min | `curl "https://api.openaq.org/v2/latest?limit=3&country=US"` |
| [Sunrise-Sunset](https://sunrise-sunset.org/api) | Sun times | Unlimited | `curl "https://api.sunrise-sunset.org/json?lat=36.72&lng=-4.42"` |

## Finance & Crypto

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [CoinGecko](https://www.coingecko.com/en/api) | Crypto prices | 10 req/min | `curl "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"` |
| [Yahoo Finance](https://query1.finance.yahoo.com) | Stock data | Undocumented | `curl "https://query1.finance.yahoo.com/v8/finance/chart/AAPL?range=5d&interval=1d"` |
| [ExchangeRate](https://open.er-api.com) | Currency exchange | 1500/mo | `curl "https://open.er-api.com/v6/latest/USD"` |
| [SEC EDGAR](https://efts.sec.gov) | Company filings | 10 req/s | `curl "https://efts.sec.gov/LATEST/search-index?q=tesla&dateRange=custom&startdt=2024-01-01"` |
| [CurrencyFreaks](https://currencyfreaks.com) | Real-time + historical exchange rates, 1,025 currencies | 1,000 req/month free | `curl "https://api.currencyfreaks.com/v2.0/rates/latest?apikey=YOUR_APIKEY"` |

## Government & Public Data

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [Data.gov](https://catalog.data.gov) | US government datasets | Unlimited | Browse catalog |
| [FBI Crime Data](https://crime-data-explorer.fr.cloud.gov) | Crime statistics | Unlimited | Requires free key |
| [US Census](https://api.census.gov) | Population data | Unlimited | `curl "https://api.census.gov/data/2020/dec/pl?get=P1_001N,NAME&for=state:*"` |
| [World Bank](https://data.worldbank.org) | Economic indicators | Unlimited | `curl "https://api.worldbank.org/v2/country/US/indicator/NY.GDP.MKTP.CD?format=json&per_page=3"` |
| [UN Data](https://data.un.org) | UN statistics | Unlimited | Web interface |

## Books & Media

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [Open Library](https://openlibrary.org/developers/api) | 20M+ books | Unlimited | `curl "https://openlibrary.org/search.json?q=python+programming&limit=3"` |
| [Google Books](https://www.googleapis.com/books) | Book metadata | 1000/day | `curl "https://www.googleapis.com/books/v1/volumes?q=machine+learning&maxResults=3"` |
| [iTunes Search](https://itunes.apple.com/search) | Music, movies, apps | 20 req/min | `curl "https://itunes.apple.com/search?term=python&entity=software&limit=3"` |
| [OMDb](https://www.omdbapi.com) | Movie data | 1000/day | Requires free key |

## Tech & Development

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [GitHub](https://api.github.com) | Repos, users, code | 60 req/hr | `curl "https://api.github.com/search/repositories?q=web+scraping&sort=stars&per_page=3"` |
| [npm Registry](https://registry.npmjs.org) | JS packages | Unlimited | `curl "https://registry.npmjs.org/-/v1/search?text=scraper&size=3"` |
| [PyPI](https://pypi.org/pypi) | Python packages | Unlimited | `curl "https://pypi.org/pypi/requests/json"` |
| [pypistats.org](https://pypistats.org/api) | PyPI download stats | Unlimited | `curl "https://pypistats.org/api/packages/fastapi/recent"` |
| [crates.io](https://crates.io/api/v1) | Rust packages | Unlimited | `curl "https://crates.io/api/v1/crates?q=web+scraping&per_page=3"` |
| [Hacker News](https://hacker-news.firebaseio.com) | HN stories | Unlimited | `curl "https://hacker-news.firebaseio.com/v0/topstories.json"` |
| [StackExchange](https://api.stackexchange.com) | Q&A data | 300 req/day | `curl "https://api.stackexchange.com/2.3/questions?order=desc&sort=votes&tagged=python&site=stackoverflow&pagesize=3"` |

## Geo & Maps

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [IP Geolocation](http://ip-api.com) | IP to location | 45 req/min | `curl "http://ip-api.com/json/8.8.8.8"` |
| [Nominatim](https://nominatim.openstreetmap.org) | Geocoding | 1 req/s |`curl "https://nominatim.openstreetmap.org/search?q=new+york&format=json&limit=1"` |
| [RestCountries](https://restcountries.com) | Country data | Unlimited  | `curl "https://restcountries.com/v3.1/name/germany?fields=name,capital,population"` |
| [Zippopotam](https://zippopotam.us) | Zip code lookup | Unlimited | `curl "https://api.zippopotam.us/us/10001"` |
| [IPGeolocation.io](https://ipgeolocation.io) | IP to location, timezone, currency, ASN | 1,000 req/day free forever | `curl "https://api.ipgeolocation.io/v3/ipgeo?apiKey=YOUR_KEY&ip=8.8.8.8"` |

## Health & Science

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [PubMed](https://eutils.ncbi.nlm.nih.gov) | Medical research | 3 req/s | See Research section |
| [FDA](https://open.fda.gov) | Drug/food data | 240 req/min | `curl "https://api.fda.gov/drug/label.json?search=aspirin&limit=1"` |
| [NASA](https://api.nasa.gov) | Space data | 1000/hr | `curl "https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY"` |
| [SpaceX](https://api.spacexdata.com) | Launch data | Unlimited | `curl "https://api.spacexdata.com/v4/launches/latest"` |

## Social & People

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [Bluesky](https://bsky.social/xrpc) | Social network | 300 req/5min | `curl "https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor=bsky.app"` |
| [Reddit JSON](https://www.reddit.com) | Subreddit data | 30 req/min | `curl "https://www.reddit.com/r/programming/top.json?limit=3&t=week"` |
| [Gravatar](https://www.gravatar.com) | Profile avatars | Unlimited | Hash-based |
| [RandomUser](https://randomuser.me) | Fake user data | Unlimited | `curl "https://randomuser.me/api/?results=3"` |

## Fun & Random

| API | Description | Rate Limit | Example |
|-----|-------------|-----------|---------|
| [JSONPlaceholder](https://jsonplaceholder.typicode.com) | Fake REST API | Unlimited | `curl "https://jsonplaceholder.typicode.com/posts/1"` |
| [Dog CEO](https://dog.ceo/dog-api) | Random dog images | Unlimited | `curl "https://dog.ceo/api/breeds/image/random"` |
| [Cat Facts](https://catfact.ninja) | Random cat facts | Unlimited | `curl "https://catfact.ninja/fact"` |
| [Bored API](https://www.boredapi.com) | Random activities | Unlimited | `curl "https://www.boredapi.com/api/activity"` |
| [Quotes](https://zenquotes.io) | Random quotes | 5 req/30s | `curl "https://zenquotes.io/api/random"` |

## Security & Intelligence

| API | Description | Auth | Example |
|-----|-------------|------|---------|
| [HIBP Passwords](https://haveibeenpwned.com/API/v3) | Check breached passwords (k-anonymity) | No key | `curl "https://api.pwnedpasswords.com/range/5BAA6"` |
| [RDAP](https://rdap.org) | Domain WHOIS data in JSON | No key | `curl "https://rdap.org/domain/google.com"` |
| [Wayback Machine](https://archive.org/help/wayback_api.php) | Historical website snapshots | No key | `curl "https://archive.org/wayback/available?url=google.com"` |
| [VirusTotal](https://www.virustotal.com) | Scan URLs/files against 70+ AV engines | Free key | 500 lookups/day |
| [Shodan](https://www.shodan.io) | Internet-connected device search | Free key | 100 queries/month |
| [AbuseIPDB](https://www.abuseipdb.com) | Check IP reputation | Free key | 1000 checks/day |
| [WhoisFreaks](https://whoisfreaks.com) | Live + historical domain WHOIS, records back to 1986 | Free key, 500 credits | `curl "https://api.whoisfreaks.com/v2.0/whois/live?format=json&domainName=google.com&apiKey=YOUR_KEY"` |
| [APIFreaks DNS Lookup](https://apifreaks.com/api/dns-lookup) | Live A, AAAA, MX, NS, TXT, SOA, SPF, CNAME records for any hostname | Free key, 10,000 credits | `curl "https://api.apifreaks.com/v1.0/domain/dns/live?host-name=google.com&type=all&apiKey=API-KEY"` |

---

## Contributing

Know a free API not on this list? [Open a PR](https://github.com/Spinov001-art/free-apis-list/pulls)!

Requirements for inclusion:
- No API key, OAuth, or registration needed (or free key with instant signup)
- Must be currently working
- Include rate limits

## Related Projects

- [API Authentication Guide](https://github.com/Spinov001-art/api-authentication-guide) — OAuth, API Keys, Bearer Tokens with Python examples

- [Awesome Web Scraping 2026](https://github.com/Spinov001-art/awesome-web-scraping) — 500+ scraping tools and APIs
- [PubMed Search](https://github.com/Spinov001-art/pubmed-search) — Query 36M+ medical papers
- [LLM Cost Calculator](https://github.com/Spinov001-art/llm-cost-calculator) — Compare AI API costs
- [Prompt Engineering Guide](https://github.com/Spinov001-art/prompt-engineering-guide) — LLM prompt patterns
- [AI Market Research Reports](https://github.com/Spinov001-art/ai-market-research-reports) — Real market data
- [API Rate Limits Guide](https://github.com/Spinov001-art/api-rate-limits-guide) — Every API's rate limits in one place
- [Python Data Pipelines](https://github.com/Spinov001-art/python-data-pipelines) — Copy-paste pipeline templates
- [AI Tools Comparison](https://github.com/Spinov001-art/ai-tools-comparison) — Benchmarks for all AI tools

## Tutorials

- [PyPI Has a Secret JSON API — Analyze Any Python Package](https://dev.to/0012303/pypi-has-a-secret-json-api-analyze-any-python-package-without-installing-it-56io)
- [I Built 51 GitHub Repos in 10 Days — What Got Traffic](https://dev.to/0012303/i-built-51-github-repos-in-10-days-here-is-what-actually-got-traffic-np0)

## Related Projects

- [OpenAlex Research Tools](https://github.com/spinov001-art/openalex-research-tools) — Python scripts for academic research
- [awesome-web-scraping](https://github.com/spinov001-art/awesome-web-scraping) — 77+ data collection tools
- [pypi-package-analyzer](https://github.com/spinov001-art/pypi-package-analyzer) — Analyze Python packages via API
- [Free Security APIs Toolkit](https://github.com/spinov001-art/free-security-apis-toolkit) — HIBP, WHOIS, VirusTotal, Shodan, PyPI scanner
- [GitHub Portfolio Analyzer](https://github.com/spinov001-art/github-portfolio-analyzer) — Analyze developer profiles via API
- [Python Supply Chain Scanner](https://github.com/spinov001-art/python-supply-chain-scanner) — Scan dependencies for risks

## Need Custom API Integration?

I build production API integrations and data pipelines. 79 scrapers on [Apify Store](https://apify.com/knotless_cadence) | 265+ GitHub repos.

**For developers:** Custom API wrapper or data pipeline — $100 flat rate, delivered in 48 hours. Email **spinov001@gmail.com**

**For companies:** Sponsored technical article about your API reaching 100+ developers/week. Pilot rate: $100/article. Email **spinov001@gmail.com**

## License

MIT

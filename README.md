# Upwork Scraper API

Scrape Upwork with a JSON API. This repo has working Python examples for DataGuru's Upwork scraper APIs: Upwork Freelancer Search and Upwork Freelancer Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Upwork APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Upwork Freelancer Search](#upwork-freelancer-search) | Search Upwork freelancers by skill or keyword and get matching talent with names, titles, hourly rates, Job Success Scores, badges, earnings, locations, skills and profile links. | $0.0012 | [https://dataguru.cc/apis/upwork-freelancer-search/](https://dataguru.cc/apis/upwork-freelancer-search/) |
| [Upwork Freelancer Details](#upwork-freelancer-details) | Get an Upwork freelancer's public profile from its URL, including title, overview, hourly rate, Job Success Score, rating, hours and jobs worked, skills, agencies, portfolio and recent work history with client feedback. | $0.0022 | [https://dataguru.cc/apis/upwork-freelancer-details/](https://dataguru.cc/apis/upwork-freelancer-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/upwork-scraper-api.git
cd upwork-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py upwork-freelancer-search
```

## Examples

Every example covers all 2 Upwork APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O upwork.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Upwork Freelancer Search

Search Upwork freelancers by skill or keyword and get matching talent with names, titles, hourly rates, Job Success Scores, badges, earnings, locations, skills and profile links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/upwork/freelancers/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/upwork-freelancer-search/
- Documentation: https://dataguru.cc/documentation/upwork-freelancer-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of freelancers to return (up to 50). Default: `10`. |
| `query` | string | yes | Skill, job title or keywords, e.g. "react developer" |

**Response fields:** `query`, `search_url`, `total_results`, `returned_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/upwork/freelancers/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "react developer"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "search_url": "https://example.com/...",
  "total_results": 0,
  "returned_results": 0,
  "results": [
    {
      "freelancer_id": "1234567890",
      "name": "string",
      "title": "string",
      "url": "https://example.com/...",
      "description": "string",
      "location": {
        "city": "string",
        "state": "string",
        "country": "string",
        "country_code": "string",
        "timezone": "string",
        "display": "string"
      },
      "hourly_rate": 0.0,
      "currency": "USD",
      "job_success_score": 0.0,
      "badge": "string",
      "total_earnings": 0.0,
      "total_hours": 0.0,
      "total_jobs": 0,
      "skills": [
        "string"
      ],
      "portfolio_items": 0,
      "offers_consultations": false,
      "id_verified": false,
      "agency": {
        "name": "string",
        "url": "https://example.com/...",
        "logo": "string"
      },
      "photo": "string",
      "position": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Upwork Freelancer Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Upwork Freelancer Details

Get an Upwork freelancer's public profile from its URL, including title, overview, hourly rate, Job Success Score, rating, hours and jobs worked, skills, agencies, portfolio and recent work history with client feedback.

- Endpoint: `POST https://api.dataguru.cc/api/v1/upwork/freelancers/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/upwork-freelancer-details/
- Documentation: https://dataguru.cc/documentation/upwork-freelancer-details/

The examples find the `profile_url` with [Upwork Freelancer Search](#upwork-freelancer-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Full Upwork freelancer profile URL (e.g. https://www.upwork.com/freelancers/~017036bdae73929f68). |

**Response fields:** `freelancer_id`, `url`, `vanity_name`, `name`, `title`, `description`, `location`, `photo`, `video_url`, `hourly_rate`, `currency`, `job_success_score`, `badge`, `rating`, `total_feedback`, `total_hours`, `total_jobs`, `hourly_jobs`, `fixed_price_jobs`, `hire_again_percentage`, `member_since`, `last_worked_on`, `availability`, `id_verified`, `phone_verified`, `open_to_contract_to_hire`, `skills`, `specialized_profiles`, `categories`, `agencies`, `portfolio_total`, `portfolio`, `work_history`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/upwork/freelancers/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "freelancer_id": "1234567890",
  "url": "https://example.com/...",
  "vanity_name": "string",
  "name": "string",
  "title": "string",
  "description": "string",
  "location": {
    "city": "string",
    "state": "string",
    "country": "string",
    "country_code": "string",
    "timezone": "string",
    "display": "string"
  },
  "photo": "string",
  "video_url": "https://example.com/...",
  "hourly_rate": 0.0,
  "currency": "USD",
  "job_success_score": 0.0,
  "badge": "string",
  "rating": 0.0,
  "total_feedback": 0,
  "total_hours": 0.0,
  "total_jobs": 0,
  "hourly_jobs": 0,
  "fixed_price_jobs": 0,
  "hire_again_percentage": 0.0,
  "member_since": "string",
  "last_worked_on": "string",
  "availability": "string",
  "id_verified": false,
  "phone_verified": false,
  "open_to_contract_to_hire": false,
  "skills": [
    "string"
  ],
  "specialized_profiles": [
    "string"
  ],
  "categories": [
    {
      "group": "string",
      "categories": [
        "string"
      ]
    }
  ],
  "agencies": [
    {
      "name": "string",
      "url": "https://example.com/...",
      "logo": "string",
      "rating": 0.0,
      "total_feedback": 0,
      "badge": "string"
    }
  ],
  "portfolio_total": 0,
  "portfolio": [
    {
      "title": "string",
      "description": "string",
      "thumbnail": "string",
      "project_url": "https://example.com/...",
      "video_url": "https://example.com/...",
      "completion_date": "2026-01-01T12:00:00Z",
      "skills": [
        "string"
      ]
    }
  ],
  "work_history": {
    "completed_total": 0,
    "completed": [
      {
        "title": "string",
        "contract_type": "string",
        "status": "string",
        "started_on": "string",
        "ended_on": "string",
        "total_hours": 0.0,
        "description": "string",
        "client_name": "string",
        "job_url": "https://example.com/...",
        "rating": 0.0,
        "client_feedback": "string",
        "freelancer_response": "string",
        "skills": [
          "string"
        ]
      }
    ],
    "in_progress_total": 0,
    "in_progress": [
      {
        "title": "string",
        "contract_type": "string",
        "status": "string",
        "started_on": "string",
        "ended_on": "string",
        "total_hours": 0.0,
        "description": "string",
        "client_name": "string",
        "job_url": "https://example.com/...",
        "rating": 0.0,
        "client_feedback": "string",
        "freelancer_response": "string",
        "skills": [
          "string"
        ]
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Upwork Freelancer Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).

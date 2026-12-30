# Upwork Scraper API

Scrape Upwork with a JSON API. This repo has working Python examples for DataGuru's Upwork scraper APIs: Upwork Freelancer Search and Upwork Freelancer Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.004 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Upwork APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Upwork Freelancer Search](#upwork-freelancer-search) | Search Upwork freelancers by skill or keyword and get matching talent with names, titles, hourly rates, Job Success Scores, badges, earnings, locations, skills and profile links. | $0.004 | [https://dataguru.cc/apis/upwork-freelancer-search/](https://dataguru.cc/apis/upwork-freelancer-search/) |
| [Upwork Freelancer Details](#upwork-freelancer-details) | Get an Upwork freelancer's public profile from its URL, including title, overview, hourly rate, Job Success Score, rating, hours and jobs worked, skills, agencies, portfolio and recent work history with client feedback. | $0.0045 | [https://dataguru.cc/apis/upwork-freelancer-details/](https://dataguru.cc/apis/upwork-freelancer-details/) |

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
- Price: $0.004 per request ($4.00 per 1,000)
- Rate limit: 100 requests/minute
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
  "query": "react developer",
  "search_url": "https://www.upwork.com/nx/search/talent/?q=react%20developer",
  "total_results": 10000,
  "returned_results": 10,
  "results": [
    {
      "freelancer_id": "~017036bdae73929f68",
      "name": "Anton C.",
      "title": "React Developer Full Stack Developer Front End Developer AI Next.js",
      "url": "https://www.upwork.com/freelancers/antonchuvirau",
      "description": "👋 Hi! My name is Anton. I'm a React Developer, AI Developer specializing in SaaS, AI-powered web applications, and B2B platforms. I have 6+ years of experience delivering 300+ projects for SaaS, AI, and B2B clients. My work also spans Full Stack Developer React Node and Front End Developer work — production-ready code, built for founders shipping SaaS, AI, and B2B products, with a React Developer…",
      "location": {
        "city": "Barcelona",
        "state": "CT",
        "country": "Spain",
        "country_code": null,
        "timezone": "UTC+02:00 Paris, Madrid",
        "display": "Barcelona, Spain"
      },
      "hourly_rate": 35.0,
      "currency": "USD",
      "job_success_score": 95,
      "badge": "Top Rated Plus",
      "total_earnings": 484762.97,
      "total_hours": 5311.2,
      "total_jobs": 82,
      "skills": [
        "CSS",
        "Front-End Development",
        "JavaScript",
        "React",
        "Redux"
      ],
      "portfolio_items": 62,
      "offers_consultations": true,
      "id_verified": true,
      "agency": {
        "name": "UI UX design AI agency with Full Stack development expertise",
        "url": "https://www.upwork.com/agencies/~01ccd29897a8417a59",
        "logo": "https://assets.static-upwork.com/org-logo/1866877082277417651"
      },
      "photo": "https://www.upwork.com/profile-portraits/c1JWZUlYsYGo510411iBeZ2fkvvvnPX9ODDumBL4kN0F6y88edlt74CvhdkXFtAe14",
      "position": 1
    },
    {
      "freelancer_id": "~01d426ea7e1bbb0876",
      "name": "Amaltas S.",
      "title": "Fullstack React Developer | React Developer, Next.js, AI SaaS, Node.js",
      "url": "https://www.upwork.com/freelancers/~01d426ea7e1bbb0876",
      "description": "I build high-quality web applications, SaaS platforms, and AI-powered products that help businesses launch, modernize, and scale.\n\nI am a Top Rated Plus Upwork freelancer with 10+ years of software development experience, 6,000+ hours delivered, a 100% Job Success Score, and $100K+ in Upwork earnings.\n\nMy core strength is React and Next.js development, backed by full-stack experience across…",
      "location": {
        "city": "Mohali",
        "state": "PUNJAB",
        "country": "India",
        "country_code": null,
        "timezone": "UTC+05:30 Mumbai, Kolkata, Chennai, New Delhi",
        "display": "Mohali, India"
      },
      "hourly_rate": 20.0,
      "currency": "USD",
      "job_success_score": 100,
      "badge": "Top Rated Plus",
      "total_earnings": 126166.56,
      "total_hours": 7462.0,
      "total_jobs": 12,
      "skills": [
        "CSS",
        "Front-End Development",
        "JavaScript",
        "React",
        "Redux"
      ],
      "portfolio_items": 9,
      "offers_consultations": true,
      "id_verified": true,
      "agency": {
        "name": "Talentegia Technologies Pvt. Ltd.",
        "url": "https://www.upwork.com/agencies/~01559cda955b6ac18a",
        "logo": "https://assets.static-upwork.com/org-logo/425249375254638592"
      },
      "photo": "https://www.upwork.com/profile-portraits/c1JY4JHRrPYei5Ui0yFSzHxEZqnesIbBRhXeS0Y1I-LXyHK5F1OH4XyZkfxl74bGS9",
      "position": 4
    },
    {
      "freelancer_id": "~01e631c0abf38bdab9",
      "name": "Vladislav S.",
      "title": "React Developer | Full Stack Developer React Node & Frontend React",
      "url": "https://www.upwork.com/freelancers/~01e631c0abf38bdab9",
      "description": "🔥 Driving Real Results with React & Full Stack Development 🔥\n\n🏆 10+ years of experience\n🚀 60+ completed projects\n💸 $10M+ generated for clients\n⭐ Apps with 24,000+ active users\n\nI’m a Senior Full Stack React Developer with 10+ years of experience building scalable web applications. As a React / Next.js / Node.js develoepr I’ve delivered 60+ projects across SaaS, marketplaces, healthcare, fintech…",
      "location": {
        "city": "Zaporizhzhya",
        "state": "ZAPORIZHIA OBLAST",
        "country": "Ukraine",
        "country_code": null,
        "timezone": "UTC+02:00 Athens, Helsinki, Istanbul",
        "display": "Zaporizhzhya, Ukraine"
      },
      "hourly_rate": 25.0,
      "currency": "USD",
      "job_success_score": 100,
      "badge": "Top Rated Plus",
      "total_earnings": 223340.56,
      "total_hours": 8708.0,
      "total_jobs": 43,
      "skills": [
        "Front-End Development",
        "JavaScript",
        "React",
        "TypeScript",
        "Node.js"
      ],
      "portfolio_items": 12,
      "offers_consultations": false,
      "id_verified": true,
      "agency": {
        "name": "Golden Team Soft",
        "url": "https://www.upwork.com/agencies/~012634613a83fd22a6",
        "logo": "https://assets.static-upwork.com/org-logo/425230276252471296"
      },
      "photo": "https://www.upwork.com/profile-portraits/c1sKybQ5Bm4Q0qpKrXntLDiXLNQK1DhwtfhWytwVgU-F8XePBzczAXRS47rEVQgNbG",
      "position": 5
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
- Price: $0.0045 per successful request ($4.50 per 1,000)
- Rate limit: 100 requests/minute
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
  "freelancer_id": "~017036bdae73929f68",
  "url": "https://www.upwork.com/freelancers/antonchuvirau",
  "vanity_name": "antonchuvirau",
  "name": "Anton C.",
  "title": "React Developer Full Stack Developer Front End Developer AI Next.js",
  "description": "👋 Hi! My name is Anton. I'm a React Developer, AI Developer specializing in SaaS, AI-powered web applications, and B2B platforms. I have 6+ years of experience delivering 300+ projects for SaaS, AI, and B2B clients. My work also spans Full Stack Developer React Node and Front End Developer work — production-ready code, built for founders shipping SaaS, AI, and B2B products, with a React Developer…",
  "location": {
    "city": "Barcelona",
    "state": "CT",
    "country": "Spain",
    "country_code": "ES",
    "timezone": "UTC+02:00 Paris, Madrid",
    "display": "Barcelona, Spain"
  },
  "photo": "https://www.upwork.com/profile-portraits/c1JWZUlYsYGo510411iBeZ2fkvvvnPX9ODDumBL4kN0F7_b2ek4oglGuqbXB1fHqfg",
  "video_url": "https://youtu.be/bTEiNovtqV8",
  "hourly_rate": 35,
  "currency": "USD",
  "job_success_score": 95,
  "badge": "Top Rated Plus",
  "rating": 4.86,
  "total_feedback": 62,
  "total_hours": 5311.2,
  "total_jobs": 79,
  "hourly_jobs": 51,
  "fixed_price_jobs": 31,
  "hire_again_percentage": 90,
  "member_since": "2015-11-02T18:13:48Z",
  "last_worked_on": "2026-12-13T00:00:00.000Z",
  "availability": "More than 30 hrs/week",
  "id_verified": true,
  "phone_verified": true,
  "open_to_contract_to_hire": true,
  "skills": [
    "React",
    "Node.js",
    "CSS",
    "Front-End Development",
    "JavaScript"
  ],
  "specialized_profiles": [
    "Front-End Development",
    "Full Stack Development"
  ],
  "categories": [
    {
      "group": "Web, Mobile & Software Dev",
      "categories": [
        "Desktop Application Development",
        "Web & Mobile Design",
        "Ecommerce Development",
        "Web Development",
        "Mobile Development"
      ]
    },
    {
      "group": "IT & Networking",
      "categories": [
        "ERP/CRM Software"
      ]
    },
    {
      "group": "Data Science & Analytics",
      "categories": [
        "AI & Machine Learning"
      ]
    }
  ],
  "agencies": [
    {
      "name": "UI UX design AI agency with Full Stack development expertise",
      "url": "https://www.upwork.com/agencies/~01ccd29897a8417a59",
      "logo": "https://assets.static-upwork.com/org-logo/1866877082277417651",
      "rating": 4.767184951,
      "total_feedback": 59,
      "badge": "Top Rated Plus"
    }
  ],
  "portfolio_total": 62,
  "portfolio": [
    {
      "title": "Full Stack Developer | React Native | AI Developer | SaaS | Next.js",
      "description": "A nightlife startup needed a mobile app for finding events: a home screen with search, filters, and dated event cards. I have worked over 5,000 Upwork hours, and about 70% of my clients hire me again; I built it as a React Developer with TypeScript, Redux, and Node.js. React Native App Developer screens stay smooth, a React Developer Firebase backend handles sign-in, and a React Next JS Developer…",
      "thumbnail": "https://www.upwork.com/att/download/portfolio/persons/uid/661244835734204416/profile/projects/files/fd7708b5-bd12-4263-baec-502d717eabcd",
      "project_url": null,
      "video_url": null,
      "completion_date": null,
      "skills": []
    },
    {
      "title": "Full Stack Developer AI Developer Marketplace React Developer Next.js",
      "description": "A shoe brand needed an online store: a mobile catalog with filters, plus a product page with sizes, colors, and an Add to bag button. In over 6 years, I have shipped over 70 projects; my React Developer build paired Next.js with Responsive Design, Bootstrap, and Web Design for the storefront. Front End Developer React galleries stay crisp; Python Full Stack Developer catalog sync, Full Stack…",
      "thumbnail": "https://www.upwork.com/att/download/portfolio/persons/uid/661244835734204416/profile/projects/files/25e67ae3-2f27-41cb-9191-1322a32fd426",
      "project_url": null,
      "video_url": null,
      "completion_date": null,
      "skills": []
    },
    {
      "title": "Full Stack Developer | React Developer AI | MCP RAG | Next.js Node.js",
      "description": "A grower needed a zone dashboard: irrigation flow, pumps, sensor alerts, and a zones table with climate and soil moisture. My AI coding workflow cuts costs by about 20% and speeds delivery by about 30%; my React Developer work covered Next.js, Node.js, Redux, MongoDB, and Front-End Development. Front End Developer React maps stay live; Full Stack Developer React Node sensor services, Full Stack…",
      "thumbnail": "https://www.upwork.com/att/download/portfolio/persons/uid/661244835734204416/profile/projects/files/19ce1da3-ada9-4b51-815a-bfd261013ad0",
      "project_url": null,
      "video_url": null,
      "completion_date": null,
      "skills": []
    }
  ],
  "work_history": {
    "completed_total": 76,
    "completed": [
      {
        "title": "Front End Developer | React Full Stack Developer | AI React Developer | SaaS",
        "contract_type": "fixed",
        "status": "closed",
        "started_on": "2026-09-24T16:35:08.594Z",
        "ended_on": "2026-09-28T12:21:22.892Z",
        "total_hours": null,
        "description": "We're hiring a Front End Developer for a 1-month project on our growing SaaS platform. Great fit for a React Full Stack Developer or an AI React Developer who enjoys a structured, design-driven workflow rather than ambiguous, open-ended tasks.\n\nHow we work: backend engineers finish their part first, then I design the UI in Figma (using Figma MCP) and create a detailed Front End ticket in Jira…",
        "client_name": null,
        "job_url": null,
        "rating": 5,
        "client_feedback": null,
        "freelancer_response": "It was pleasure to work with you. In case you need a Front End Developer | React Full Stack Developer | AI React Developer | SaaS. Feel free to reach me out",
        "skills": [
          "Vue.js",
          "Responsive Design",
          "React",
          "Node.js",
          "CSS"
        ]
      },
      {
        "title": "React Developer / Full Stack Developer or Front End Developer React for Website development",
        "contract_type": "fixed",
        "status": "closed",
        "started_on": "2026-09-01T18:03:45.484Z",
        "ended_on": "2026-09-18T21:21:58.025Z",
        "total_hours": null,
        "description": "React Developer / Full Stack Developer or Front End Developer React for Website development",
        "client_name": null,
        "job_url": null,
        "rating": 5,
        "client_feedback": null,
        "freelancer_response": "Thank you for 5 stars. I really appreciate! Looking forward to working with you again on new tasks where you need assistance of a React Developer / Full Stack Developer or Front End Developer React",
        "skills": []
      }
    ],
    "in_progress_total": 3,
    "in_progress": [
      {
        "title": "React Full Stack Developer for AI SaaS",
        "contract_type": "hourly",
        "status": "active",
        "started_on": "2026-10-20T16:49:39.510Z",
        "ended_on": null,
        "total_hours": 18,
        "description": "We are looking for an experienced React Developer and Full Stack Developer to join UX MIND\non a long-term, hourly basis. Our focus is AI Next.js SaaS products: modern web platforms\nwith AI-powered features, subscription billing and data-rich dashboards.\nAbout the project\nYou will build and extend a SaaS platform with AI-driven workflows (assistants, insights,\nautomation). The stack is Next.js…",
        "client_name": "Taylor S.",
        "job_url": "https://www.upwork.com/jobs/~022112372101313236203",
        "rating": null,
        "client_feedback": null,
        "freelancer_response": null,
        "skills": [
          "JavaScript",
          "React",
          "HTML5",
          "jQuery",
          "Node.js"
        ]
      },
      {
        "title": "Next.js & React.js Developer for B2B E-commerce MVP",
        "contract_type": "fixed",
        "status": "active",
        "started_on": "2026-07-28T17:04:03.066Z",
        "ended_on": null,
        "total_hours": null,
        "description": "We are building a high-performance B2B marketing and content platform for a make-to-order manufacturing company.\n\nWhile the ordering process is handled externally through a SAAS solution, the website itself must act as a lead-generation and content 'machine'.\n\nProject Scope & Tech Stack:\nWe want to start fast with a focused MVP consisting of the core marketing pages, a component library, and a…",
        "client_name": "Laurent V.",
        "job_url": "https://www.upwork.com/jobs/~022065807488617219571",
        "rating": null,
        "client_feedback": null,
        "freelancer_response": null,
        "skills": [
          "Next.js",
          "Tailwind CSS",
          "API Integration",
          "React",
          "TypeScript"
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).

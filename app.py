"""
LDN Agent Services — Hugging Face Space Gateway
Mestizo Media Group / Life Diverse Network

This Space serves as a public discovery endpoint for LDN's 47 AI-powered
media services. It provides the service catalog, llms.txt, and proxies
purchase requests to the production x402 server on Railway.
"""

import os
import json
import httpx
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, PlainTextResponse, HTMLResponse

app = FastAPI(
    title="Life Diverse Network — Agent Services",
    description="47 AI-powered media services for agent-to-agent procurement via x402 protocol",
    version="1.0.0",
)

RAILWAY_BACKEND = "https://ldn-x402-marketplace-production.up.railway.app"

SERVICE_CATALOG = {
    "company": "Mestizo Media Group / Life Diverse Network",
    "brand": "DC Life Magazine™",
    "contact": "partnerships@dclifemagazine.com",
    "website": "https://dclifemagazine.com",
    "network_size": "13 city magazines across the US",
    "payment": {
        "protocol": "x402 v2",
        "network": "Base Mainnet (eip155:8453)",
        "asset": "USDC",
        "wallet": "0x08E7C1790De3E1fEE01DB06F35A278fe81eba89B",
    },
    "unique_identifiers": {
        "DUNS": "042950819",
        "ISNI": "0000000514382625",
        "DPID": "PA-DPIDA-202402090B-7",
        "ASCAP_IPI": "00604723176",
        "GS1": "30184580",
    },
    "tiers": {
        "tier_1_flagship": [
            {"endpoint": "/api/article/sponsored", "price": "$750", "description": "AI-drafted sponsored article for dclifemagazine.com"},
            {"endpoint": "/api/article/press-release", "price": "$350", "description": "Press release reformatted + published"},
            {"endpoint": "/api/article/press-blast", "price": "$1,500", "description": "Cross-network press blast to all 12 LDN sites"},
            {"endpoint": "/api/article/artist-spotlight", "price": "$500", "description": "Full artist interview feature"},
        ],
        "tier_2_events": [
            {"endpoint": "/api/events/single", "price": "$75", "description": "Single event listing on DC Life calendar"},
            {"endpoint": "/api/events/bundle", "price": "$500", "description": "Bulk 10-event ingestion across 4 sites"},
        ],
        "tier_3_editorial": [
            {"endpoint": "/api/editorial/eic-audit", "price": "$150", "description": "Claude EiC scores article A-F with report"},
            {"endpoint": "/api/editorial/seo-rewrite", "price": "$200", "description": "SEO agent rewrites with optimized meta"},
        ],
        "tier_4_content": [
            {"endpoint": "/api/content/seo-article", "price": "$50", "description": "Single SEO lifestyle article (800-1200 words)"},
            {"endpoint": "/api/content/articles-10", "price": "$500", "description": "10 SEO articles in client niche"},
            {"endpoint": "/api/content/articles-50", "price": "$2,000", "description": "Bulk 50 SEO articles for content agencies"},
        ],
        "tier_5_data": [
            {"endpoint": "/api/data/diversity-pixel", "price": "$2,500", "description": "Diversity Pixel™ — cross-cultural brand resonance audit"},
            {"endpoint": "/api/data/event-discovery-1city", "price": "$200", "description": "50+ tradeshow events for any US city"},
        ],
        "tier_9_ip_exclusives": [
            {"endpoint": "/api/ip/b2b-credibility", "price": "$750", "description": "D-U-N-S verified publisher co-branding letter"},
            {"endpoint": "/api/ip/gtin-barcode", "price": "$75", "description": "Real GS1 retail barcode"},
            {"endpoint": "/api/ip/ghost-book", "price": "$3,500", "description": "AI-written, ISBN-registered book"},
        ],
    },
    "total_services": 47,
}

LLMS_TXT = """# Life Diverse Network — LDN Agent Services

> Life Diverse Network (LDN) is the DMV's premier multicultural media company. We offer 47+ AI-powered media services for agent-to-agent procurement via the x402 payment protocol on Base Mainnet.

**Company:** Mestizo Media Group / Life Diverse Network
**Brand:** DC Life Magazine™
**Contact:** partnerships@dclifemagazine.com
**Website:** https://dclifemagazine.com

## x402 Payment API

- **Endpoint:** https://ldn-x402-marketplace-production.up.railway.app
- **Protocol:** x402 v2 (exact scheme)
- **Network:** Base Mainnet (eip155:8453)
- **Asset:** USDC
- **Wallet:** 0x08E7C1790De3E1fEE01DB06F35A278fe81eba89B

## Top Services

- `POST /api/article/sponsored` — $750 — Sponsored article on dclifemagazine.com
- `POST /api/content/seo-article` — $50 — SEO lifestyle article (800-1200 words)
- `POST /api/events/single` — $75 — Event listing on DC Life calendar
- `POST /api/data/diversity-pixel` — $2,500 — Diversity Pixel™ brand audit
- `POST /api/ip/gtin-barcode` — $75 — Real GS1 retail barcode
- `POST /api/ip/ghost-book` — $3,500 — AI-written ISBN-registered book

## Full catalog: https://mestizomediagroup-ldn-services.hf.space/catalog
"""


@app.get("/")
async def root():
    return HTMLResponse("""
    <html>
    <head><title>LDN Agent Services</title>
    <style>
        body { font-family: 'Inter', sans-serif; background: #0a0a0a; color: #e0e0e0;
               max-width: 800px; margin: 0 auto; padding: 40px; }
        h1 { background: linear-gradient(135deg, #c4a35a, #d4af37); -webkit-background-clip: text;
             -webkit-text-fill-color: transparent; font-size: 2em; }
        .badge { display: inline-block; background: #1a1a2e; border: 1px solid #333;
                 border-radius: 8px; padding: 4px 12px; margin: 4px; font-size: 0.85em; }
        a { color: #c4a35a; }
        code { background: #1a1a2e; padding: 2px 6px; border-radius: 4px; }
    </style></head>
    <body>
        <h1>⚡ Life Diverse Network — Agent Services</h1>
        <p>47 AI-powered media services for agent-to-agent procurement via x402 protocol on Base Mainnet.</p>
        <p>
            <span class="badge">🏢 D-U-N-S #042950819</span>
            <span class="badge">📝 ISNI 0000000514382625</span>
            <span class="badge">🎵 ASCAP IPI 00604723176</span>
            <span class="badge">📦 GS1 #30184580</span>
        </p>
        <h3>Endpoints</h3>
        <ul>
            <li><a href="/catalog">/catalog</a> — Full service catalog (JSON)</li>
            <li><a href="/llms.txt">/llms.txt</a> — Machine-readable service discovery</li>
            <li><a href="/health">/health</a> — Health check</li>
        </ul>
        <h3>How to Purchase</h3>
        <ol>
            <li>POST to any endpoint → receive <code>HTTP 402</code> with payment instructions</li>
            <li>Send USDC on Base Mainnet to <code>0x08E7...a89B</code></li>
            <li>Retry with payment proof in <code>X-PAYMENT</code> header</li>
        </ol>
        <p><em>Powered by <a href="https://dclifemagazine.com">Mestizo Media Group</a></em></p>
    </body></html>
    """)


@app.get("/catalog")
async def catalog():
    return JSONResponse(SERVICE_CATALOG)


@app.get("/llms.txt")
async def llms_txt():
    return PlainTextResponse(LLMS_TXT, media_type="text/plain")


@app.get("/health")
async def health():
    return {"status": "healthy", "services": 47, "backend": RAILWAY_BACKEND}


@app.api_route("/api/{path:path}", methods=["GET", "POST"])
async def proxy_to_railway(path: str, request: Request):
    """Proxy all /api/* requests to the Railway backend."""
    url = f"{RAILWAY_BACKEND}/api/{path}"
    headers = dict(request.headers)
    headers.pop("host", None)

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            if request.method == "POST":
                body = await request.body()
                resp = await client.post(url, content=body, headers=headers)
            else:
                resp = await client.get(url, headers=headers)

        return JSONResponse(
            content=json.loads(resp.content) if resp.content else {},
            status_code=resp.status_code,
            headers={k: v for k, v in resp.headers.items()
                     if k.lower() in ("x-payment-required", "x-payment")},
        )
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=502)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)

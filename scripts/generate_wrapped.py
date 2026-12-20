"""Generate a richly illustrated, editorial-modern GitHub Profile README suite for Devian Wahyu (@Peds).

Design direction: Creative Quant Studio (Warm Editorial x Product Mockups x Isometric 3D x Pixel-Craft)
  - Rich, lively, balanced visual composition on seamless GitHub Dark (#0D1117).
  - Features:
      * Layered editorial Hero poster with collage UI window, tilted stickers, blueprint ticks,
        halftone dots, pixel coffee mug, activity ticker tape, and real weekly OHLC-style candles.
      * Tactile keycap social dock (each button independently clickable).
      * True 3D Isometric Contribution Skyline extruded from real daily GitHub commits
        + peak beacon + monthly rhythm equalizer.
      * Bespoke illustrated mini-UI mockup cards for all 5 featured repositories
        (Meridian dashboard, PEDS terminal + corr matrix, Surorejo civic APBDes portal,
         Portfolio bento + holographic lanyard, Final UI component stack).
      * Scaled Bento Treemap for stack allocation (with watermark glyphs)
        + collectible enamel-pin Milestone shelf.
      * Research Scope Orbital Radar map + clickable ORCID stamp + styled footer bar.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import math
import os
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
USERNAME = os.environ.get("GITHUB_USER", "devianwahyu137-ux")
YEAR = int(os.environ.get("WRAPPED_YEAR", "2026"))
OUT_DIR = Path("wrapped/cards")

GRAPHQL_URL = "https://api.github.com/graphql"

# ==========================================================
# PROFILE CONFIG (Public, English, Privacy-Safe)
# ==========================================================
DISPLAY_NAME = os.environ.get("DISPLAY_NAME", "Devian Wahyu")
HANDLE_TAG = os.environ.get("HANDLE_TAG", "Peds")
LOCATION_LABEL = os.environ.get("LOCATION_LABEL", "YOGYA · 7.8°S")
ROLE_LINE = "B.Mgmt (Finance) @ UGM '27"
SHORT_LINE = "Markets, quant research & web craft."
DOMAIN_TEXT = "DEVIANWAHYU.SPACE"
ORCID_ID = "0009-0008-5590-3836"

# Curated vibrant yet refined palette
BG = "#0D1117"
INK = "#0F1219"
PANEL = "#151923"
PANEL_2 = "#1C2130"
LINE = "#2A3142"
CREAM = "#F5EFE4"
CREAM_MUTED = "#B8B2A6"
MUTED = "#8B94A7"

MINT = "#2EE59D"       # Bullish emerald
CORAL = "#FF5E7E"      # Bearish coral-rose
ORANGE = "#FF7A3D"     # Energetic tangerine
AMBER = "#FFC145"      # Warm solar gold
INDIGO = "#7C7BFF"     # Modern electric periwinkle
CYAN = "#38BDF8"       # Crisp sky cyan
LILAC = "#B794F6"      # Soft violet

LANG_COLORS = {
    "TypeScript": ("#2F6FD6", "#1D4A96"),
    "Jupyter Notebook": ("#F07136", "#B54A1C"),
    "JavaScript": ("#F0BD3A", "#B58918"),
    "Python": ("#28C789", "#18885C"),
    "HTML": ("#F05A76", "#A9334B"),
    "CSS": ("#7C7BFF", "#4E4EC4"),
    "SQL": ("#38BDF8", "#1F80B0"),
    "Other": ("#5B6478", "#3D4454"),
}

FONT_SANS = "'Inter', 'Plus Jakarta Sans', 'Helvetica Neue', 'Segoe UI', system-ui, -apple-system, sans-serif"
FONT_MONO = "'JetBrains Mono', 'SF Mono', 'DejaVu Sans Mono', Menlo, ui-monospace, monospace"

MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# Collectible milestone pins (year, headline, short_sub, bg_color, ink_color, icon)
PINS = [
    ("2026", "TOP 4 / 800", "PIDI BI Hackathon", MINT, INK, "trophy"),
    ("2026", "TOP 80", "FEKDI · NEMOS", AMBER, INK, "spark"),
    ("2026", "SILVER MEDAL", "TRACTION OU Trading", INDIGO, "#FFFFFF", "medal"),
    ("2026", "NAT. FINALIST", "Beyond BP · UC", CORAL, "#FFFFFF", "star"),
    ("2025", "1ST PLACE", "UGM BMC Pitching", CREAM, INK, "crown"),
]

RESEARCH_NODES = [
    ("ASSET PRICING", 132, 82, AMBER),
    ("TAIL RISK", 342, 74, CORAL),
    ("MICROSTRUCTURE", 96, 152, CYAN),
    ("ML ROBUSTNESS", 374, 152, MINT),
    ("TX COSTS", 142, 222, INDIGO),
    ("MACRO POLICY", 334, 220, ORANGE),
]

LINK_KEYS = [
    ("portfolio", "PORTFOLIO", AMBER, "globe", 112),
    ("linkedin", "LINKEDIN", CYAN, "in", 102),
    ("orcid", "ORCID", "#A6CE39", "id", 84),
    ("substack", "SUBSTACK", ORANGE, "bookmark", 106),
    ("medium", "MEDIUM", CREAM, "doc", 94),
    ("x", "X", CREAM, "x", 54),
    ("youtube", "YOUTUBE", CORAL, "play", 100),
]

PROJECTS = [
    {"slug": "meridian", "repo": "meridian-market-intelligence", "ticker": "MRDN", "title": "Meridian Market Intelligence", "tag": "QUANT DASHBOARD", "wide": True},
    {"slug": "peds-terminal", "repo": "peds-terminal", "ticker": "PEDS", "title": "PEDS Terminal DSS", "tag": "DECISION SUPPORT", "wide": False},
    {"slug": "beranda-surorejo", "repo": "beranda-surorejo", "ticker": "SRRJ", "title": "Portal Desa Surorejo", "tag": "CIVIC APBDES PORTAL", "wide": False},
    {"slug": "peds-portfolio", "repo": "peds-portfolio", "ticker": "PORT", "title": "Devian Portfolio", "tag": "DEVIANWAHYU.SPACE", "wide": False},
    {"slug": "peds-final", "repo": "peds-final", "ticker": "FINL", "title": "Peds Final Build", "tag": "UI COMPONENT SYSTEM", "wide": False},
]

QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    name
    login
    followers { totalCount }
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
    repositories(
      first: 100
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
      orderBy: { field: STARGAZERS, direction: DESC }
    ) {
      totalCount
      nodes {
        name
        description
        stargazerCount
        forkCount
        primaryLanguage { name color }
        languages(first: 8, orderBy: { field: SIZE, direction: DESC }) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
  }
}
"""


def esc(val: Any) -> str:
    return html.escape(str(val), quote=True)


def fetch_github_data() -> dict[str, Any]:
    if not GITHUB_TOKEN:
        raise RuntimeError("GITHUB_TOKEN is not set.")
    payload = json.dumps(
        {
            "query": QUERY,
            "variables": {
                "login": USERNAME,
                "from": f"{YEAR}-01-01T00:00:00Z",
                "to": f"{YEAR}-12-31T23:59:59Z",
            },
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": f"{USERNAME}-creative-profile",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"GitHub API HTTP {exc.code}: {exc.read().decode('utf-8', 'ignore')}") from exc
    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")
    return data["data"]["user"]


def compute_metrics(user: dict[str, Any]) -> dict[str, Any]:
    cal = user["contributionsCollection"]["contributionCalendar"]
    total = int(cal["totalContributions"])
    restricted = int(user["contributionsCollection"].get("restrictedContributionsCount", 0))

    day_map: dict[dt.date, int] = {}
    today_utc = dt.datetime.now(dt.timezone.utc).date()
    cutoff = min(today_utc, dt.date(YEAR, 12, 31))

    for week in cal["weeks"]:
        for day in week["contributionDays"]:
            d = dt.date.fromisoformat(day["date"])
            if d.year == YEAR:
                day_map[d] = int(day["contributionCount"])

    days = sorted(day_map.items(), key=lambda x: x[0])
    monthly = [0] * 12
    weekday_counts: Counter[int] = Counter()
    active_days = 0
    for d, cnt in days:
        monthly[d.month - 1] += cnt
        if cnt > 0:
            active_days += 1
            weekday_counts[d.weekday()] += cnt

    days_upto = [(d, cnt) for d, cnt in days if d <= cutoff] or days or [(dt.date(YEAR, 1, 1), 0)]

    bucket_n = 20
    chunk = max(1, math.ceil(len(days_upto) / bucket_n))
    candles = []
    cum = 0
    for i in range(0, len(days_upto), chunk):
        sl = days_upto[i : i + chunk]
        vals = [c for _, c in sl]
        delta = sum(vals)
        cum += delta
        candles.append((sl[0][0], delta, max(vals), cum))

    longest_streak = 0
    run = 0
    for _, cnt in days_upto:
        if cnt > 0:
            run += 1
            longest_streak = max(longest_streak, run)
        else:
            run = 0

    current_streak = 0
    idx = len(days_upto) - 1
    if idx >= 0 and days_upto[idx][0] == today_utc and days_upto[idx][1] == 0:
        idx -= 1
    while idx >= 0 and days_upto[idx][1] > 0:
        current_streak += 1
        idx -= 1

    best_m = max(range(12), key=lambda i: monthly[i])
    best_d = max(weekday_counts, key=lambda k: weekday_counts[k]) if weekday_counts else 0
    peak_date, peak_cnt = max(days_upto, key=lambda x: x[1])

    repos = user["repositories"]["nodes"]
    pub_repos = int(user["repositories"]["totalCount"])
    total_stars = sum(int(r["stargazerCount"]) for r in repos)
    repo_map = {r["name"]: r for r in repos}

    lang_sizes: defaultdict[str, int] = defaultdict(int)
    for r in repos:
        for e in r["languages"]["edges"]:
            lang_sizes[e["node"]["name"]] += int(e["size"])

    total_b = sum(lang_sizes.values()) or 1
    sorted_l = sorted(lang_sizes.items(), key=lambda kv: kv[1], reverse=True)
    top_langs = []
    if len(sorted_l) <= 5:
        for name, sz in sorted_l:
            c1, c2 = LANG_COLORS.get(name, LANG_COLORS["Other"])
            top_langs.append({"name": name, "pct": round(sz * 100 / total_b, 1), "c1": c1, "c2": c2})
    else:
        shown = 0
        for name, sz in sorted_l[:4]:
            shown += sz
            c1, c2 = LANG_COLORS.get(name, LANG_COLORS["Other"])
            top_langs.append({"name": name, "pct": round(sz * 100 / total_b, 1), "c1": c1, "c2": c2})
        rest = total_b - shown
        if rest > 0:
            c1, c2 = LANG_COLORS["Other"]
            top_langs.append({"name": "Other", "pct": round(rest * 100 / total_b, 1), "c1": c1, "c2": c2})
    if top_langs:
        drift = round(100.0 - sum(x["pct"] for x in top_langs), 1)
        top_langs[-1]["pct"] = round(max(0.0, top_langs[-1]["pct"] + drift), 1)

    return {
        "total": total,
        "restricted": restricted,
        "day_map": day_map,
        "monthly": monthly,
        "candles": candles,
        "active_days": active_days,
        "longest_streak": longest_streak,
        "current_streak": current_streak,
        "best_month_name": MONTH_NAMES[best_m],
        "best_month_val": monthly[best_m],
        "best_day_name": DAY_NAMES[best_d],
        "best_day_val": weekday_counts[best_d] if weekday_counts else 0,
        "peak_date": peak_date,
        "peak_cnt": peak_cnt,
        "total_stars": total_stars,
        "public_repos": pub_repos,
        "top_langs": top_langs,
        "repo_map": repo_map,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }


def _pixel_p(x: float, y: float, s: float = 3.0) -> str:
    pts = [
        (0, 0, AMBER), (1, 0, AMBER), (2, 0, ORANGE), (3, 0, MINT),
        (0, 1, AMBER), (2, 1, ORANGE), (3, 1, MINT),
        (0, 2, AMBER), (1, 2, MINT), (2, 2, MINT),
        (0, 3, ORANGE),
    ]
    g = s + 0.9
    return "".join(f'<rect x="{x + c * g:.1f}" y="{y + r * g:.1f}" width="{s:.1f}" height="{s:.1f}" rx="0.6" fill="{col}"/>' for c, r, col in pts)


def _spark_star(cx: float, cy: float, r: float, fill: str, opacity: float = 1.0) -> str:
    ri = r * 0.28
    return (
        f'<path d="M {cx:.1f} {cy - r:.1f} L {cx + ri:.1f} {cy - ri:.1f} '
        f'L {cx + r:.1f} {cy:.1f} L {cx + ri:.1f} {cy + ri:.1f} '
        f'L {cx:.1f} {cy + r:.1f} L {cx - ri:.1f} {cy + ri:.1f} '
        f'L {cx - r:.1f} {cy:.1f} L {cx - ri:.1f} {cy - ri:.1f} Z" '
        f'fill="{fill}" opacity="{opacity}"/>'
    )


def render_hero(m: dict[str, Any]) -> str:
    """Rich, modern, lively editorial collage Hero Poster (900 x 366 px)."""
    w, h = 900, 366

    c_data = m["candles"][-14:] if m["candles"] else [(dt.date(YEAR, 1, 1), 0, 0, 0)]
    max_d = max([c[1] for c in c_data] + [1])
    max_c = max([c[3] for c in c_data] + [1])
    cx0, cy0, cw, ch = 516, 154, 310, 86
    slot = cw / max(1, len(c_data))
    candle_parts = []
    ma_pts = []
    prev = 0
    for i, (_, dlt, hi, cum_v) in enumerate(c_data):
        mx = cx0 + i * slot + slot / 2
        bw = max(8.0, slot * 0.56)
        bh = max(4.0, (dlt / max_d) * (ch * 0.66))
        top_y = cy0 + ch - bh
        wick_y = max(cy0 + 2, top_y - min(14.0, (hi / max(1, max_d)) * 22.0))
        if dlt == 0:
            col = "#364056"
        elif dlt >= prev:
            col = MINT
        else:
            col = CORAL
        candle_parts.append(
            f'<line x1="{mx:.1f}" y1="{wick_y:.1f}" x2="{mx:.1f}" y2="{cy0 + ch:.1f}" stroke="{col}" stroke-width="1.5" opacity="0.8"/>'
            f'<rect x="{mx - bw / 2:.1f}" y="{top_y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" fill="{col}"/>'
        )
        ly = cy0 + ch - (cum_v / max_c) * (ch - 8)
        ma_pts.append((mx, ly))
        prev = dlt
    line_d = " ".join(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}" for i, (x, y) in enumerate(ma_pts))
    area_d = f"{line_d} L {ma_pts[-1][0]:.1f} {cy0 + ch:.1f} L {ma_pts[0][0]:.1f} {cy0 + ch:.1f} Z"
    lx_end, ly_end = ma_pts[-1]

    lead_lang = m["top_langs"][0]["name"].upper() if m["top_langs"] else "TYPESCRIPT"
    tape = (
        f"★ {YEAR} EDITION  ·  {m['total']:,} COMMITS  ·  {m['active_days']} ACTIVE DAYS  ·  "
        f"PEAK {esc(m['best_month_name'].upper())} ({m['best_month_val']})  ·  {m['public_repos']} REPOS  ·  "
        f"{esc(lead_lang)}  ·  UGM &#39;27  ·  DEVIANWAHYU.SPACE ★"
    )
    scope_txt = "PUB + PRIV" if m["restricted"] > 0 else "PUBLIC"

    ticks = []
    for x in range(30, w - 20, 22):
        th = 7 if (x - 30) % 110 == 0 else 3.5
        ticks.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{th}" stroke="{CREAM}" stroke-opacity="0.22" stroke-width="1"/>')

    mug = (
        '<g transform="translate(358,252)">'
        '<rect x="2" y="10" width="22" height="20" rx="4" fill="#F5EFE4"/>'
        '<rect x="22" y="14" width="6" height="10" rx="2.5" fill="none" stroke="#F5EFE4" stroke-width="2.6"/>'
        '<rect x="6" y="14" width="14" height="5" rx="1.5" fill="#7C4F2B"/>'
        '<path d="M8 6 Q10 2 8 0 M14 6 Q16 2 14 0" fill="none" stroke="#FFC145" stroke-width="1.6" stroke-linecap="round"/>'
        '</g>'
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(DISPLAY_NAME)} Creative Studio Hero">
  <defs>
    <linearGradient id="heroBase" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#171C36"/>
      <stop offset="48%" stop-color="#121622"/>
      <stop offset="100%" stop-color="#191624"/>
    </linearGradient>
    <radialGradient id="glowIndigo" cx="12%" cy="18%" r="48%">
      <stop offset="0%" stop-color="{INDIGO}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{INDIGO}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowAmber" cx="82%" cy="22%" r="42%">
      <stop offset="0%" stop-color="{AMBER}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{AMBER}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowMint" cx="62%" cy="88%" r="46%">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{MINT}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowCoral" cx="28%" cy="86%" r="36%">
      <stop offset="0%" stop-color="{CORAL}" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="{CORAL}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="halftone" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.15" fill="{CREAM}" opacity="0.11"/>
    </pattern>
    <linearGradient id="ribbonGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{AMBER}"/>
      <stop offset="50%" stop-color="{ORANGE}"/>
      <stop offset="100%" stop-color="{CORAL}"/>
    </linearGradient>
    <linearGradient id="areaGold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{AMBER}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{AMBER}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="hClip">
      <rect x="0" y="0" width="{w}" height="{h}" rx="20"/>
    </clipPath>
  </defs>
  <style>
    .blink {{ animation: bl 2.2s ease-in-out infinite; }}
    @keyframes bl {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    @media (prefers-reduced-motion: reduce) {{ .blink {{ animation: none; }} }}
  </style>

  <g clip-path="url(#hClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#heroBase)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#glowIndigo)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#glowAmber)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#glowMint)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#glowCoral)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#halftone)"/>

    <circle cx="670" cy="175" r="245" fill="none" stroke="{CREAM}" stroke-opacity="0.06" stroke-width="1" stroke-dasharray="5,6"/>
    <circle cx="670" cy="175" r="190" fill="none" stroke="{AMBER}" stroke-opacity="0.10" stroke-width="1"/>
    <circle cx="140" cy="310" r="185" fill="none" stroke="{INDIGO}" stroke-opacity="0.14" stroke-width="1.2"/>
    <path d="M -20 265 Q 210 190 450 285 T 920 230" fill="none" stroke="{CREAM}" stroke-opacity="0.07" stroke-width="1.4"/>
    <path d="M -20 285 Q 230 215 470 302 T 920 250" fill="none" stroke="{MINT}" stroke-opacity="0.09" stroke-width="1.2"/>

    {"".join(ticks)}

    <!-- Top Pills (aligned at y=16, h=26) -->
    <rect x="28" y="16" width="216" height="26" rx="13" fill="{INK}" fill-opacity="0.72" stroke="{CREAM}" stroke-opacity="0.18"/>
    {_pixel_p(41, 21.5, 2.7)}
    <text x="64" y="32.5" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="0.9" fill="{CREAM}">@{esc(USERNAME.upper())}</text>

    <rect x="254" y="16" width="128" height="26" rx="13" fill="{INK}" fill-opacity="0.58" stroke="{CREAM}" stroke-opacity="0.14"/>
    <text x="318" y="32.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.4" font-weight="600" letter-spacing="0.7" fill="{CREAM_MUTED}">{esc(LOCATION_LABEL)}</text>

    <rect x="{w - 196}" y="16" width="168" height="26" rx="13" fill="{MINT}" fill-opacity="0.15" stroke="{MINT}" stroke-opacity="0.52"/>
    <circle cx="{w - 180}" cy="29" r="3.5" fill="{MINT}" class="blink"/>
    <text x="{w - 168}" y="32.5" font-family="{FONT_MONO}" font-size="9.2" font-weight="800" letter-spacing="0.6" fill="{MINT}">FY{YEAR} · {scope_txt}</text>

    <!-- Sparkles & Geometric Confetti -->
    {_spark_star(414, 72, 12, AMBER, 0.95)}
    {_spark_star(446, 98, 7, CORAL, 0.85)}
    {_spark_star(22, 108, 8, MINT, 0.78)}
    {_spark_star(872, 124, 9, CYAN, 0.85)}
    {_spark_star(856, 286, 11, AMBER, 0.9)}
    <circle cx="436" cy="54" r="4.5" fill="{INDIGO}" opacity="0.85"/>
    <rect x="30" y="266" width="10" height="10" rx="2" fill="{ORANGE}" transform="rotate(22 35 271)" opacity="0.88"/>
    <circle cx="468" cy="184" r="4" fill="{CORAL}" opacity="0.85"/>

    <!-- Wide Tilted Stickers (zero clipping!) -->
    <g transform="rotate(-2.2 122 76)">
      <rect x="32" y="64" width="182" height="24" rx="5" fill="{AMBER}"/>
      <text x="123" y="79.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.3" font-weight="800" letter-spacing="0.4" fill="{INK}">{esc(ROLE_LINE.upper())}</text>
    </g>
    <g transform="rotate(2.8 266 76)">
      <rect x="226" y="64" width="82" height="24" rx="5" fill="{INDIGO}"/>
      <text x="267" y="79.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" letter-spacing="0.7" fill="#FFFFFF">VOL. 04</text>
    </g>

    <text x="35" y="153" font-family="{FONT_SANS}" font-size="60" font-weight="900" letter-spacing="-2.4" fill="{INDIGO}" opacity="0.45">Devian</text>
    <text x="32" y="150" font-family="{FONT_SANS}" font-size="60" font-weight="900" letter-spacing="-2.4" fill="{CREAM}">Devian</text>
    <text x="35" y="207" font-family="{FONT_SANS}" font-size="60" font-weight="900" letter-spacing="-2.4" fill="{ORANGE}" opacity="0.42">Wahyu.</text>
    <text x="32" y="204" font-family="{FONT_SANS}" font-size="60" font-weight="900" letter-spacing="-2.4" fill="{CREAM}">Wahyu<tspan fill="{AMBER}">.</tspan></text>

    <rect x="32" y="220" width="76" height="24" rx="12" fill="{CORAL}"/>
    <text x="70" y="236" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" font-weight="800" fill="#FFFFFF">@{esc(HANDLE_TAG)}</text>
    <text x="118" y="236" font-family="{FONT_SANS}" font-size="13.5" font-weight="600" fill="{CREAM}" opacity="0.92">{esc(SHORT_LINE)}</text>

    <rect x="32" y="258" width="174" height="28" rx="6" fill="{CREAM}"/>
    <text x="119" y="276" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" font-weight="800" letter-spacing="0.8" fill="{INK}">↗ {esc(DOMAIN_TEXT)}</text>

    <rect x="216" y="258" width="124" height="28" rx="6" fill="{INK}" fill-opacity="0.72" stroke="{LINE}"/>
    <circle cx="232" cy="272" r="4" fill="{MINT}"/>
    <text x="242" y="275.5" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{CREAM}">QUANT</text>
    <circle cx="292" cy="272" r="4" fill="{INDIGO}"/>
    <text x="302" y="275.5" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{CREAM}">WEB</text>

    {mug}

    <!-- Tilted Cream Backing Card -->
    <g transform="rotate(3.5 675 184)">
      <rect x="502" y="72" width="350" height="214" rx="16" fill="{CREAM}" opacity="0.92"/>
      <rect x="518" y="88" width="68" height="10" rx="5" fill="{INK}" opacity="0.16"/>
    </g>

    <rect x="498" y="88" width="352" height="202" rx="14" fill="#080A10" opacity="0.85"/>
    <rect x="490" y="80" width="352" height="202" rx="14" fill="#10141F" stroke="{CREAM}" stroke-opacity="0.24" stroke-width="1.4"/>
    <rect x="491" y="81" width="350" height="30" rx="13" fill="#181E2E"/>
    <rect x="491" y="98" width="350" height="13" fill="#181E2E"/>
    <line x1="491" y1="111" x2="841" y2="111" stroke="{LINE}" stroke-width="1"/>
    <circle cx="508" cy="96" r="4.2" fill="{CORAL}"/>
    <circle cx="523" cy="96" r="4.2" fill="{AMBER}"/>
    <circle cx="538" cy="96" r="4.2" fill="{MINT}"/>
    <text x="556" y="99.5" font-family="{FONT_MONO}" font-size="9.2" fill="{MUTED}">activity-chart.live</text>
    <rect x="760" y="88" width="48" height="16" rx="4" fill="{MINT}" fill-opacity="0.16"/>
    <text x="784" y="99" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" font-weight="800" fill="{MINT}">OHLC</text>

    <text x="514" y="140" font-family="{FONT_SANS}" font-size="30" font-weight="900" letter-spacing="-1" fill="{CREAM}">{m['total']:,}</text>
    <text x="600" y="130" font-family="{FONT_MONO}" font-size="8.6" font-weight="700" fill="{MINT}">▲ {m['active_days']}D ACTIVE</text>
    <text x="600" y="142" font-family="{FONT_MONO}" font-size="8.2" fill="{MUTED}">COMMITS &amp; ACTIONS · {YEAR}</text>

    <line x1="{cx0}" y1="{cy0 + 18}" x2="{cx0 + cw}" y2="{cy0 + 18}" stroke="{LINE}" stroke-dasharray="2,4"/>
    <line x1="{cx0}" y1="{cy0 + 52}" x2="{cx0 + cw}" y2="{cy0 + 52}" stroke="{LINE}" stroke-dasharray="2,4"/>
    <line x1="{cx0}" y1="{cy0 + ch}" x2="{cx0 + cw}" y2="{cy0 + ch}" stroke="{CREAM}" stroke-opacity="0.18"/>

    {"".join(candle_parts)}
    <path d="{area_d}" fill="url(#areaGold)"/>
    <path d="{line_d}" fill="none" stroke="{AMBER}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="{lx_end:.1f}" cy="{ly_end:.1f}" r="4" fill="{AMBER}" stroke="#10141F" stroke-width="1.6"/>

    <text x="514" y="264" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" fill="{MUTED}">PEAK</text>
    <text x="548" y="264" font-family="{FONT_MONO}" font-size="8.6" font-weight="800" fill="{AMBER}">{esc(m['best_month_name'].upper())} · {m['best_month_val']}</text>
    <text x="822" y="264" text-anchor="end" font-family="{FONT_MONO}" font-size="8.4" font-weight="700" fill="{CYAN}">STREAK {m['longest_streak']}D</text>

    <!-- REPOS badge cleanly left of chart text (ZERO overlap with PEAK MAY · 128!) -->
    <g transform="rotate(-4.5 446 270)">
      <rect x="404" y="248" width="84" height="42" rx="10" fill="{MINT}"/>
      <text x="446" y="264" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.4" font-weight="800" fill="{INK}">REPOS</text>
      <text x="446" y="282.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="19" font-weight="900" fill="{INK}">{m['public_repos']}</text>
    </g>

    <!-- STARS badge cleanly below FY2026 status pill (10px+ gap!) -->
    <g transform="rotate(4.5 828 74)">
      <rect x="788" y="56" width="84" height="34" rx="9" fill="{CORAL}"/>
      <text x="830" y="70" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="800" fill="#FFFFFF">STARS</text>
      <text x="830" y="84.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="14.5" font-weight="900" fill="#FFFFFF">★ {m['total_stars']}</text>
    </g>

    <rect x="0" y="324" width="{w}" height="42" fill="url(#ribbonGrad)"/>
    <line x1="0" y1="324" x2="{w}" y2="324" stroke="{INK}" stroke-width="2"/>
    <text x="{w / 2:.0f}" y="350" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.0" font-weight="800" letter-spacing="0.4" fill="{INK}">{tape}</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="20" fill="none" stroke="{CREAM}" stroke-opacity="0.2" stroke-width="1.5"/>
</svg>"""


def _icon_svg(kind: str, col: str) -> str:
    if kind == "globe":
        return f'<circle cx="16" cy="17" r="6" fill="none" stroke="{col}" stroke-width="1.5"/><ellipse cx="16" cy="17" rx="2.7" ry="6" fill="none" stroke="{col}" stroke-width="1.2"/><line x1="10" y1="17" x2="22" y2="17" stroke="{col}" stroke-width="1.2"/>'
    if kind == "in":
        return f'<rect x="10" y="11" width="12" height="12" rx="2.5" fill="none" stroke="{col}" stroke-width="1.5"/><text x="16" y="20.2" text-anchor="middle" font-family="{FONT_SANS}" font-size="8" font-weight="900" fill="{col}">in</text>'
    if kind == "id":
        return f'<circle cx="16" cy="17" r="6.2" fill="{col}" fill-opacity="0.2" stroke="{col}" stroke-width="1.4"/><text x="16" y="19.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.4" font-weight="900" fill="{col}">iD</text>'
    if kind == "bookmark":
        return f'<path d="M12 11.5 h8 v11.5 l-4-3 -4 3 z" fill="none" stroke="{col}" stroke-width="1.5" stroke-linejoin="round"/>'
    if kind == "doc":
        return f'<circle cx="13.5" cy="17" r="3" fill="{col}"/><ellipse cx="18.8" cy="17" rx="1.6" ry="2.8" fill="{col}"/><ellipse cx="21.8" cy="17" rx="0.7" ry="2.4" fill="{col}"/>'
    if kind == "x":
        return f'<path d="M12 11.5 L20.5 22.5 M20.5 11.5 L12 22.5" stroke="{col}" stroke-width="1.9" stroke-linecap="round"/>'
    if kind == "play":
        return f'<rect x="9.5" y="12.2" width="13" height="9.6" rx="2.5" fill="none" stroke="{col}" stroke-width="1.5"/><path d="M14.6 14.7 L18.6 17 L14.6 19.3 Z" fill="{col}"/>'
    return ""


def render_link_key(label: str, accent: str, icon_kind: str, w: int) -> str:
    """Tactile hardware keycap pill with crisp bottom bevel shadow."""
    h = 38
    tx = 29 if icon_kind != "x" else 31
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
  <rect x="0.75" y="3.5" width="{w - 1.5}" height="{h - 4.5}" rx="9" fill="#07090F"/>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 5}" rx="9" fill="{PANEL_2}" stroke="{accent}" stroke-opacity="0.42" stroke-width="1.3"/>
  {_icon_svg(icon_kind, accent)}
  <text x="{tx}" y="20.4" font-family="{FONT_MONO}" font-size="9.8" font-weight="800" letter-spacing="0.6" fill="{CREAM}">{esc(label)}</text>
</svg>"""


def render_skyline(m: dict[str, Any]) -> str:
    """3D Isometric Contribution Skyline extruded from real daily GitHub commits."""
    w, h = 900, 326
    day_map: dict[dt.date, int] = m["day_map"]
    jan1 = dt.date(YEAR, 1, 1)
    start = jan1 - dt.timedelta(days=jan1.weekday())
    end = dt.date(YEAR, 12, 31)
    max_cnt = max(max(day_map.values()) if day_map else 1, 1)

    dx_col, dy_col = 13.0, -1.8
    dx_row, dy_row = 11.2, 8.2
    base_ox, base_oy = 70, 194

    def iso_pt(col: float, row: float, z: float = 0.0) -> tuple[float, float]:
        return (
            base_ox + col * dx_col + row * dx_row,
            base_oy + col * dy_col + row * dy_row - z,
        )

    p0 = iso_pt(-0.6, -0.6)
    p1 = iso_pt(53.0, -0.6)
    p2 = iso_pt(53.0, 7.0)
    p3 = iso_pt(-0.6, 7.0)
    slab_thick = 14.0
    platform_svg = (
        f'<polygon points="{p0[0]:.1f},{p0[1]:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="#171C2A" stroke="{LINE}" stroke-width="1"/>'
        f'<polygon points="{p3[0]:.1f},{p3[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p2[0]:.1f},{p2[1] + slab_thick:.1f} {p3[0]:.1f},{p3[1] + slab_thick:.1f}" fill="#0E121C"/>'
        f'<polygon points="{p2[0]:.1f},{p2[1]:.1f} {p1[0]:.1f},{p1[1]:.1f} {p1[0]:.1f},{p1[1] + slab_thick:.1f} {p2[0]:.1f},{p2[1] + slab_thick:.1f}" fill="#090C13"/>'
    )

    cells: list[tuple[int, int, dt.date, int]] = []
    cur = start
    col = 0
    while cur <= end:
        for row in range(7):
            if cur.year == YEAR:
                cells.append((col, row, cur, day_map.get(cur, 0)))
            cur += dt.timedelta(days=1)
        col += 1

    cells.sort(key=lambda item: (item[1], -item[0]))

    def block_colors(cnt: int) -> tuple[str, str, str]:
        if cnt == 0:
            return ("#1E2433", "#151926", "#10131E")
        ratio = cnt / max_cnt
        if ratio < 0.25:
            return ("#5B6AF0", "#3B44B2", "#293082")
        if ratio < 0.50:
            return ("#38BDF8", "#1E85B8", "#145D82")
        if ratio < 0.78:
            return ("#2EE59D", "#1DA671", "#12734E")
        return ("#FFC145", "#D1911D", "#9B6912")

    blocks = []
    peak_xy = None
    s_c, s_r = 0.80, 0.78
    for c, r, d, cnt in cells:
        z = 2.0 if cnt == 0 else (5.0 + (cnt / max_cnt) * 56.0)
        b0, b1, b2, b3 = iso_pt(c, r, 0), iso_pt(c + s_c, r, 0), iso_pt(c + s_c, r + s_r, 0), iso_pt(c, r + s_r, 0)
        t0, t1, t2, t3 = iso_pt(c, r, z), iso_pt(c + s_c, r, z), iso_pt(c + s_c, r + s_r, z), iso_pt(c, r + s_r, z)
        top_c, front_c, side_c = block_colors(cnt)
        if cnt > 0:
            blocks.append(
                f'<polygon points="{b3[0]:.1f},{b3[1]:.1f} {b2[0]:.1f},{b2[1]:.1f} {t2[0]:.1f},{t2[1]:.1f} {t3[0]:.1f},{t3[1]:.1f}" fill="{front_c}"/>'
                f'<polygon points="{b2[0]:.1f},{b2[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {t1[0]:.1f},{t1[1]:.1f} {t2[0]:.1f},{t2[1]:.1f}" fill="{side_c}"/>'
            )
        blocks.append(
            f'<polygon points="{t0[0]:.1f},{t0[1]:.1f} {t1[0]:.1f},{t1[1]:.1f} {t2[0]:.1f},{t2[1]:.1f} {t3[0]:.1f},{t3[1]:.1f}" fill="{top_c}"/>'
        )
        if d == m["peak_date"] and cnt > 0:
            peak_xy = ((t0[0] + t2[0]) / 2, (t0[1] + t2[1]) / 2)

    beacon_svg = ""
    if peak_xy:
        px, py = peak_xy
        beacon_svg = (
            f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{py - 20:.1f}" stroke="{CREAM}" stroke-width="1.3" stroke-dasharray="2,2"/>'
            f'<circle cx="{px:.1f}" cy="{py - 20:.1f}" r="3.2" fill="{AMBER}"/>'
            f'<rect x="{px - 40:.1f}" y="{py - 40:.1f}" width="80" height="18" rx="9" fill="{AMBER}"/>'
            f'<text x="{px:.1f}" y="{py - 28.2:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.9" font-weight="900" fill="{INK}">PEAK {m["peak_cnt"]}/DAY</text>'
        )

    month_svg = []
    for mo in range(12):
        first = dt.date(YEAR, mo + 1, 1)
        w_idx = max(0, min(52, (first - start).days // 7))
        mp = iso_pt(w_idx + 1.0, 7.8)
        month_svg.append(
            f'<text x="{mp[0]:.1f}" y="{mp[1] + 10:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" font-weight="700" fill="{MUTED}">{MONTH_NAMES[mo].upper()}</text>'
        )

    stat_pills = [
        ("TOTAL", f"{m['total']:,}", CREAM, INK, 88),
        ("ACTIVE", f"{m['active_days']}D", MINT, INK, 84),
        ("BEST", f"{m['longest_streak']}D STREAK", INDIGO, "#FFFFFF", 108),
        ("TOP DAY", m["best_day_name"].upper(), ORANGE, "#FFFFFF", 90),
    ]
    pill_svg = []
    sx = 478
    for lbl, val, bg, ink, pw in stat_pills:
        pill_svg.append(
            f'<rect x="{sx}" y="18" width="{pw}" height="32" rx="8" fill="{bg}"/>'
            f'<text x="{sx + pw / 2:.1f}" y="29" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="800" fill="{ink}" opacity="0.72">{lbl}</text>'
            f'<text x="{sx + pw / 2:.1f}" y="44" text-anchor="middle" font-family="{FONT_SANS}" font-size="12.5" font-weight="900" fill="{ink}">{val}</text>'
        )
        sx += pw + 8

    mx0, my_base = 768, 288
    m_max = max(m["monthly"]) or 1
    eq_bars = []
    for i, mv in enumerate(m["monthly"]):
        eh = max(3.0, (mv / m_max) * 32)
        ec = AMBER if mv == m["best_month_val"] and mv > 0 else MINT if mv > 0 else "#2A3142"
        eq_bars.append(
            f'<rect x="{mx0 + i * 8.2:.1f}" y="{my_base - eh:.1f}" width="5.5" height="{eh:.1f}" rx="1.5" fill="{ec}"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="3D Isometric Contribution Skyline {YEAR}">
  <defs>
    <radialGradient id="skyGlow" cx="48%" cy="46%" r="52%">
      <stop offset="0%" stop-color="{INDIGO}" stop-opacity="0.16"/>
      <stop offset="65%" stop-color="{MINT}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{PANEL}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="sClip">
      <rect x="0" y="0" width="{w}" height="{h}" rx="18"/>
    </clipPath>
  </defs>
  <g clip-path="url(#sClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="#111520"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#skyGlow)"/>

    <text x="28" y="34" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" letter-spacing="1.4" fill="{MINT}">3D CONTRIBUTION SKYLINE</text>
    <text x="28" y="51" font-family="{FONT_SANS}" font-size="17" font-weight="800" fill="{CREAM}">{YEAR} Output City</text>
    {"".join(pill_svg)}

    {platform_svg}
    {"".join(blocks)}
    {beacon_svg}
    {"".join(month_svg)}

    <rect x="28" y="278" width="10" height="10" rx="2" fill="#5B6AF0"/>
    <rect x="42" y="278" width="10" height="10" rx="2" fill="#38BDF8"/>
    <rect x="56" y="278" width="10" height="10" rx="2" fill="#2EE59D"/>
    <rect x="70" y="278" width="10" height="10" rx="2" fill="#FFC145"/>
    <text x="88" y="286.5" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" fill="{MUTED}">HEIGHT = DAILY COMMIT INTENSITY</text>

    {"".join(eq_bars)}
    <text x="868" y="303" text-anchor="end" font-family="{FONT_MONO}" font-size="7.5" fill="{MUTED}">MONTHLY · {esc(m['best_month_name'].upper())} PEAK</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""


def render_projects_banner() -> str:
    w, h = 900, 42
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Selected Builds Showcase Header">
  {_spark_star(16, 21, 9, AMBER, 0.95)}
  <text x="34" y="27" font-family="{FONT_SANS}" font-size="18" font-weight="900" letter-spacing="-0.3" fill="{CREAM}">Featured Builds</text>
  <rect x="190" y="10" width="84" height="22" rx="11" fill="{INDIGO}" fill-opacity="0.2" stroke="{INDIGO}" stroke-opacity="0.5"/>
  <text x="232" y="24.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.6" font-weight="800" fill="{INDIGO}">5 LIVE SHOTS</text>
  <line x1="290" y1="21" x2="706" y2="21" stroke="{LINE}" stroke-width="1.2" stroke-dasharray="3,4"/>
  <text x="892" y="24.5" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{MUTED}">CLICK ANY SHOT TO OPEN REPO ↗</text>
</svg>"""


def render_project_card(proj: dict[str, Any], m: dict[str, Any]) -> str:
    """Visual product-mockup showcase cards (zero text-only boxes)."""
    info = m["repo_map"].get(proj["repo"], {})
    lang = (info.get("primaryLanguage") or {}).get("name") or "Web"
    stars = int(info.get("stargazerCount", 0))
    slug = proj["slug"]

    if slug == "meridian":
        w, h = 900, 258
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Meridian Market Intelligence Showcase">
  <defs>
    <linearGradient id="mrdnBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#172A4F"/>
      <stop offset="52%" stop-color="#122138"/>
      <stop offset="100%" stop-color="#0E3B33"/>
    </linearGradient>
    <pattern id="mrdnDots" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{CREAM}" opacity="0.1"/>
    </pattern>
    <linearGradient id="mArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{MINT}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="mClip"><rect x="0" y="0" width="{w}" height="{h}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#mClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#mrdnBg)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#mrdnDots)"/>
    <circle cx="720" cy="40" r="180" fill="{MINT}" opacity="0.12"/>
    {_spark_star(310, 42, 10, AMBER, 0.9)}

    <rect x="30" y="30" width="54" height="22" rx="6" fill="{AMBER}"/>
    <text x="57" y="45" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="900" fill="{INK}">MRDN</text>
    <rect x="92" y="30" width="108" height="22" rx="6" fill="{INK}" fill-opacity="0.45" stroke="{CREAM}" stroke-opacity="0.22"/>
    <text x="146" y="45" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" fill="{MINT}">FEATURED BUILD</text>

    <text x="30" y="106" font-family="{FONT_SANS}" font-size="34" font-weight="900" letter-spacing="-1" fill="{CREAM}">Meridian</text>
    <text x="30" y="140" font-family="{FONT_SANS}" font-size="22" font-weight="700" letter-spacing="-0.4" fill="{CREAM}" opacity="0.82">Market Intelligence</text>
    <text x="30" y="168" font-family="{FONT_MONO}" font-size="9.4" font-weight="600" fill="{CYAN}">MULTI-ASSET · MACRO · RESEARCH</text>

    <rect x="30" y="198" width="96" height="28" rx="14" fill="{CREAM}"/>
    <text x="78" y="216" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" font-weight="900" fill="{INK}">OPEN ↗</text>
    <rect x="136" y="198" width="118" height="28" rx="14" fill="{INK}" fill-opacity="0.55" stroke="{CREAM}" stroke-opacity="0.2"/>
    <circle cx="152" cy="212" r="4" fill="#5B9BD5"/>
    <text x="163" y="215.5" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{CREAM}">{esc(lang)} · ★{stars}</text>

    <g transform="rotate(-1.5 622 146)">
      <rect x="366" y="42" width="510" height="224" rx="14" fill="#090C12" opacity="0.65"/>
      <rect x="358" y="32" width="510" height="224" rx="14" fill="#0D1119" stroke="{CREAM}" stroke-opacity="0.24" stroke-width="1.3"/>
      <rect x="359" y="33" width="508" height="26" rx="12" fill="#151B28"/>
      <rect x="359" y="47" width="508" height="12" fill="#151B28"/>
      <circle cx="375" cy="46" r="3.6" fill="{CORAL}"/>
      <circle cx="388" cy="46" r="3.6" fill="{AMBER}"/>
      <circle cx="401" cy="46" r="3.6" fill="{MINT}"/>
      <rect x="424" y="40" width="136" height="12" rx="6" fill="#0D1119"/>
      <rect x="782" y="39" width="70" height="14" rx="7" fill="{MINT}" fill-opacity="0.18"/>
      <text x="817" y="49" text-anchor="middle" font-family="{FONT_MONO}" font-size="7" font-weight="800" fill="{MINT}">● LIVE FEED</text>

      <rect x="366" y="66" width="56" height="178" rx="8" fill="#141926"/>
      <rect x="374" y="76" width="40" height="14" rx="4" fill="{INDIGO}" fill-opacity="0.35"/>
      <rect x="374" y="98" width="40" height="10" rx="3" fill="{LINE}"/>
      <rect x="374" y="114" width="32" height="10" rx="3" fill="{LINE}"/>
      <rect x="374" y="130" width="40" height="10" rx="3" fill="{LINE}"/>
      <rect x="374" y="146" width="28" height="10" rx="3" fill="{LINE}"/>
      <circle cx="394" cy="222" r="10" fill="{AMBER}" opacity="0.85"/>

      <rect x="430" y="66" width="290" height="120" rx="8" fill="#121722" stroke="{LINE}"/>
      <line x1="440" y1="96" x2="710" y2="96" stroke="#1E2536" stroke-dasharray="2,3"/>
      <line x1="440" y1="128" x2="710" y2="128" stroke="#1E2536" stroke-dasharray="2,3"/>
      <line x1="440" y1="160" x2="710" y2="160" stroke="#1E2536" stroke-dasharray="2,3"/>
      <path d="M 442 162 L 472 150 L 502 154 L 532 132 L 562 138 L 592 114 L 622 120 L 652 98 L 682 104 L 708 82 L 708 176 L 442 176 Z" fill="url(#mArea)"/>
      <path d="M 442 162 L 472 150 L 502 154 L 532 132 L 562 138 L 592 114 L 622 120 L 652 98 L 682 104 L 708 82" fill="none" stroke="{MINT}" stroke-width="2.2" stroke-linecap="round"/>
      <rect x="454" y="144" width="8" height="20" rx="1.5" fill="{MINT}"/><line x1="458" y1="138" x2="458" y2="168" stroke="{MINT}" stroke-width="1"/>
      <rect x="478" y="138" width="8" height="18" rx="1.5" fill="{CORAL}"/><line x1="482" y1="132" x2="482" y2="162" stroke="{CORAL}" stroke-width="1"/>
      <rect x="502" y="142" width="8" height="22" rx="1.5" fill="{MINT}"/>
      <rect x="526" y="122" width="8" height="28" rx="1.5" fill="{MINT}"/><line x1="530" y1="115" x2="530" y2="155" stroke="{MINT}" stroke-width="1"/>
      <rect x="550" y="126" width="8" height="16" rx="1.5" fill="{CORAL}"/>
      <rect x="574" y="110" width="8" height="28" rx="1.5" fill="{MINT}"/><line x1="578" y1="103" x2="578" y2="144" stroke="{MINT}" stroke-width="1"/>
      <rect x="598" y="106" width="8" height="20" rx="1.5" fill="{MINT}"/>
      <rect x="622" y="112" width="8" height="16" rx="1.5" fill="{CORAL}"/>
      <rect x="646" y="92" width="8" height="28" rx="1.5" fill="{MINT}"/><line x1="650" y1="84" x2="650" y2="126" stroke="{MINT}" stroke-width="1"/>
      <rect x="670" y="96" width="8" height="16" rx="1.5" fill="{CORAL}"/>
      <rect x="694" y="78" width="8" height="28" rx="1.5" fill="{MINT}"/>

      <rect x="430" y="194" width="90" height="50" rx="6" fill="{MINT}" opacity="0.8"/>
      <rect x="526" y="194" width="60" height="50" rx="6" fill="{INDIGO}" opacity="0.85"/>
      <rect x="592" y="194" width="66" height="24" rx="5" fill="{AMBER}" opacity="0.9"/>
      <rect x="592" y="222" width="66" height="22" rx="5" fill="{CORAL}" opacity="0.85"/>
      <rect x="664" y="194" width="56" height="50" rx="6" fill="{CYAN}" opacity="0.8"/>

      <rect x="728" y="66" width="130" height="178" rx="8" fill="#121722" stroke="{LINE}"/>
      <rect x="738" y="78" width="76" height="8" rx="4" fill="{CREAM}" opacity="0.75"/>
      <rect x="738" y="96" width="108" height="12" rx="3" fill="{MINT}" fill-opacity="0.24"/>
      <rect x="738" y="96" width="78" height="12" rx="3" fill="{MINT}" fill-opacity="0.45"/>
      <rect x="738" y="114" width="108" height="12" rx="3" fill="{MINT}" fill-opacity="0.18"/>
      <rect x="738" y="114" width="52" height="12" rx="3" fill="{MINT}" fill-opacity="0.38"/>
      <rect x="738" y="132" width="108" height="12" rx="3" fill="{CORAL}" fill-opacity="0.18"/>
      <rect x="738" y="132" width="68" height="12" rx="3" fill="{CORAL}" fill-opacity="0.42"/>
      <rect x="738" y="150" width="108" height="12" rx="3" fill="{CORAL}" fill-opacity="0.22"/>
      <rect x="738" y="150" width="90" height="12" rx="3" fill="{CORAL}" fill-opacity="0.48"/>
      <rect x="738" y="176" width="108" height="22" rx="5" fill="{AMBER}"/>
      <text x="792" y="190.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" font-weight="900" fill="{INK}">ANALYZE</text>
      <rect x="738" y="206" width="108" height="24" rx="5" fill="#1B2334"/>
      <path d="M 746 222 L 762 216 L 778 220 L 794 212 L 810 215 L 828 210 L 838 212" fill="none" stroke="{CYAN}" stroke-width="1.8"/>
    </g>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{MINT}" stroke-opacity="0.32" stroke-width="1.4"/>
</svg>"""

    w, h = 442, 244

    if slug == "peds-terminal":
        mat_cols = [
            [MINT, "#2D7A5E", CORAL, "#4A5270"],
            ["#2D7A5E", MINT, AMBER, CYAN],
            [CORAL, AMBER, MINT, "#7C7BFF"],
            ["#4A5270", CYAN, "#7C7BFF", MINT],
        ]
        mat_svg = []
        for r in range(4):
            for c in range(4):
                mat_svg.append(
                    f'<rect x="{258 + c * 26}" y="{70 + r * 20}" width="22" height="16" rx="3" fill="{mat_cols[r][c]}" opacity="0.88"/>'
                )
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="PEDS Terminal DSS">
  <defs>
    <linearGradient id="ptBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#382515"/>
      <stop offset="60%" stop-color="#221A1B"/>
      <stop offset="100%" stop-color="#171A26"/>
    </linearGradient>
    <clipPath id="ptClip"><rect x="0" y="0" width="{w}" height="{h}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#ptClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#ptBg)"/>
    <circle cx="380" cy="30" r="110" fill="{AMBER}" opacity="0.18"/>
    <rect x="30" y="24" width="382" height="142" rx="12" fill="#0D1017" stroke="{AMBER}" stroke-opacity="0.38" stroke-width="1.2"/>
    <rect x="31" y="25" width="380" height="24" rx="11" fill="#181D29"/>
    <rect x="31" y="37" width="380" height="12" fill="#181D29"/>
    <circle cx="46" cy="37" r="3.2" fill="{CORAL}"/><circle cx="58" cy="37" r="3.2" fill="{AMBER}"/><circle cx="70" cy="37" r="3.2" fill="{MINT}"/>
    <text x="86" y="40" font-family="{FONT_MONO}" font-size="8" fill="{MUTED}">peds-terminal / dss</text>
    <text x="48" y="76" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{MINT}">$ scan</text>
    <text x="88" y="76" font-family="{FONT_MONO}" font-size="9" fill="{CREAM}">--regime</text>
    <rect x="48" y="88" width="144" height="6" rx="3" fill="{INDIGO}" opacity="0.7"/>
    <rect x="48" y="100" width="108" height="6" rx="3" fill="{AMBER}" opacity="0.85"/>
    <rect x="48" y="112" width="166" height="6" rx="3" fill="{MINT}" opacity="0.65"/>
    <rect x="48" y="124" width="90" height="6" rx="3" fill="{CORAL}" opacity="0.7"/>
    <rect x="48" y="138" width="124" height="14" rx="4" fill="{AMBER}" fill-opacity="0.22"/>
    <text x="110" y="148" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="800" fill="{AMBER}">CROSS-ASSET OK</text>
    <text x="258" y="63" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="{MUTED}">CORR MATRIX</text>
    {"".join(mat_svg)}
    <rect x="0" y="180" width="{w}" height="64" fill="{INK}" fill-opacity="0.88"/>
    <line x1="0" y1="180" x2="{w}" y2="180" stroke="{LINE}"/>
    <rect x="20" y="194" width="46" height="18" rx="4" fill="{AMBER}"/>
    <text x="43" y="206" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="900" fill="{INK}">PEDS</text>
    <text x="76" y="208" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{CREAM}">PEDS Terminal DSS</text>
    <text x="20" y="229" font-family="{FONT_MONO}" font-size="8.6" fill="{MUTED}">{esc(lang)} · ★{stars} · DECISION SUPPORT</text>
    <text x="{w - 20}" y="229" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="{AMBER}">VIEW ↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""

    if slug == "beranda-surorejo":
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Portal Desa Surorejo">
  <defs>
    <linearGradient id="srBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#134238"/>
      <stop offset="55%" stop-color="#1B5E4F"/>
      <stop offset="100%" stop-color="#285844"/>
    </linearGradient>
    <clipPath id="srClip"><rect x="0" y="0" width="{w}" height="{h}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#srClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#srBg)"/>
    <circle cx="80" cy="40" r="100" fill="{MINT}" opacity="0.22"/>
    <circle cx="390" cy="140" r="70" fill="{AMBER}" opacity="0.18"/>
    <rect x="34" y="26" width="374" height="140" rx="12" fill="{CREAM}"/>
    <rect x="34" y="26" width="374" height="24" rx="11" fill="#E3DBCC"/>
    <rect x="34" y="38" width="374" height="12" fill="#E3DBCC"/>
    <circle cx="50" cy="38" r="3.2" fill="{CORAL}"/><circle cx="62" cy="38" r="3.2" fill="{AMBER}"/><circle cx="74" cy="38" r="3.2" fill="#1F8A64"/>
    <rect x="92" y="32" width="160" height="12" rx="6" fill="#F9F6F0"/>
    <path d="M 60 88 L 76 74 L 92 88 L 88 88 L 88 102 L 64 102 L 64 88 Z" fill="#1B5E4F"/>
    <rect x="72" y="92" width="8" height="10" fill="{AMBER}"/>
    <rect x="106" y="76" width="110" height="9" rx="4" fill="#1B5E4F"/>
    <rect x="106" y="91" width="76" height="6" rx="3" fill="#9A9488"/>
    <circle cx="84" cy="134" r="19" fill="none" stroke="#E0D8C8" stroke-width="7"/>
    <circle cx="84" cy="134" r="19" fill="none" stroke="#1F8A64" stroke-width="7" stroke-dasharray="72 120" transform="rotate(-90 84 134)"/>
    <circle cx="84" cy="134" r="19" fill="none" stroke="{AMBER}" stroke-width="7" stroke-dasharray="32 120" stroke-dashoffset="-74" transform="rotate(-90 84 134)"/>
    <rect x="122" y="118" width="124" height="8" rx="4" fill="#1F8A64"/>
    <rect x="122" y="131" width="96" height="8" rx="4" fill="{AMBER}"/>
    <rect x="122" y="144" width="68" height="8" rx="4" fill="#3B82F6"/>
    <rect x="272" y="66" width="116" height="84" rx="8" fill="#1B5E4F"/>
    <rect x="286" y="80" width="54" height="6" rx="3" fill="{MINT}" opacity="0.8"/>
    <rect x="286" y="94" width="86" height="12" rx="3" fill="{CREAM}"/>
    <rect x="286" y="114" width="64" height="6" rx="3" fill="{CREAM}" opacity="0.5"/>
    <rect x="286" y="126" width="88" height="12" rx="6" fill="{AMBER}"/>
    <rect x="0" y="180" width="{w}" height="64" fill="{INK}" fill-opacity="0.9"/>
    <line x1="0" y1="180" x2="{w}" y2="180" stroke="{LINE}"/>
    <rect x="20" y="194" width="46" height="18" rx="4" fill="{MINT}"/>
    <text x="43" y="206" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="900" fill="{INK}">SRRJ</text>
    <text x="76" y="208" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{CREAM}">Portal Desa Surorejo</text>
    <text x="20" y="229" font-family="{FONT_MONO}" font-size="8.6" fill="{MUTED}">{esc(lang)} · ★{stars} · CIVIC TRANSPARENCY</text>
    <text x="{w - 20}" y="229" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="{MINT}">LIVE ↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""

    if slug == "peds-portfolio":
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Devian Portfolio">
  <defs>
    <linearGradient id="pfBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#27245E"/>
      <stop offset="55%" stop-color="#3E2A68"/>
      <stop offset="100%" stop-color="#1E2847"/>
    </linearGradient>
    <linearGradient id="holo" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{CYAN}"/>
      <stop offset="50%" stop-color="{LILAC}"/>
      <stop offset="100%" stop-color="{CORAL}"/>
    </linearGradient>
    <clipPath id="pfClip"><rect x="0" y="0" width="{w}" height="{h}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#pfClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#pfBg)"/>
    {_spark_star(392, 34, 10, AMBER, 0.9)}
    <rect x="28" y="26" width="308" height="140" rx="12" fill="#0F1220" stroke="{CREAM}" stroke-opacity="0.22" stroke-width="1.2"/>
    <circle cx="44" cy="40" r="3" fill="{CORAL}"/><circle cx="55" cy="40" r="3" fill="{AMBER}"/><circle cx="66" cy="40" r="3" fill="{MINT}"/>
    <rect x="42" y="54" width="118" height="60" rx="8" fill="{INDIGO}"/>
    <circle cx="62" cy="74" r="10" fill="{CREAM}"/>
    <rect x="42" y="122" width="118" height="32" rx="7" fill="#1C2238"/>
    <rect x="168" y="54" width="72" height="44" rx="8" fill="{MINT}"/>
    <rect x="248" y="54" width="74" height="44" rx="8" fill="{AMBER}"/>
    <rect x="168" y="106" width="154" height="48" rx="8" fill="#1E253D"/>
    <path d="M 180 140 L 204 128 L 228 134 L 254 118 L 280 124 L 308 114" fill="none" stroke="{CYAN}" stroke-width="2.2" stroke-linecap="round"/>

    <g transform="rotate(7 364 102)">
      <line x1="364" y1="-20" x2="364" y2="54" stroke="{CREAM}" stroke-width="6"/>
      <rect x="318" y="48" width="92" height="114" rx="10" fill="url(#holo)" stroke="{CREAM}" stroke-width="1.5"/>
      <rect x="350" y="56" width="28" height="6" rx="3" fill="{INK}" opacity="0.5"/>
      <circle cx="364" cy="92" r="19" fill="{INK}" opacity="0.82"/>
      {_pixel_p(357, 85, 2.8)}
      <rect x="334" y="122" width="60" height="8" rx="4" fill="{INK}" opacity="0.72"/>
      <rect x="342" y="136" width="44" height="6" rx="3" fill="{INK}" opacity="0.45"/>
    </g>

    <rect x="0" y="180" width="{w}" height="64" fill="{INK}" fill-opacity="0.9"/>
    <line x1="0" y1="180" x2="{w}" y2="180" stroke="{LINE}"/>
    <rect x="20" y="194" width="46" height="18" rx="4" fill="{INDIGO}"/>
    <text x="43" y="206" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="900" fill="#FFFFFF">PORT</text>
    <text x="76" y="208" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{CREAM}">Devian Portfolio</text>
    <text x="20" y="229" font-family="{FONT_MONO}" font-size="8.6" fill="{MUTED}">{esc(lang)} · ★{stars} · DEVIANWAHYU.SPACE</text>
    <text x="{w - 20}" y="229" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="{INDIGO}">LIVE ↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Peds Final Build">
  <defs>
    <linearGradient id="fnBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#4A1F2D"/>
      <stop offset="55%" stop-color="#3B2322"/>
      <stop offset="100%" stop-color="#1D1B29"/>
    </linearGradient>
    <clipPath id="fnClip"><rect x="0" y="0" width="{w}" height="{h}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#fnClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#fnBg)"/>
    <circle cx="95" cy="145" r="95" fill="{CORAL}" opacity="0.22"/>
    <circle cx="360" cy="40" r="90" fill="{ORANGE}" opacity="0.22"/>

    <g transform="rotate(-6 150 95)">
      <rect x="44" y="42" width="186" height="106" rx="12" fill="{CREAM}"/>
      <rect x="60" y="58" width="90" height="10" rx="5" fill="{INK}" opacity="0.8"/>
      <rect x="60" y="76" width="150" height="8" rx="4" fill="#CFC7B9"/>
      <rect x="60" y="96" width="44" height="22" rx="11" fill="{MINT}"/>
      <circle cx="93" cy="107" r="8" fill="#FFFFFF"/>
      <rect x="114" y="96" width="44" height="22" rx="11" fill="#E0D8C9"/>
      <circle cx="125" cy="107" r="8" fill="#FFFFFF"/>
      <rect x="60" y="128" width="154" height="8" rx="4" fill="#E0D8C9"/>
      <rect x="60" y="128" width="102" height="8" rx="4" fill="{ORANGE}"/>
    </g>

    <g transform="rotate(4 295 96)">
      <rect x="206" y="34" width="194" height="118" rx="12" fill="#131722" stroke="{CORAL}" stroke-opacity="0.5" stroke-width="1.3"/>
      <rect x="224" y="50" width="60" height="18" rx="9" fill="{CORAL}"/>
      <text x="254" y="62" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" font-weight="900" fill="#FFFFFF">UI KIT</text>
      <path d="M 224 128 L 248 108 L 274 116 L 302 90 L 332 100 L 366 74 L 382 82" fill="none" stroke="{AMBER}" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="382" cy="82" r="4" fill="{AMBER}"/>
      <rect x="224" y="132" width="156" height="6" rx="3" fill="{LINE}"/>
    </g>

    <path d="M 228 118 L 228 148 L 236 141 L 242 152 L 247 149 L 241 138 L 250 138 Z" fill="{CREAM}" stroke="{INK}" stroke-width="1.5"/>

    <rect x="0" y="180" width="{w}" height="64" fill="{INK}" fill-opacity="0.9"/>
    <line x1="0" y1="180" x2="{w}" y2="180" stroke="{LINE}"/>
    <rect x="20" y="194" width="46" height="18" rx="4" fill="{CORAL}"/>
    <text x="43" y="206" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="900" fill="#FFFFFF">FINL</text>
    <text x="76" y="208" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{CREAM}">Peds Final Build</text>
    <text x="20" y="229" font-family="{FONT_MONO}" font-size="8.6" fill="{MUTED}">{esc(lang)} · ★{stars} · WEB APPLICATION</text>
    <text x="{w - 20}" y="229" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="{CORAL}">VIEW ↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""


def render_stack_and_pins(m: dict[str, Any]) -> str:
    """Scaled Bento Treemap (left) + Collectible Enamel-Pin Milestones Shelf (right)."""
    w, h = 900, 276
    langs = m["top_langs"] or [{"name": "TypeScript", "pct": 100.0, "c1": "#2F6FD6", "c2": "#1D4A96"}]

    tx, ty, tw, th = 24, 66, 408, 186
    gap = 6
    tiles_svg = []
    p0 = max(36.0, min(62.0, langs[0]["pct"])) / 100.0
    w0 = int(tw * p0) - gap // 2
    wr = tw - w0 - gap
    rx = tx + w0 + gap

    l0 = langs[0]
    tiles_svg.append(
        f'<rect x="{tx}" y="{ty}" width="{w0}" height="{th}" rx="14" fill="{l0["c1"]}"/>'
        f'<text x="{tx + w0 - 12}" y="{ty + th - 12}" text-anchor="end" font-family="{FONT_MONO}" font-size="48" font-weight="900" fill="{l0["c2"]}" opacity="0.55">&lt;/&gt;</text>'
        f'<text x="{tx + 18}" y="{ty + 34}" font-family="{FONT_MONO}" font-size="10" font-weight="800" fill="#FFFFFF" opacity="0.82">{esc(l0["name"].upper())}</text>'
        f'<text x="{tx + 16}" y="{ty + 96}" font-family="{FONT_SANS}" font-size="52" font-weight="900" letter-spacing="-2" fill="#FFFFFF">{l0["pct"]:.0f}%</text>'
    )

    rest = langs[1:5]
    if len(rest) == 1:
        r0 = rest[0]
        tiles_svg.append(
            f'<rect x="{rx}" y="{ty}" width="{wr}" height="{th}" rx="14" fill="{r0["c1"]}"/>'
            f'<text x="{rx + 14}" y="{ty + 30}" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" fill="#FFFFFF">{esc(r0["name"].upper())}</text>'
            f'<text x="{rx + 14}" y="{ty + 76}" font-family="{FONT_SANS}" font-size="36" font-weight="900" fill="#FFFFFF">{r0["pct"]:.1f}%</text>'
        )
    elif len(rest) >= 2:
        ht = int(th * 0.48) - gap // 2
        hb = th - ht - gap
        r0 = rest[0]
        tiles_svg.append(
            f'<rect x="{rx}" y="{ty}" width="{wr}" height="{ht}" rx="12" fill="{r0["c1"]}"/>'
            f'<text x="{rx + wr - 10}" y="{ty + ht - 10}" text-anchor="end" font-family="{FONT_MONO}" font-size="28" font-weight="900" fill="{r0["c2"]}" opacity="0.55">In[]</text>'
            f'<text x="{rx + 14}" y="{ty + 26}" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" fill="#FFFFFF" opacity="0.9">{esc(r0["name"].upper())}</text>'
            f'<text x="{rx + 14}" y="{ty + 66}" font-family="{FONT_SANS}" font-size="30" font-weight="900" fill="#FFFFFF">{r0["pct"]:.1f}%</text>'
        )
        sub = rest[1:]
        by = ty + ht + gap
        if len(sub) == 1:
            s0 = sub[0]
            tiles_svg.append(
                f'<rect x="{rx}" y="{by}" width="{wr}" height="{hb}" rx="12" fill="{s0["c1"]}"/>'
                f'<text x="{rx + 14}" y="{by + 28}" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" fill="{INK}">{esc(s0["name"].upper())}</text>'
                f'<text x="{rx + 14}" y="{by + 68}" font-family="{FONT_SANS}" font-size="28" font-weight="900" fill="{INK}">{s0["pct"]:.1f}%</text>'
            )
        elif len(sub) == 2:
            sw = (wr - gap) // 2
            for j, s_item in enumerate(sub):
                sx_j = rx + j * (sw + gap)
                ink_j = INK if s_item["name"] == "JavaScript" else "#FFFFFF"
                tiles_svg.append(
                    f'<rect x="{sx_j}" y="{by}" width="{sw}" height="{hb}" rx="12" fill="{s_item["c1"]}"/>'
                    f'<text x="{sx_j + 12}" y="{by + 26}" font-family="{FONT_MONO}" font-size="8" font-weight="800" fill="{ink_j}">{esc(s_item["name"].upper())}</text>'
                    f'<text x="{sx_j + 12}" y="{by + 66}" font-family="{FONT_SANS}" font-size="22" font-weight="900" fill="{ink_j}">{s_item["pct"]:.1f}%</text>'
                )
        else:
            sw1 = int(wr * 0.49) - gap // 2
            sw2 = wr - sw1 - gap
            sx2 = rx + sw1 + gap
            sh_half = (hb - gap) // 2
            s0, s1, s2 = sub[0], sub[1], sub[2]
            ink0 = INK if s0["name"] == "JavaScript" else "#FFFFFF"
            tiles_svg.append(
                f'<rect x="{rx}" y="{by}" width="{sw1}" height="{hb}" rx="11" fill="{s0["c1"]}"/>'
                f'<text x="{rx + 10}" y="{by + 24}" font-family="{FONT_MONO}" font-size="7.6" font-weight="800" fill="{ink0}">{esc(s0["name"].upper())}</text>'
                f'<text x="{rx + 10}" y="{by + 62}" font-family="{FONT_SANS}" font-size="21" font-weight="900" fill="{ink0}">{s0["pct"]:.1f}%</text>'
                f'<rect x="{sx2}" y="{by}" width="{sw2}" height="{sh_half}" rx="9" fill="{s1["c1"]}"/>'
                f'<text x="{sx2 + 9}" y="{by + 16}" font-family="{FONT_MONO}" font-size="6.8" font-weight="800" fill="#FFFFFF">{esc(s1["name"].upper())}</text>'
                f'<text x="{sx2 + 9}" y="{by + 35}" font-family="{FONT_SANS}" font-size="13.5" font-weight="900" fill="#FFFFFF">{s1["pct"]:.1f}%</text>'
                f'<rect x="{sx2}" y="{by + sh_half + gap}" width="{sw2}" height="{hb - sh_half - gap}" rx="9" fill="{s2["c1"]}"/>'
                f'<text x="{sx2 + 9}" y="{by + sh_half + gap + 16}" font-family="{FONT_MONO}" font-size="6.8" font-weight="800" fill="#FFFFFF">{esc(s2["name"].upper())}</text>'
                f'<text x="{sx2 + 9}" y="{by + sh_half + gap + 35}" font-family="{FONT_SANS}" font-size="13.5" font-weight="900" fill="#FFFFFF">{s2["pct"]:.1f}%</text>'
            )

    pin_positions = [
        (476, 66, 192, 60, -2.0),
        (680, 68, 192, 60, 2.2),
        (478, 136, 192, 54, 1.5),
        (682, 136, 192, 54, -1.8),
        (560, 200, 234, 52, -0.8),
    ]
    pins_svg = []
    for (px, py, pw, ph, rot), (yr, head, sub, bg, fg, ic) in zip(pin_positions, PINS):
        if ic == "trophy":
            ico = f'<path d="M{px + 18} {py + 16} h14 v8 a7 7 0 0 1 -14 0 z M{px + 25} {py + 31} v6 M{px + 19} {py + 37} h12" fill="none" stroke="{fg}" stroke-width="2.1" stroke-linecap="round"/>'
        elif ic == "crown":
            ico = f'<path d="M{px + 16} {py + 32} L{px + 18} {py + 19} L{px + 25} {py + 26} L{px + 32} {py + 19} L{px + 34} {py + 32} Z" fill="{fg}"/>'
        elif ic == "medal":
            ico = f'<circle cx="{px + 25}" cy="{py + 30}" r="8" fill="none" stroke="{fg}" stroke-width="2"/><path d="M{px + 21} {py + 15} L{px + 25} {py + 22} L{px + 29} {py + 15}" fill="none" stroke="{fg}" stroke-width="2"/>'
        elif ic == "spark":
            ico = _spark_star(px + 25, py + ph / 2, 9, fg)
        else:
            ico = f'<polygon points="{px + 25},{py + 16} {px + 28},{py + 23} {px + 35},{py + 23} {px + 29},{py + 28} {px + 31},{py + 35} {px + 25},{py + 31} {px + 19},{py + 35} {px + 21},{py + 28} {px + 15},{py + 23} {px + 22},{py + 23}" fill="{fg}"/>'
        pins_svg.append(
            f'<g transform="rotate({rot} {px + pw / 2:.1f} {py + ph / 2:.1f})">'
            f'<rect x="{px + 3}" y="{py + 4}" width="{pw}" height="{ph}" rx="12" fill="#07090F" opacity="0.72"/>'
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{bg}" stroke="{INK}" stroke-width="1.5"/>'
            f'{ico}'
            f'<text x="{px + 48}" y="{py + ph / 2 - 4:.1f}" font-family="{FONT_SANS}" font-size="13.5" font-weight="900" fill="{fg}">{esc(head)}</text>'
            f'<text x="{px + 48}" y="{py + ph / 2 + 12:.1f}" font-family="{FONT_MONO}" font-size="7.8" font-weight="700" fill="{fg}" opacity="0.78">{esc(yr)} · {esc(sub)}</text>'
            f'</g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Stack Bento Treemap and Milestone Pins">
  <defs>
    <pattern id="pinDots" width="14" height="14" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{CREAM}" opacity="0.1"/>
    </pattern>
    <clipPath id="spClip"><rect x="0" y="0" width="{w}" height="{h}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#spClip)">
    <rect x="0" y="0" width="456" height="{h}" rx="18" fill="#121622" stroke="{LINE}" stroke-width="1.3"/>
    <text x="24" y="34" font-family="{FONT_MONO}" font-size="9.4" font-weight="800" letter-spacing="1.2" fill="{CYAN}">CODEBASE DNA</text>
    <text x="24" y="51" font-family="{FONT_SANS}" font-size="15.5" font-weight="800" fill="{CREAM}">Stack Treemap</text>
    <text x="432" y="42" text-anchor="end" font-family="{FONT_MONO}" font-size="8.4" fill="{MUTED}">BY BYTES</text>
    {"".join(tiles_svg)}

    <rect x="468" y="0" width="432" height="{h}" rx="18" fill="#181B28" stroke="{LINE}" stroke-width="1.3"/>
    <rect x="468" y="0" width="432" height="{h}" rx="18" fill="url(#pinDots)"/>
    <text x="492" y="34" font-family="{FONT_MONO}" font-size="9.4" font-weight="800" letter-spacing="1.2" fill="{AMBER}">TROPHY STICKERS</text>
    <text x="492" y="51" font-family="{FONT_SANS}" font-size="15.5" font-weight="800" fill="{CREAM}">Selected Milestones</text>
    {_spark_star(868, 36, 9, CORAL, 0.9)}
    {"".join(pins_svg)}
  </g>
</svg>"""


def render_orbit_footer() -> str:
    """Visual Research Scope Orbital Map + Clickable ORCID Stamp + Footer Ribbon."""
    w, h = 900, 290
    ocx, ocy = 236, 134

    orbits = (
        f'<circle cx="{ocx}" cy="{ocy}" r="112" fill="none" stroke="{INDIGO}" stroke-opacity="0.28" stroke-dasharray="4,5"/>'
        f'<circle cx="{ocx}" cy="{ocy}" r="78" fill="none" stroke="{MINT}" stroke-opacity="0.28"/>'
        f'<circle cx="{ocx}" cy="{ocy}" r="42" fill="{INDIGO}" fill-opacity="0.18" stroke="{AMBER}" stroke-width="1.5"/>'
        f'{_pixel_p(ocx - 10, ocy - 10, 4.4)}'
    )

    nodes_svg = []
    for label, nx, ny, col in RESEARCH_NODES:
        nw = max(84, len(label) * 6.5 + 20)
        nodes_svg.append(
            f'<line x1="{ocx}" y1="{ocy}" x2="{nx}" y2="{ny}" stroke="{col}" stroke-opacity="0.32" stroke-width="1.2"/>'
            f'<circle cx="{nx}" cy="{ny}" r="3.5" fill="{col}"/>'
            f'<rect x="{nx - nw / 2:.1f}" y="{ny - 12}" width="{nw:.1f}" height="24" rx="12" fill="#10141F" stroke="{col}" stroke-width="1.3"/>'
            f'<text x="{nx}" y="{ny + 3.2}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" font-weight="800" fill="{CREAM}">{esc(label)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Research Orbit Map and Profile Sign-off">
  <defs>
    <radialGradient id="orbGlow" cx="26%" cy="46%" r="38%">
      <stop offset="0%" stop-color="{INDIGO}" stop-opacity="0.26"/>
      <stop offset="100%" stop-color="#111520" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ctaGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{AMBER}"/>
      <stop offset="100%" stop-color="{ORANGE}"/>
    </linearGradient>
    <clipPath id="ofClip"><rect x="0" y="0" width="{w}" height="{h}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#ofClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="#111520"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#orbGlow)"/>

    <text x="28" y="32" font-family="{FONT_MONO}" font-size="9.2" font-weight="800" letter-spacing="1.2" fill="{INDIGO}">RESEARCH RADAR</text>
    {orbits}
    {"".join(nodes_svg)}

    <line x1="470" y1="26" x2="470" y2="232" stroke="{LINE}" stroke-width="1.2" stroke-dasharray="3,4"/>

    <rect x="498" y="30" width="374" height="196" rx="16" fill="{CREAM}"/>
    {_spark_star(838, 62, 13, ORANGE)}
    <rect x="524" y="54" width="128" height="22" rx="11" fill="{INK}"/>
    <text x="588" y="68.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="800" fill="{MINT}">FEB UGM · CLASS &#39;27</text>

    <text x="524" y="114" font-family="{FONT_SANS}" font-size="28" font-weight="900" letter-spacing="-0.8" fill="{INK}">Let&#39;s connect</text>
    <text x="524" y="144" font-family="{FONT_SANS}" font-size="22" font-weight="700" letter-spacing="-0.5" fill="#4A505C">research &amp; builds.</text>

    <rect x="524" y="166" width="214" height="36" rx="18" fill="{INK}"/>
    <circle cx="546" cy="184" r="9" fill="#A6CE39"/>
    <text x="546" y="187.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.4" font-weight="900" fill="{INK}">iD</text>
    <text x="562" y="187.5" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{CREAM}">{ORCID_ID}</text>

    <rect x="748" y="166" width="98" height="36" rx="18" fill="url(#ctaGrad)"/>
    <text x="797" y="188" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" font-weight="900" fill="{INK}">PROFILE ↗</text>

    <rect x="0" y="248" width="{w}" height="42" fill="#0B0E15"/>
    <line x1="0" y1="248" x2="{w}" y2="248" stroke="{LINE}"/>
    {_pixel_p(26, 261, 2.7)}
    <text x="50" y="273" font-family="{FONT_MONO}" font-size="9.2" font-weight="800" fill="{CREAM}">DEV.WAHYU / @{esc(HANDLE_TAG.upper())}</text>
    <text x="{w / 2:.0f}" y="273" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" fill="{MUTED}">{esc(LOCATION_LABEL)} · BUILT WITH PYTHON + GITHUB ACTIONS</text>
    <text x="{w - 26}" y="273" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" font-weight="800" fill="{AMBER}">{esc(DOMAIN_TEXT)}</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""


def main() -> None:
    (OUT_DIR / "links").mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "projects").mkdir(parents=True, exist_ok=True)

    user = fetch_github_data()
    metrics = compute_metrics(user)

    (OUT_DIR / "hero.svg").write_text(render_hero(metrics), encoding="utf-8")
    (OUT_DIR / "skyline.svg").write_text(render_skyline(metrics), encoding="utf-8")
    (OUT_DIR / "builds-banner.svg").write_text(render_projects_banner(), encoding="utf-8")
    (OUT_DIR / "stack-pins.svg").write_text(render_stack_and_pins(metrics), encoding="utf-8")
    (OUT_DIR / "orbit-footer.svg").write_text(render_orbit_footer(), encoding="utf-8")

    for slug, label, accent, kind, w in LINK_KEYS:
        (OUT_DIR / "links" / f"{slug}.svg").write_text(
            render_link_key(label, accent, kind, w), encoding="utf-8"
        )

    for proj in PROJECTS:
        (OUT_DIR / "projects" / f"{proj['slug']}.svg").write_text(
            render_project_card(proj, metrics), encoding="utf-8"
        )

    print(
        f"Generated Creative Quant Studio suite ({5 + len(LINK_KEYS) + len(PROJECTS)} SVGs) "
        f"in {OUT_DIR} for {USERNAME} ({metrics['total']} contributions)."
    )


if __name__ == "__main__":
    main()

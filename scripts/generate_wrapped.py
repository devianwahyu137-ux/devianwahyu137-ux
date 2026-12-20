"""Generate an editorial-modern, product-showcase GitHub Profile README suite for Devian Wahyu (@Peds).

V5.1 Upgrades (based on real product UIs & full live-profile audit):
  - Location pill dynamically auto-sized & simplified to "YOGYAKARTA" everywhere (zero overflow).
  - Redundant double "X" button replaced with a sleek centered X logo keycap.
  - 3D Skyline peak beacon headroom clamped so Nov/Dec peaks never touch top KPI pills.
  - Hero top-right coral sticker auto-swaps to "STREAK ND" when stars == 0 (shows stars once > 0).
  - Alternating Light/Dark rhythm for Featured Builds with bespoke vector UI mockups
    (no raw screenshots, no staging subdomain links, strict public-safe academic/project focus):
      * Meridian Market Intelligence (Warm Ivory Editorial + JKT/SIN/TYO Liquidity Globe)
      * Macroscope (peds-final)      (Obsidian + Amber Gold Scenario Simulator + 0.60 Sharpe)
      * PEDS Terminal DSS            (Dark Quant Terminal + Correlation Matrix + Equity Sparkline)
      * Portal Desa Surorejo         (Illustrated Javanese Terraced Rice Valley + Joglo Dawn)
      * Devian Portfolio             (Emerald Grid + Hanging Lanyard ID Pass, public-safe)
      * NEMOS                        (Crisp Mint-White MSME Audit & Portfolio Growth Card)
  - Taller, descending-sorted Stack Treemap so CSS & Other segments stay crisp and roomy.
  - Honest "ORCID ↗" CTA inside the cream footer card matching its actual link target.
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
LOCATION_LABEL = os.environ.get("LOCATION_LABEL", "YOGYAKARTA").strip() or "YOGYAKARTA"
ROLE_LINE = "B.Mgmt (Finance) @ UGM '27"
SHORT_LINE = "Markets, quant research & web craft."
DOMAIN_TEXT = "DEVIANWAHYU.SPACE"
ORCID_ID = "0009-0008-5590-3836"

BG = "#0D1117"
INK = "#0F1219"
PANEL = "#151923"
PANEL_2 = "#1C2130"
LINE = "#2A3142"
CREAM = "#F5EFE4"
CREAM_MUTED = "#B8B2A6"
MUTED = "#8B94A7"

MINT = "#2EE59D"
CORAL = "#FF5E7E"
ORANGE = "#FF7A3D"
AMBER = "#FFC145"
INDIGO = "#7C7BFF"
CYAN = "#38BDF8"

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
FONT_SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', 'DejaVu Serif', serif"
FONT_MONO = "'JetBrains Mono', 'SF Mono', 'DejaVu Sans Mono', Menlo, ui-monospace, monospace"

MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

PINS = [
    ("2026", "TOP 4 / 800", "PIDI BI Hackathon", MINT, INK, "trophy"),
    ("2026", "TOP 80", "FEKDI · NEMOS", AMBER, INK, "spark"),
    ("2026", "SILVER MEDAL", "TRACTION OU Trading", INDIGO, "#FFFFFF", "medal"),
    ("2026", "NAT. FINALIST", "Beyond Biz Plan · UC", CORAL, "#FFFFFF", "star"),
    ("2025", "1ST PLACE", "UGM BMC Pitching", CREAM, INK, "crown"),
]

RESEARCH_NODES = [
    ("ASSET PRICING", 132, 80, AMBER),
    ("TAIL RISK", 342, 74, CORAL),
    ("MICROSTRUCTURE", 98, 150, CYAN),
    ("ML ROBUSTNESS", 374, 150, MINT),
    ("TX COSTS", 142, 222, INDIGO),
    ("MACRO POLICY", 334, 220, ORANGE),
]

LINK_KEYS = [
    ("portfolio", "PORTFOLIO", AMBER, "globe", 112),
    ("linkedin", "LINKEDIN", CYAN, "in", 102),
    ("orcid", "ORCID", "#A6CE39", "id", 84),
    ("substack", "SUBSTACK", ORANGE, "bookmark", 106),
    ("medium", "MEDIUM", CREAM, "doc", 94),
    ("x", "", CREAM, "x", 46),
    ("youtube", "YOUTUBE", CORAL, "play", 100),
]

PROJECTS = [
    {"slug": "meridian", "repo": "meridian-market-intelligence"},
    {"slug": "macroscope", "repo": "peds-final"},
    {"slug": "peds-terminal", "repo": "peds-terminal"},
    {"slug": "beranda-surorejo", "repo": "beranda-surorejo"},
    {"slug": "peds-portfolio", "repo": "peds-portfolio"},
    {"slug": "nemos", "repo": None},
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
        top_langs.sort(key=lambda x: x["pct"], reverse=True)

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

    user_label = f"@{USERNAME.upper()}"
    user_pill_w = max(170, int(len(user_label) * 7.6 + 56))
    loc_clean = LOCATION_LABEL.upper()
    loc_x = 28 + user_pill_w + 10
    loc_pill_w = max(108, int(len(loc_clean) * 7.6 + 34))

    if m["total_stars"] > 0:
        tr_lbl, tr_val = "STARS", f"★ {m['total_stars']}"
    else:
        tr_lbl, tr_val = "STREAK", f"{m['longest_streak']}D"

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
        '<g transform="translate(356,252)">'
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

    <rect x="28" y="16" width="{user_pill_w}" height="26" rx="13" fill="{INK}" fill-opacity="0.72" stroke="{CREAM}" stroke-opacity="0.18"/>
    {_pixel_p(41, 21.5, 2.7)}
    <text x="64" y="32.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="0.8" fill="{CREAM}">{esc(user_label)}</text>

    <rect x="{loc_x}" y="16" width="{loc_pill_w}" height="26" rx="13" fill="{INK}" fill-opacity="0.58" stroke="{CREAM}" stroke-opacity="0.18"/>
    <text x="{loc_x + loc_pill_w / 2:.1f}" y="32.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" letter-spacing="0.9" fill="{CREAM_MUTED}">{esc(loc_clean)}</text>

    <rect x="{w - 190}" y="16" width="162" height="26" rx="13" fill="{MINT}" fill-opacity="0.15" stroke="{MINT}" stroke-opacity="0.52"/>
    <circle cx="{w - 174}" cy="29" r="3.5" fill="{MINT}" class="blink"/>
    <text x="{w - 162}" y="32.5" font-family="{FONT_MONO}" font-size="9.1" font-weight="800" letter-spacing="0.6" fill="{MINT}">FY{YEAR} · {scope_txt}</text>

    {_spark_star(414, 72, 12, AMBER, 0.95)}
    {_spark_star(446, 98, 7, CORAL, 0.85)}
    {_spark_star(22, 108, 8, MINT, 0.78)}
    {_spark_star(872, 124, 9, CYAN, 0.85)}
    {_spark_star(856, 286, 11, AMBER, 0.9)}
    <circle cx="436" cy="54" r="4.5" fill="{INDIGO}" opacity="0.85"/>
    <rect x="30" y="266" width="10" height="10" rx="2" fill="{ORANGE}" transform="rotate(22 35 271)" opacity="0.88"/>
    <circle cx="468" cy="184" r="4" fill="{CORAL}" opacity="0.85"/>

    <g transform="rotate(-2.2 122 76)">
      <rect x="32" y="64" width="182" height="24" rx="5" fill="{AMBER}"/>
      <text x="123" y="79.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.3" font-weight="800" letter-spacing="0.4" fill="{INK}">{esc(ROLE_LINE.upper())}</text>
    </g>
    <g transform="rotate(2.8 266 76)">
      <rect x="226" y="64" width="82" height="24" rx="5" fill="{INDIGO}"/>
      <text x="267" y="79.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" letter-spacing="0.7" fill="#FFFFFF">VOL. 05</text>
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
    <rect x="752" y="88" width="46" height="16" rx="4" fill="{MINT}" fill-opacity="0.16"/>
    <text x="775" y="99" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" font-weight="800" fill="{MINT}">OHLC</text>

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
    <text x="822" y="264" text-anchor="end" font-family="{FONT_MONO}" font-size="8.4" font-weight="700" fill="{CYAN}">MAX {m['peak_cnt']}/DAY</text>

    <g transform="rotate(-4.5 446 270)">
      <rect x="404" y="248" width="84" height="42" rx="10" fill="{MINT}"/>
      <text x="446" y="264" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.4" font-weight="800" fill="{INK}">REPOS</text>
      <text x="446" y="282.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="19" font-weight="900" fill="{INK}">{m['public_repos']}</text>
    </g>

    <g transform="rotate(4.5 828 74)">
      <rect x="788" y="56" width="84" height="34" rx="9" fill="{CORAL}"/>
      <text x="830" y="70" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="800" fill="#FFFFFF">{tr_lbl}</text>
      <text x="830" y="84.5" text-anchor="middle" font-family="{FONT_SANS}" font-size="14.5" font-weight="900" fill="#FFFFFF">{tr_val}</text>
    </g>

    <rect x="0" y="324" width="{w}" height="42" fill="url(#ribbonGrad)"/>
    <line x1="0" y1="324" x2="{w}" y2="324" stroke="{INK}" stroke-width="2"/>
    <text x="{w / 2:.0f}" y="350" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.0" font-weight="800" letter-spacing="0.4" fill="{INK}">{tape}</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="20" fill="none" stroke="{CREAM}" stroke-opacity="0.2" stroke-width="1.5"/>
</svg>"""


def _icon_svg(kind: str, col: str, cx: float = 16, cy: float = 17) -> str:
    if kind == "globe":
        return f'<circle cx="{cx}" cy="{cy}" r="6" fill="none" stroke="{col}" stroke-width="1.5"/><ellipse cx="{cx}" cy="{cy}" rx="2.7" ry="6" fill="none" stroke="{col}" stroke-width="1.2"/><line x1="{cx - 6}" y1="{cy}" x2="{cx + 6}" y2="{cy}" stroke="{col}" stroke-width="1.2"/>'
    if kind == "in":
        return f'<rect x="{cx - 6}" y="{cy - 6}" width="12" height="12" rx="2.5" fill="none" stroke="{col}" stroke-width="1.5"/><text x="{cx}" y="{cy + 3.2}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8" font-weight="900" fill="{col}">in</text>'
    if kind == "id":
        return f'<circle cx="{cx}" cy="{cy}" r="6.2" fill="{col}" fill-opacity="0.2" stroke="{col}" stroke-width="1.4"/><text x="{cx}" y="{cy + 2.8}" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.4" font-weight="900" fill="{col}">iD</text>'
    if kind == "bookmark":
        return f'<path d="M{cx - 4} {cy - 5.5} h8 v11.5 l-4-3 -4 3 z" fill="none" stroke="{col}" stroke-width="1.5" stroke-linejoin="round"/>'
    if kind == "doc":
        return f'<circle cx="{cx - 2.5}" cy="{cy}" r="3" fill="{col}"/><ellipse cx="{cx + 2.8}" cy="{cy}" rx="1.6" ry="2.8" fill="{col}"/><ellipse cx="{cx + 5.8}" cy="{cy}" rx="0.7" ry="2.4" fill="{col}"/>'
    if kind == "x":
        return f'<path d="M{cx - 5.2} {cy - 5.8} L{cx + 5.2} {cy + 5.8} M{cx + 5.2} {cy - 5.8} L{cx - 5.2} {cy + 5.8}" stroke="{col}" stroke-width="2.2" stroke-linecap="round"/>'
    if kind == "play":
        return f'<rect x="{cx - 6.5}" y="{cy - 4.8}" width="13" height="9.6" rx="2.5" fill="none" stroke="{col}" stroke-width="1.5"/><path d="M{cx - 1.4} {cy - 2.3} L{cx + 2.6} {cy} L{cx - 1.4} {cy + 2.3} Z" fill="{col}"/>'
    return ""


def render_link_key(label: str, accent: str, icon_kind: str, w: int) -> str:
    h = 38
    if not label:
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(icon_kind.upper())}">
  <rect x="0.75" y="3.5" width="{w - 1.5}" height="{h - 4.5}" rx="9" fill="#07090F"/>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 5}" rx="9" fill="{PANEL_2}" stroke="{accent}" stroke-opacity="0.42" stroke-width="1.3"/>
  {_icon_svg(icon_kind, accent, cx=w / 2, cy=17)}
</svg>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
  <rect x="0.75" y="3.5" width="{w - 1.5}" height="{h - 4.5}" rx="9" fill="#07090F"/>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 5}" rx="9" fill="{PANEL_2}" stroke="{accent}" stroke-opacity="0.42" stroke-width="1.3"/>
  {_icon_svg(icon_kind, accent, cx=16, cy=17)}
  <text x="29" y="20.4" font-family="{FONT_MONO}" font-size="9.8" font-weight="800" letter-spacing="0.6" fill="{CREAM}">{esc(label)}</text>
</svg>"""


def render_skyline(m: dict[str, Any]) -> str:
    w, h = 900, 336
    day_map: dict[dt.date, int] = m["day_map"]
    jan1 = dt.date(YEAR, 1, 1)
    start = jan1 - dt.timedelta(days=jan1.weekday())
    end = dt.date(YEAR, 12, 31)
    max_cnt = max(max(day_map.values()) if day_map else 1, 1)

    dx_col, dy_col = 13.0, -1.25
    dx_row, dy_row = 11.2, 8.2
    base_ox, base_oy = 68, 206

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
        z = 2.0 if cnt == 0 else (5.0 + (cnt / max_cnt) * 52.0)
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
        pill_y = max(68.0, py - 38.0)
        line_top = pill_y + 18.0
        pill_x = max(24.0, min(w - 108.0, px - 42.0))
        beacon_svg = (
            f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{line_top:.1f}" stroke="{CREAM}" stroke-width="1.2" stroke-dasharray="2,2"/>'
            f'<circle cx="{px:.1f}" cy="{line_top:.1f}" r="3" fill="{AMBER}"/>'
            f'<rect x="{pill_x:.1f}" y="{pill_y:.1f}" width="84" height="18" rx="9" fill="{AMBER}"/>'
            f'<text x="{pill_x + 42:.1f}" y="{pill_y + 11.8:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.9" font-weight="900" fill="{INK}">PEAK {m["peak_cnt"]}/DAY</text>'
        )

    month_svg = []
    for mo in range(12):
        first = dt.date(YEAR, mo + 1, 1)
        w_idx = max(0, min(52, (first - start).days // 7))
        mp = iso_pt(w_idx + 1.0, 7.8)
        month_svg.append(
            f'<text x="{mp[0]:.1f}" y="{mp[1] + 9:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" font-weight="700" fill="{MUTED}">{MONTH_NAMES[mo].upper()}</text>'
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
            f'<rect x="{sx}" y="16" width="{pw}" height="32" rx="8" fill="{bg}"/>'
            f'<text x="{sx + pw / 2:.1f}" y="27" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="800" fill="{ink}" opacity="0.72">{lbl}</text>'
            f'<text x="{sx + pw / 2:.1f}" y="42" text-anchor="middle" font-family="{FONT_SANS}" font-size="12.5" font-weight="900" fill="{ink}">{val}</text>'
        )
        sx += pw + 8

    mx0, my_base = 768, 298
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
    <radialGradient id="skyGlow" cx="48%" cy="50%" r="52%">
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

    <text x="28" y="32" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" letter-spacing="1.4" fill="{MINT}">3D CONTRIBUTION SKYLINE</text>
    <text x="28" y="49" font-family="{FONT_SANS}" font-size="17" font-weight="800" fill="{CREAM}">{YEAR} Output City</text>
    {"".join(pill_svg)}

    {platform_svg}
    {"".join(blocks)}
    {beacon_svg}
    {"".join(month_svg)}

    <rect x="28" y="288" width="10" height="10" rx="2" fill="#5B6AF0"/>
    <rect x="42" y="288" width="10" height="10" rx="2" fill="#38BDF8"/>
    <rect x="56" y="288" width="10" height="10" rx="2" fill="#2EE59D"/>
    <rect x="70" y="288" width="10" height="10" rx="2" fill="#FFC145"/>
    <text x="88" y="296.5" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" fill="{MUTED}">HEIGHT = DAILY COMMIT INTENSITY</text>

    {"".join(eq_bars)}
    <text x="868" y="313" text-anchor="end" font-family="{FONT_MONO}" font-size="7.5" fill="{MUTED}">MONTHLY · {esc(m['best_month_name'].upper())} PEAK</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""


def render_projects_banner() -> str:
    w, h = 900, 42
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Featured Builds Showcase Header">
  {_spark_star(16, 21, 9, AMBER, 0.95)}
  <text x="34" y="27" font-family="{FONT_SANS}" font-size="18" font-weight="900" letter-spacing="-0.3" fill="{CREAM}">Featured Builds</text>
  <rect x="190" y="10" width="90" height="22" rx="11" fill="{INDIGO}" fill-opacity="0.2" stroke="{INDIGO}" stroke-opacity="0.5"/>
  <text x="235" y="24.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" font-weight="800" fill="{INDIGO}">6 SHOWCASES</text>
  <line x1="296" y1="21" x2="700" y2="21" stroke="{LINE}" stroke-width="1.2" stroke-dasharray="3,4"/>
  <text x="892" y="24.5" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{MUTED}">CLICK ANY CARD TO EXPLORE ↗</text>
</svg>"""


def _lang_tag(lang: str, stars: int) -> str:
    return f"{lang} · ★{stars}" if stars > 0 else lang


def render_project_card(proj: dict[str, Any], m: dict[str, Any]) -> str:
    slug = proj["slug"]
    repo_name = proj["repo"]
    info = m["repo_map"].get(repo_name, {}) if repo_name else {}
    lang = (info.get("primaryLanguage") or {}).get("name") or ("TypeScript" if slug == "nemos" else "Web")
    stars = int(info.get("stargazerCount", 0))

    if slug == "meridian":
        w, h = 900, 272
        ltag = _lang_tag(lang, stars)
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Meridian Market Intelligence">
  <defs>
    <linearGradient id="merIvory" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FAF8F3"/>
      <stop offset="100%" stop-color="#EEEAE0"/>
    </linearGradient>
    <radialGradient id="globeSea" cx="38%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#ECE4D2"/>
      <stop offset="70%" stop-color="#CFC3AB"/>
      <stop offset="100%" stop-color="#A89A80"/>
    </radialGradient>
    <clipPath id="merClip"><rect x="0" y="0" width="{w}" height="{h}" rx="18"/></clipPath>
    <clipPath id="gClip"><circle cx="722" cy="158" r="34"/></clipPath>
  </defs>
  <g clip-path="url(#merClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#merIvory)"/>

    <rect x="0" y="0" width="{w}" height="32" fill="#111419"/>
    <text x="26" y="20" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" letter-spacing="0.6" fill="#E6E2D8">MERIDIAN DESK</text>
    <rect x="134" y="10" width="96" height="14" rx="3" fill="#1F2937"/>
    <text x="182" y="19.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="700" fill="{MINT}">BBCA +1.67%</text>
    <rect x="240" y="10" width="106" height="14" rx="3" fill="#1F2937"/>
    <text x="293" y="19.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="700" fill="{MINT}">BMRI +0.50%</text>
    <rect x="356" y="10" width="104" height="14" rx="3" fill="#1F2937"/>
    <text x="408" y="19.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="700" fill="#F5EFE4">BI-RATE 5.75%</text>
    <rect x="470" y="10" width="108" height="14" rx="3" fill="#1F2937"/>
    <text x="524" y="19.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="700" fill="{MINT}">SRBI 12M 7.12%</text>
    <rect x="588" y="10" width="110" height="14" rx="3" fill="#1F2937"/>
    <text x="643" y="19.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="700" fill="{CORAL}">USD/IDR 16,185</text>
    <text x="874" y="20" text-anchor="end" font-family="{FONT_MONO}" font-size="7.6" font-weight="700" fill="{MINT}">● ACTIVE IDX &amp; MACRO</text>

    <rect x="32" y="50" width="46" height="19" rx="4" fill="#111419"/>
    <text x="55" y="62.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="800" fill="{AMBER}">MRDN</text>
    <text x="88" y="62.5" font-family="{FONT_MONO}" font-size="8" font-weight="700" letter-spacing="1" fill="#6E6A60">INDEPENDENT EQUITY &amp; MACRO RESEARCH</text>

    <text x="32" y="106" font-family="{FONT_SERIF}" font-size="33" font-weight="700" fill="#121417">Meridian Market</text>
    <text x="32" y="144" font-family="{FONT_SERIF}" font-size="33" font-weight="700" fill="#121417">Intelligence.</text>

    <text x="32" y="176" font-family="{FONT_SANS}" font-size="11.5" fill="#4B4842">Primary-source research on banking, monetary policy,</text>
    <text x="32" y="193" font-family="{FONT_SANS}" font-size="11.5" fill="#4B4842">sovereign yield curves &amp; quantitative portfolio risk.</text>

    <rect x="32" y="216" width="114" height="32" rx="6" fill="#111419"/>
    <text x="89" y="235.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="#FAF8F3">OPEN REPO ↗</text>

    <rect x="156" y="216" width="108" height="32" rx="6" fill="#FFFFFF" stroke="#D5CFC1" stroke-width="1.2"/>
    <circle cx="174" cy="232" r="4" fill="#2F6FD6"/>
    <text x="184" y="235.5" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="#1A1D22">{esc(ltag)}</text>

    <rect x="274" y="216" width="112" height="32" rx="6" fill="#FFFFFF" stroke="#D5CFC1" stroke-width="1.2"/>
    <text x="330" y="235.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" font-weight="700" fill="#4B4842">KBMI 4 · MACRO</text>

    <rect x="444" y="48" width="428" height="206" rx="12" fill="#FFFFFF" stroke="#DDD7C8" stroke-width="1.3"/>
    <circle cx="462" cy="68" r="3" fill="#111419"/>
    <text x="472" y="71.5" font-family="{FONT_SERIF}" font-size="12.5" font-weight="700" fill="#121417">Market Liquidity Console</text>
    <rect x="782" y="58" width="74" height="18" rx="9" fill="#F4F1EA" stroke="#DCD6C8"/>
    <text x="819" y="70" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="#6E6A60">LIVE DESK</text>

    <rect x="460" y="84" width="396" height="22" rx="6" fill="#F3F0E8"/>
    <rect x="463" y="87" width="128" height="16" rx="4" fill="#FFFFFF" stroke="#E0DBD0"/>
    <text x="527" y="98" text-anchor="middle" font-family="{FONT_SANS}" font-size="8" font-weight="700" fill="#121417">Capital Flows</text>
    <text x="658" y="98" text-anchor="middle" font-family="{FONT_SANS}" font-size="8" fill="#6E6A60">Sovereign Curve</text>
    <text x="788" y="98" text-anchor="middle" font-family="{FONT_SANS}" font-size="8" fill="#6E6A60">KBMI 4 Matrix</text>

    <rect x="460" y="116" width="102" height="40" rx="7" fill="#F7F5EF" stroke="#E5E0D5"/>
    <text x="470" y="129" font-family="{FONT_MONO}" font-size="6.4" font-weight="700" fill="#7A756A">BI-RATE</text>
    <text x="470" y="147" font-family="{FONT_MONO}" font-size="13.5" font-weight="800" fill="#121417">5.75%</text>

    <rect x="568" y="116" width="102" height="40" rx="7" fill="#F7F5EF" stroke="#E5E0D5"/>
    <text x="578" y="129" font-family="{FONT_MONO}" font-size="6.4" font-weight="700" fill="#7A756A">SRBI 12M</text>
    <text x="578" y="147" font-family="{FONT_MONO}" font-size="13.5" font-weight="800" fill="#121417">7.12%</text>

    <rect x="460" y="162" width="102" height="40" rx="7" fill="#F7F5EF" stroke="#E5E0D5"/>
    <text x="470" y="175" font-family="{FONT_MONO}" font-size="6.4" font-weight="700" fill="#7A756A">INDOGB 10Y</text>
    <text x="470" y="193" font-family="{FONT_MONO}" font-size="13.5" font-weight="800" fill="#121417">6.82%</text>

    <rect x="568" y="162" width="102" height="40" rx="7" fill="#F7F5EF" stroke="#E5E0D5"/>
    <text x="578" y="175" font-family="{FONT_MONO}" font-size="6.4" font-weight="700" fill="#7A756A">USD / IDR</text>
    <text x="578" y="193" font-family="{FONT_MONO}" font-size="13" font-weight="800" fill="#121417">16,185</text>

    <!-- Stylized Vector Globe neatly bounded inside 678..856 x 116..202 -->
    <rect x="678" y="116" width="178" height="86" rx="8" fill="#F6F3EC" stroke="#E5E0D5"/>
    <g clip-path="url(#gClip)">
      <circle cx="722" cy="158" r="34" fill="url(#globeSea)"/>
      <ellipse cx="722" cy="158" rx="16" ry="34" fill="none" stroke="#FFFFFF" stroke-opacity="0.38" stroke-width="0.8"/>
      <line x1="688" y1="158" x2="756" y2="158" stroke="#FFFFFF" stroke-opacity="0.38" stroke-width="0.8"/>
      <path d="M 692 142 Q 722 148 752 142" fill="none" stroke="#FFFFFF" stroke-opacity="0.32" stroke-width="0.7"/>
      <path d="M 702 128 Q 724 132 732 144 Q 720 150 712 142 Q 704 146 698 136 Z" fill="#8D8069"/>
      <path d="M 710 154 Q 720 151 726 157 Q 718 162 708 158 Z" fill="#7A6E59"/>
      <path d="M 728 161 Q 738 159 742 166 Q 732 169 726 165 Z" fill="#7A6E59"/>
      <path d="M 738 138 Q 746 135 750 144 Q 744 148 738 143 Z" fill="#8D8069"/>
      <path d="M 722 162 Q 734 148 742 142" fill="none" stroke="#111419" stroke-width="1.2" stroke-dasharray="2,1.6"/>
      <circle cx="722" cy="162" r="3.2" fill="#111419" stroke="#FFFFFF" stroke-width="1.1"/>
      <circle cx="742" cy="142" r="2.2" fill="#111419"/>
    </g>
    <circle cx="722" cy="158" r="34" fill="none" stroke="#C5B9A2" stroke-width="1"/>
    <text x="768" y="143" font-family="{FONT_MONO}" font-size="8.0" font-weight="800" fill="#121417">JKT · BEI</text>
    <text x="768" y="156" font-family="{FONT_MONO}" font-size="6.9" font-weight="700" fill="#1E8A5E">+1.28T Flow</text>
    <text x="768" y="173" font-family="{FONT_MONO}" font-size="6.8" fill="#6E6A60">SIN · TYO</text>
    <text x="768" y="185" font-family="{FONT_MONO}" font-size="6.8" fill="#6E6A60">NYC · LON</text>

    <!-- Bottom Row: City Pill Selector + Dark Data Source Bar -->
    <rect x="460" y="214" width="42" height="22" rx="11" fill="#111419"/>
    <text x="481" y="228" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.1" font-weight="800" fill="#FFFFFF">JKT</text>
    <rect x="508" y="214" width="36" height="22" rx="11" fill="#F3F0E8"/>
    <text x="526" y="228" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.0" font-weight="700" fill="#6E6A60">NYC</text>
    <rect x="550" y="214" width="36" height="22" rx="11" fill="#F3F0E8"/>
    <text x="568" y="228" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.0" font-weight="700" fill="#6E6A60">TYO</text>
    <rect x="592" y="214" width="36" height="22" rx="11" fill="#F3F0E8"/>
    <text x="610" y="228" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.0" font-weight="700" fill="#6E6A60">SIN</text>
    <rect x="634" y="214" width="36" height="22" rx="11" fill="#F3F0E8"/>
    <text x="652" y="228" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.0" font-weight="700" fill="#6E6A60">LON</text>

    <rect x="678" y="211" width="178" height="28" rx="7" fill="#111419"/>
    <text x="767" y="228" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="700" fill="{MINT}">IDX · BI SEKI · OJK</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#D5CFC1" stroke-width="1.3"/>
</svg>"""

    if slug == "nemos":
        w, h = 900, 238
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="NEMOS MSME Financing Platform">
  <defs>
    <linearGradient id="nemBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#F7FBF9"/>
      <stop offset="100%" stop-color="#E7F3ED"/>
    </linearGradient>
    <linearGradient id="nemArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0F9D6B" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#0F9D6B" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="nemClip"><rect x="0" y="0" width="{w}" height="{h}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#nemClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#nemBg)"/>
    <circle cx="820" cy="40" r="140" fill="#2EE59D" opacity="0.14"/>

    <rect x="28" y="18" width="22" height="22" rx="6" fill="#0F172A"/>
    <text x="39" y="32.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="900" fill="{MINT}">N</text>
    <text x="58" y="33.5" font-family="{FONT_SANS}" font-size="13" font-weight="800" fill="#0F172A">Nemos</text>
    <rect x="122" y="20" width="160" height="19" rx="9.5" fill="#D5EFE3"/>
    <text x="202" y="32.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.1" font-weight="800" fill="#0E6F4E">★ TOP 4 / 800 · BI HACKATHON</text>

    <text x="28" y="90" font-family="{FONT_SANS}" font-size="30" font-weight="900" letter-spacing="-0.8" fill="#0F172A">MSME Funding</text>
    <text x="28" y="124" font-family="{FONT_SERIF}" font-size="27" font-style="italic" font-weight="700" fill="#0E8A5E">with transparent audits.</text>
    <text x="28" y="152" font-family="{FONT_SANS}" font-size="11.2" fill="#475569">AI credit scoring &amp; revenue-based financing</text>
    <text x="28" y="168" font-family="{FONT_SANS}" font-size="11.2" fill="#475569">concept built for Indonesian MSMEs · FEKDI Top 80.</text>

    <rect x="28" y="186" width="136" height="32" rx="16" fill="#0F172A"/>
    <text x="96" y="205.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="#FFFFFF">NEMOS.WEB.ID ↗</text>
    <rect x="174" y="186" width="102" height="32" rx="16" fill="#FFFFFF" stroke="#CBD5E1"/>
    <text x="225" y="205.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" font-weight="700" fill="#0E6F4E">LIVE DEMO</text>

    <rect x="478" y="26" width="394" height="188" rx="14" fill="#FFFFFF" stroke="#D1E4DA" stroke-width="1.4"/>
    <text x="500" y="48" font-family="{FONT_MONO}" font-size="7.4" font-weight="700" letter-spacing="0.8" fill="#64748B">TOTAL PORTFOLIO</text>
    <rect x="782" y="36" width="68" height="18" rx="9" fill="#DCFCE7"/>
    <text x="816" y="48" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.4" font-weight="800" fill="#0E8A5E">↗ +3.2%</text>
    <text x="500" y="72" font-family="{FONT_SANS}" font-size="22" font-weight="900" fill="#0F172A">Rp 15.750.000</text>

    <path d="M 500 108 L 548 103 L 596 105 L 644 96 L 692 98 L 740 88 L 788 85 L 850 76 L 850 118 L 500 118 Z" fill="url(#nemArea)"/>
    <path d="M 500 108 L 548 103 L 596 105 L 644 96 L 692 98 L 740 88 L 788 85 L 850 76" fill="none" stroke="#0E8A5E" stroke-width="2.2" stroke-linecap="round"/>
    <circle cx="850" cy="76" r="3.4" fill="#0E8A5E"/>

    <rect x="500" y="128" width="350" height="22" rx="6" fill="#F8FAFC"/>
    <rect x="508" y="132" width="14" height="14" rx="4" fill="#0F172A"/>
    <text x="515" y="142" text-anchor="middle" font-family="{FONT_MONO}" font-size="7" font-weight="800" fill="#FFFFFF">K</text>
    <text x="530" y="142.5" font-family="{FONT_SANS}" font-size="9.5" font-weight="700" fill="#0F172A">Kedai Kopi Senja · Yogyakarta</text>
    <rect x="796" y="132" width="46" height="14" rx="7" fill="#DCFCE7"/>
    <text x="819" y="141.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="800" fill="#0E8A5E">Grade A</text>

    <rect x="500" y="154" width="350" height="22" rx="6" fill="#F8FAFC"/>
    <rect x="508" y="158" width="14" height="14" rx="4" fill="#0F172A"/>
    <text x="515" y="168" text-anchor="middle" font-family="{FONT_MONO}" font-size="7" font-weight="800" fill="#FFFFFF">T</text>
    <text x="530" y="168.5" font-family="{FONT_SANS}" font-size="9.5" font-weight="700" fill="#0F172A">Tani Makmur Organik · Malang</text>
    <rect x="796" y="158" width="46" height="14" rx="7" fill="#DCFCE7"/>
    <text x="819" y="167.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="800" fill="#0E8A5E">Grade A</text>

    <rect x="500" y="180" width="350" height="22" rx="6" fill="#F8FAFC"/>
    <rect x="508" y="184" width="14" height="14" rx="4" fill="#0F172A"/>
    <text x="515" y="194" text-anchor="middle" font-family="{FONT_MONO}" font-size="7" font-weight="800" fill="#FFFFFF">B</text>
    <text x="530" y="194.5" font-family="{FONT_SANS}" font-size="9.5" font-weight="700" fill="#0F172A">Batik Cempaka · Solo</text>
    <rect x="796" y="184" width="46" height="14" rx="7" fill="#FEF3C7"/>
    <text x="819" y="193.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="800" fill="#B45309">Grade B</text>

    <!-- Floating +24.5% pill shifted clear of Batik Cempaka [B] badge! -->
    <rect x="358" y="178" width="110" height="40" rx="10" fill="#FFFFFF" stroke="#BFE3D2" stroke-width="1.4"/>
    <rect x="368" y="189" width="18" height="18" rx="5" fill="#DCFCE7"/>
    <path d="M 372 201 L 376 196 L 379 199 L 383 193" fill="none" stroke="#0E8A5E" stroke-width="1.6" stroke-linecap="round"/>
    <text x="393" y="194" font-family="{FONT_MONO}" font-size="6.1" font-weight="700" fill="#64748B">OMZET GROWTH</text>
    <text x="393" y="209" font-family="{FONT_SANS}" font-size="13.5" font-weight="900" fill="#0E8A5E">+24.5%</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#C5E0D3" stroke-width="1.3"/>
</svg>"""

    w, h = 442, 256
    ltag = _lang_tag(lang, stars)

    if slug == "macroscope":
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Macroscope Macro Scenario Simulator">
  <defs>
    <linearGradient id="msBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E1810"/>
      <stop offset="55%" stop-color="#121112"/>
      <stop offset="100%" stop-color="#0E1716"/>
    </linearGradient>
    <radialGradient id="msGlow" cx="56%" cy="46%" r="48%">
      <stop offset="0%" stop-color="#E5A93C" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#121112" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="msClip"><rect x="0" y="0" width="{w}" height="{h}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#msClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#msBg)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#msGlow)"/>

    <rect x="24" y="20" width="394" height="156" rx="12" fill="#0B0C0E" stroke="#3D311E" stroke-width="1.3"/>
    <rect x="25" y="21" width="392" height="28" rx="11" fill="#111214"/>
    <rect x="25" y="38" width="392" height="11" fill="#111214"/>
    <line x1="25" y1="49" x2="417" y2="49" stroke="#262118"/>
    <polygon points="39,35 45,27 51,35 45,39" fill="#2DD4BF"/>
    <text x="57" y="37" font-family="{FONT_MONO}" font-size="8.2" font-weight="900" letter-spacing="0.6" fill="#F5EFE4">MACROSCOPE</text>
    <rect x="274" y="28" width="66" height="14" rx="7" fill="#0E2E26" stroke="#2DD4BF" stroke-opacity="0.45"/>
    <text x="307" y="37.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="6" font-weight="800" fill="#2DD4BF">● OPTIMAL</text>
    <circle cx="364" cy="35" r="8" fill="none" stroke="#2A261E" stroke-width="2.4"/>
    <circle cx="364" cy="35" r="8" fill="none" stroke="#E5A93C" stroke-width="2.4" stroke-dasharray="28 52" transform="rotate(-90 364 35)"/>
    <text x="378" y="37.5" font-family="{FONT_MONO}" font-size="7.5" font-weight="800" fill="#E5A93C">53/100</text>

    <rect x="38" y="59" width="234" height="84" rx="9" fill="#16130E" stroke="#5A421C" stroke-width="1"/>
    <rect x="49" y="69" width="66" height="13" rx="6.5" fill="#3A2B12"/>
    <text x="82" y="78" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.8" font-weight="800" fill="#E5A93C">MODERATE RISK</text>
    <text x="49" y="99" font-family="{FONT_SANS}" font-size="11.5" font-weight="800" fill="#F5EFE4">Monetary Tightening</text>
    <text x="49" y="113" font-family="{FONT_MONO}" font-size="6.4" fill="#9CA3AF">SCENARIO: HIGH-FOR-LONGER</text>
    <rect x="49" y="122" width="88" height="10" rx="5" fill="#2A2318"/>
    <rect x="49" y="122" width="56" height="10" rx="5" fill="#E5A93C"/>

    <text x="224" y="88" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.8" font-weight="700" fill="#9C8A6E">SHARPE</text>
    <text x="224" y="118" text-anchor="middle" font-family="{FONT_SANS}" font-size="30" font-weight="900" fill="#E5A93C">0.60</text>
    <text x="224" y="131" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.6" fill="#7D705C">RFR: SBN 10Y</text>

    <rect x="282" y="59" width="122" height="39" rx="7" fill="#13151A" stroke="#262A34"/>
    <text x="292" y="73" font-family="{FONT_MONO}" font-size="6.2" font-weight="700" fill="#8B94A7">BI RATE</text>
    <text x="292" y="90" font-family="{FONT_MONO}" font-size="13" font-weight="800" fill="#F5EFE4">5.50%</text>
    <text x="394" y="89" text-anchor="end" font-family="{FONT_MONO}" font-size="6.2" fill="#2DD4BF">HOLD</text>

    <rect x="282" y="104" width="122" height="39" rx="7" fill="#13151A" stroke="#262A34"/>
    <text x="292" y="118" font-family="{FONT_MONO}" font-size="6.2" font-weight="700" fill="#8B94A7">INFLATION</text>
    <text x="292" y="135" font-family="{FONT_MONO}" font-size="13" font-weight="800" fill="#F5EFE4">3.08%</text>
    <text x="394" y="134" text-anchor="end" font-family="{FONT_MONO}" font-size="6.2" fill="#E5A93C">YOY</text>

    <rect x="114" y="150" width="214" height="19" rx="9.5" fill="#141312" stroke="#E5A93C" stroke-opacity="0.65" stroke-width="1"/>
    <text x="128" y="162" font-family="{FONT_MONO}" font-size="6.8" fill="#B8AA92">✦ Ask macro scenario simulator...</text>
    <text x="316" y="162" text-anchor="end" font-family="{FONT_MONO}" font-size="7.5" fill="#E5A93C">➤</text>

    <rect x="0" y="192" width="{w}" height="64" fill="{INK}" fill-opacity="0.94"/>
    <line x1="0" y1="192" x2="{w}" y2="192" stroke="#30281C"/>
    <rect x="20" y="206" width="48" height="18" rx="4" fill="#E5A93C"/>
    <text x="44" y="218" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="900" fill="{INK}">MSCP</text>
    <text x="78" y="220" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{CREAM}">Macroscope</text>
    <text x="20" y="241" font-family="{FONT_MONO}" font-size="8.5" fill="{MUTED}">{esc(ltag)} · MACRO SCENARIO SIMULATOR</text>
    <text x="{w - 20}" y="241" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="#E5A93C">VIEW ↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="#3D311E" stroke-width="1.3"/>
</svg>"""

    if slug == "peds-terminal":
        mat_cols = [
            [MINT, "#2D7A5E", CORAL, "#4A5270"],
            ["#2D7A5E", MINT, AMBER, CYAN],
            [CORAL, AMBER, MINT, INDIGO],
            ["#4A5270", CYAN, INDIGO, MINT],
        ]
        mat_svg = []
        for r in range(4):
            for c in range(4):
                mat_svg.append(
                    f'<rect x="{258 + c * 28}" y="{70 + r * 20}" width="23" height="16" rx="3" fill="{mat_cols[r][c]}" opacity="0.9"/>'
                )
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="PEDS Terminal DSS">
  <defs>
    <linearGradient id="ptBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#192338"/>
      <stop offset="60%" stop-color="#151924"/>
      <stop offset="100%" stop-color="#1D172B"/>
    </linearGradient>
    <clipPath id="ptClip"><rect x="0" y="0" width="{w}" height="{h}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#ptClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#ptBg)"/>
    <circle cx="380" cy="30" r="110" fill="{CYAN}" opacity="0.16"/>
    <rect x="24" y="20" width="394" height="156" rx="12" fill="#0B0F17" stroke="{CYAN}" stroke-opacity="0.34" stroke-width="1.2"/>
    <rect x="25" y="21" width="392" height="24" rx="11" fill="#141A27"/>
    <rect x="25" y="34" width="392" height="11" fill="#141A27"/>
    <circle cx="41" cy="33" r="3.2" fill="{CORAL}"/><circle cx="53" cy="33" r="3.2" fill="{AMBER}"/><circle cx="65" cy="33" r="3.2" fill="{MINT}"/>
    <text x="82" y="36" font-family="{FONT_MONO}" font-size="8" fill="{MUTED}">peds-terminal / dss</text>
    <text x="44" y="72" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{MINT}">$ scan</text>
    <text x="84" y="72" font-family="{FONT_MONO}" font-size="9" fill="{CREAM}">--regime</text>
    <rect x="44" y="84" width="144" height="6" rx="3" fill="{INDIGO}" opacity="0.72"/>
    <rect x="44" y="96" width="108" height="6" rx="3" fill="{AMBER}" opacity="0.88"/>
    <rect x="44" y="108" width="166" height="6" rx="3" fill="{MINT}" opacity="0.68"/>
    <rect x="44" y="124" width="186" height="36" rx="6" fill="#131926" stroke="#222C42"/>
    <path d="M 52 150 L 76 142 L 100 146 L 124 134 L 148 138 L 172 130 L 196 132 L 222 128" fill="none" stroke="{CYAN}" stroke-width="1.8" stroke-linecap="round"/>
    <circle cx="222" cy="128" r="2.6" fill="{MINT}"/>
    <text x="258" y="63" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="{MUTED}">CORR MATRIX</text>
    {"".join(mat_svg)}
    <rect x="258" y="152" width="107" height="10" rx="5" fill="#192132"/>
    <rect x="258" y="152" width="76" height="10" rx="5" fill="{MINT}" opacity="0.85"/>

    <rect x="0" y="192" width="{w}" height="64" fill="{INK}" fill-opacity="0.94"/>
    <line x1="0" y1="192" x2="{w}" y2="192" stroke="{LINE}"/>
    <rect x="20" y="206" width="48" height="18" rx="4" fill="{CYAN}"/>
    <text x="44" y="218" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="900" fill="{INK}">PEDS</text>
    <text x="78" y="220" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{CREAM}">PEDS Terminal DSS</text>
    <text x="20" y="241" font-family="{FONT_MONO}" font-size="8.5" fill="{MUTED}">{esc(ltag)} · CROSS-ASSET DSS</text>
    <text x="{w - 20}" y="241" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="{CYAN}">VIEW ↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""

    if slug == "beranda-surorejo":
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Portal Desa Surorejo">
  <defs>
    <linearGradient id="srSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1E3C32"/>
      <stop offset="55%" stop-color="#4A6B4A"/>
      <stop offset="100%" stop-color="#C89B54"/>
    </linearGradient>
    <linearGradient id="srBack" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0E3026"/>
      <stop offset="100%" stop-color="#1F4F3E"/>
    </linearGradient>
    <clipPath id="srClip"><rect x="0" y="0" width="{w}" height="{h}" rx="16"/></clipPath>
    <clipPath id="srWin"><rect x="24" y="20" width="394" height="156" rx="12"/></clipPath>
  </defs>
  <g clip-path="url(#srClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#srBack)"/>
    <circle cx="380" cy="40" r="100" fill="{AMBER}" opacity="0.16"/>

    <g clip-path="url(#srWin)">
      <rect x="24" y="20" width="394" height="156" fill="url(#srSky)"/>
      <circle cx="328" cy="58" r="24" fill="#FDE68A" opacity="0.55"/>
      <circle cx="328" cy="58" r="14" fill="#FEF3C7" opacity="0.8"/>

      <path d="M 24 106 Q 112 52 210 88 T 418 76 L 418 176 L 24 176 Z" fill="#1D4035" opacity="0.85"/>
      <path d="M 24 104 Q 140 94 252 140 L 252 176 L 24 176 Z" fill="#1A5437"/>
      <path d="M 24 118 Q 124 112 224 150 L 214 156 Q 120 120 24 126 Z" fill="#2FA358" opacity="0.85"/>
      <path d="M 24 134 Q 116 128 202 164 L 188 172 Q 108 138 24 142 Z" fill="#46BE64" opacity="0.85"/>
      <path d="M 24 150 Q 102 146 168 176 L 24 176 Z" fill="#1B6939"/>

      <path d="M 190 176 Q 290 112 418 106 L 418 176 Z" fill="#163F2B"/>
      <path d="M 238 148 Q 320 128 418 128 L 418 136 Q 320 136 244 154 Z" fill="#2E8F4E" opacity="0.72"/>
      <g transform="translate(306,120)">
        <rect x="4" y="10" width="22" height="12" fill="#E8DCC8"/>
        <polygon points="0,11 15,0 30,11" fill="#8C3F28"/>
      </g>
      <g transform="translate(342,110)">
        <rect x="4" y="12" width="28" height="14" fill="#EFE4D0"/>
        <polygon points="0,13 18,0 36,13" fill="#9E4A2E"/>
        <rect x="14" y="18" width="6" height="8" fill="#6E4427"/>
      </g>
      <g transform="translate(378,128)">
        <rect x="3" y="9" width="20" height="10" fill="#E2D5BE"/>
        <polygon points="0,10 13,1 26,10" fill="#7C3420"/>
      </g>
      <rect x="24" y="20" width="394" height="156" fill="#0B1B15" opacity="0.34"/>

      <circle cx="44" cy="37" r="7" fill="#FFFFFF"/>
      <text x="56" y="40" font-family="{FONT_SANS}" font-size="8.4" font-weight="800" fill="#FFFFFF">Desa Surorejo</text>
      <rect x="246" y="29" width="156" height="16" rx="8" fill="#0B1B15" fill-opacity="0.5"/>
      <rect x="250" y="31.5" width="42" height="11" rx="5.5" fill="#FFFFFF" fill-opacity="0.22"/>
      <text x="271" y="39.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.6" font-weight="700" fill="#FFFFFF">Beranda</text>
      <text x="315" y="39.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.6" fill="#E2ECE7">Profil</text>
      <text x="349" y="39.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.6" fill="#E2ECE7">UMKM</text>
      <text x="380" y="39.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.6" fill="#E2ECE7">Peta</text>

      <rect x="136" y="64" width="170" height="16" rx="8" fill="#0B1B15" fill-opacity="0.52" stroke="#2EE59D" stroke-opacity="0.45"/>
      <text x="221" y="74.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.2" font-weight="700" fill="#E7FBF1">● Sistem Informasi Desa &amp; UMKM</text>

      <text x="221" y="108" text-anchor="middle" font-family="{FONT_SANS}" font-size="26" font-weight="900" letter-spacing="-0.6" fill="#FFFFFF">Desa Surorejo</text>
      <text x="221" y="125" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.2" fill="#E6F0EC">Portal desa <tspan fill="#34D399" font-weight="700">transparan</tspan>, mandiri &amp; layanan publik.</text>

      <rect x="136" y="138" width="84" height="21" rx="10.5" fill="#16A34A"/>
      <text x="178" y="151.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="800" fill="#FFFFFF">Layanan Desa</text>
      <rect x="226" y="138" width="86" height="21" rx="10.5" fill="#0B1B15" fill-opacity="0.55" stroke="#FFFFFF" stroke-opacity="0.4"/>
      <text x="269" y="151.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="#FFFFFF">Direktori UMKM</text>
    </g>
    <rect x="24" y="20" width="394" height="156" rx="12" fill="none" stroke="{MINT}" stroke-opacity="0.3" stroke-width="1.2"/>

    <rect x="0" y="192" width="{w}" height="64" fill="{INK}" fill-opacity="0.94"/>
    <line x1="0" y1="192" x2="{w}" y2="192" stroke="{LINE}"/>
    <rect x="20" y="206" width="48" height="18" rx="4" fill="{MINT}"/>
    <text x="44" y="218" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="900" fill="{INK}">SRRJ</text>
    <text x="78" y="220" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{CREAM}">Portal Desa Surorejo</text>
    <text x="20" y="241" font-family="{FONT_MONO}" font-size="8.5" fill="{MUTED}">{esc(ltag)} · PORTALDESASUROREJO.COM</text>
    <text x="{w - 20}" y="241" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="{MINT}">LIVE ↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Devian Portfolio">
  <defs>
    <linearGradient id="dpBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#071512"/>
      <stop offset="55%" stop-color="#091318"/>
      <stop offset="100%" stop-color="#0C1720"/>
    </linearGradient>
    <pattern id="dpGrid" width="18" height="18" patternUnits="userSpaceOnUse">
      <path d="M 18 0 L 0 0 0 18" fill="none" stroke="#18382F" stroke-width="0.7"/>
    </pattern>
    <linearGradient id="idTop" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E6F5C"/>
      <stop offset="100%" stop-color="#0D3B32"/>
    </linearGradient>
    <clipPath id="dpClip"><rect x="0" y="0" width="{w}" height="{h}" rx="16"/></clipPath>
    <clipPath id="dpWin"><rect x="24" y="20" width="394" height="156" rx="12"/></clipPath>
  </defs>
  <g clip-path="url(#dpClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#dpBg)"/>

    <g clip-path="url(#dpWin)">
      <rect x="24" y="20" width="394" height="156" fill="#07100F"/>
      <rect x="24" y="20" width="394" height="156" fill="url(#dpGrid)"/>
      <rect x="200" y="54" width="6" height="44" rx="1" fill="{MINT}" opacity="0.1"/>
      <rect x="220" y="70" width="6" height="32" rx="1" fill="{CORAL}" opacity="0.08"/>
      <rect x="240" y="44" width="6" height="58" rx="1" fill="{MINT}" opacity="0.12"/>
      <rect x="330" y="64" width="6" height="48" rx="1" fill="{MINT}" opacity="0.1"/>
      <rect x="350" y="82" width="6" height="30" rx="1" fill="{MINT}" opacity="0.08"/>

      <circle cx="40" cy="36" r="3" fill="{MINT}"/>
      <text x="48" y="39" font-family="{FONT_MONO}" font-size="8" font-weight="900" fill="#FFFFFF">PEDS</text>
      <rect x="78" y="29" width="64" height="14" rx="4" fill="#101B1B" stroke="#23423D"/>
      <text x="110" y="38.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.6" fill="#8EA7A3">Command ⌘K</text>
      <text x="398" y="39" text-anchor="end" font-family="{FONT_MONO}" font-size="5.8" fill="#8EA7A3">Projects · Insights · CV</text>

      <path d="M 96 18 L 106 58 L 86 58 Z" fill="none" stroke="#1E7B64" stroke-width="5"/>
      <rect x="52" y="54" width="88" height="114" rx="9" fill="#0F1C1C" stroke="{MINT}" stroke-opacity="0.6" stroke-width="1.3"/>
      <rect x="52" y="54" width="88" height="14" rx="8" fill="url(#idTop)"/>
      <text x="61" y="63.5" font-family="{FONT_MONO}" font-size="5.2" font-weight="800" fill="{MINT}">● PEDS // QUANT</text>
      <rect x="64" y="74" width="64" height="44" rx="5" fill="#1B282A" stroke="#2D5750"/>
      <circle cx="96" cy="91" r="10" fill="{AMBER}" opacity="0.88"/>
      <path d="M 80 118 Q 96 102 112 118 Z" fill="#E8E1D3" opacity="0.85"/>
      <text x="96" y="132" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.2" font-weight="800" fill="#FFFFFF">Devian Wahyu</text>
      <rect x="66" y="140" width="24" height="9" rx="4.5" fill="#10362F"/>
      <text x="78" y="146.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="4.6" fill="{MINT}">QUANT</text>
      <rect x="94" y="140" width="18" height="9" rx="4.5" fill="#10362F"/>
      <text x="103" y="146.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="4.6" fill="{CYAN}">AI</text>
      <rect x="116" y="140" width="16" height="9" rx="4.5" fill="{AMBER}"/>

      <rect x="150" y="64" width="64" height="16" rx="4" fill="#0B191B" stroke="#1F564F"/>
      <text x="182" y="74" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.2" font-weight="700" fill="{CYAN}">MACRO_FEED</text>

      <rect x="228" y="66" width="84" height="15" rx="4" fill="#0F2D27"/>
      <text x="270" y="76" text-anchor="middle" font-family="{FONT_MONO}" font-size="5.6" font-weight="800" fill="{MINT}">PORTFOLIO V2</text>
      <text x="228" y="102" font-family="{FONT_SANS}" font-size="16" font-weight="900" fill="#FFFFFF">Devian Wahyu</text>
      <text x="228" y="119" font-family="{FONT_SANS}" font-size="9.2" font-weight="700" fill="{MINT}">Markets &amp; Web Systems</text>
      <rect x="228" y="132" width="86" height="20" rx="5" fill="#FFFFFF"/>
      <text x="271" y="144.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.2" font-weight="900" fill="#07100F">Explore Work</text>
      <rect x="320" y="132" width="76" height="20" rx="5" fill="#101B20" stroke="#2D4A52"/>
      <text x="358" y="144.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.2" font-weight="700" fill="#DCECE9">Journal</text>
    </g>
    <rect x="24" y="20" width="394" height="156" rx="12" fill="none" stroke="{MINT}" stroke-opacity="0.28" stroke-width="1.2"/>

    <rect x="0" y="192" width="{w}" height="64" fill="{INK}" fill-opacity="0.94"/>
    <line x1="0" y1="192" x2="{w}" y2="192" stroke="{LINE}"/>
    <rect x="20" y="206" width="48" height="18" rx="4" fill="{INDIGO}"/>
    <text x="44" y="218" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="900" fill="#FFFFFF">PORT</text>
    <text x="78" y="220" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{CREAM}">Devian Portfolio</text>
    <text x="20" y="241" font-family="{FONT_MONO}" font-size="8.5" fill="{MUTED}">{esc(ltag)} · DEVIANWAHYU.SPACE</text>
    <text x="{w - 20}" y="241" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="{INDIGO}">LIVE ↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="{LINE}" stroke-width="1.3"/>
</svg>"""


def render_stack_and_pins(m: dict[str, Any]) -> str:
    w, h = 900, 302
    langs = m["top_langs"] or [{"name": "TypeScript", "pct": 100.0, "c1": "#2F6FD6", "c2": "#1D4A96"}]

    tx, ty, tw, th = 24, 66, 408, 212
    gap = 6
    tiles_svg = []
    p0 = max(36.0, min(60.0, langs[0]["pct"])) / 100.0
    w0 = int(tw * p0) - gap // 2
    wr = tw - w0 - gap
    rx = tx + w0 + gap

    l0 = langs[0]
    tiles_svg.append(
        f'<rect x="{tx}" y="{ty}" width="{w0}" height="{th}" rx="14" fill="{l0["c1"]}"/>'
        f'<text x="{tx + w0 - 14}" y="{ty + th - 16}" text-anchor="end" font-family="{FONT_MONO}" font-size="50" font-weight="900" fill="{l0["c2"]}" opacity="0.55">&lt;/&gt;</text>'
        f'<text x="{tx + 18}" y="{ty + 34}" font-family="{FONT_MONO}" font-size="10" font-weight="800" fill="#FFFFFF" opacity="0.86">{esc(l0["name"].upper())}</text>'
        f'<text x="{tx + 16}" y="{ty + 96}" font-family="{FONT_SANS}" font-size="52" font-weight="900" letter-spacing="-2" fill="#FFFFFF">{l0["pct"]:.0f}%</text>'
    )

    rest = langs[1:5]
    if len(rest) == 1:
        r0 = rest[0]
        tiles_svg.append(
            f'<rect x="{rx}" y="{ty}" width="{wr}" height="{th}" rx="14" fill="{r0["c1"]}"/>'
            f'<text x="{rx + 14}" y="{ty + 32}" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" fill="#FFFFFF">{esc(r0["name"].upper())}</text>'
            f'<text x="{rx + 14}" y="{ty + 80}" font-family="{FONT_SANS}" font-size="36" font-weight="900" fill="#FFFFFF">{r0["pct"]:.1f}%</text>'
        )
    elif len(rest) >= 2:
        ht = int(th * 0.45) - gap // 2
        hb = th - ht - gap
        r0 = rest[0]
        tiles_svg.append(
            f'<rect x="{rx}" y="{ty}" width="{wr}" height="{ht}" rx="12" fill="{r0["c1"]}"/>'
            f'<text x="{rx + wr - 10}" y="{ty + ht - 10}" text-anchor="end" font-family="{FONT_MONO}" font-size="26" font-weight="900" fill="{r0["c2"]}" opacity="0.55">In[]</text>'
            f'<text x="{rx + 14}" y="{ty + 26}" font-family="{FONT_MONO}" font-size="8.6" font-weight="800" fill="#FFFFFF" opacity="0.92">{esc(r0["name"].upper())}</text>'
            f'<text x="{rx + 14}" y="{ty + 66}" font-family="{FONT_SANS}" font-size="30" font-weight="900" fill="#FFFFFF">{r0["pct"]:.1f}%</text>'
        )
        sub = rest[1:]
        by = ty + ht + gap
        if len(sub) == 1:
            s0 = sub[0]
            tiles_svg.append(
                f'<rect x="{rx}" y="{by}" width="{wr}" height="{hb}" rx="12" fill="{s0["c1"]}"/>'
                f'<text x="{rx + 14}" y="{by + 28}" font-family="{FONT_MONO}" font-size="8.8" font-weight="800" fill="{INK}">{esc(s0["name"].upper())}</text>'
                f'<text x="{rx + 14}" y="{by + 72}" font-family="{FONT_SANS}" font-size="28" font-weight="900" fill="{INK}">{s0["pct"]:.1f}%</text>'
            )
        elif len(sub) == 2:
            sw = (wr - gap) // 2
            for j, s_item in enumerate(sub):
                sx_j = rx + j * (sw + gap)
                ink_j = INK if s_item["name"] == "JavaScript" else "#FFFFFF"
                tiles_svg.append(
                    f'<rect x="{sx_j}" y="{by}" width="{sw}" height="{hb}" rx="12" fill="{s_item["c1"]}"/>'
                    f'<text x="{sx_j + 12}" y="{by + 26}" font-family="{FONT_MONO}" font-size="8" font-weight="800" fill="{ink_j}">{esc(s_item["name"].upper())}</text>'
                    f'<text x="{sx_j + 12}" y="{by + 68}" font-family="{FONT_SANS}" font-size="22" font-weight="900" fill="{ink_j}">{s_item["pct"]:.1f}%</text>'
                )
        else:
            sw1 = int(wr * 0.49) - gap // 2
            sw2 = wr - sw1 - gap
            sx2 = rx + sw1 + gap
            sh_half = (hb - gap) // 2
            s0, s1, s2 = sub[0], sub[1], sub[2]
            ink0 = INK if s0["name"] == "JavaScript" else "#FFFFFF"
            tiles_svg.append(
                f'<rect x="{rx}" y="{by}" width="{sw1}" height="{hb}" rx="12" fill="{s0["c1"]}"/>'
                f'<text x="{rx + 11}" y="{by + 28}" font-family="{FONT_MONO}" font-size="7.6" font-weight="800" fill="{ink0}">{esc(s0["name"].upper())}</text>'
                f'<text x="{rx + 11}" y="{by + 68}" font-family="{FONT_SANS}" font-size="22" font-weight="900" fill="{ink0}">{s0["pct"]:.1f}%</text>'
                f'<rect x="{sx2}" y="{by}" width="{sw2}" height="{sh_half}" rx="10" fill="{s1["c1"]}"/>'
                f'<text x="{sx2 + 11}" y="{by + 20}" font-family="{FONT_MONO}" font-size="7.2" font-weight="800" fill="#FFFFFF" opacity="0.9">{esc(s1["name"].upper())}</text>'
                f'<text x="{sx2 + 11}" y="{by + 40}" font-family="{FONT_SANS}" font-size="16" font-weight="900" fill="#FFFFFF">{s1["pct"]:.1f}%</text>'
                f'<rect x="{sx2}" y="{by + sh_half + gap}" width="{sw2}" height="{hb - sh_half - gap}" rx="10" fill="{s2["c1"]}"/>'
                f'<text x="{sx2 + 11}" y="{by + sh_half + gap + 20}" font-family="{FONT_MONO}" font-size="7.2" font-weight="800" fill="#FFFFFF" opacity="0.9">{esc(s2["name"].upper())}</text>'
                f'<text x="{sx2 + 11}" y="{by + sh_half + gap + 40}" font-family="{FONT_SANS}" font-size="16" font-weight="900" fill="#FFFFFF">{s2["pct"]:.1f}%</text>'
            )

    pin_positions = [
        (476, 70, 192, 62, -2.0),
        (680, 72, 192, 62, 2.2),
        (478, 146, 192, 58, 1.5),
        (682, 146, 192, 58, -1.8),
        (548, 218, 258, 56, -0.7),
    ]
    pins_svg = []
    for (px, py, pw, ph, rot), (yr, head, sub, bg, fg, ic) in zip(pin_positions, PINS):
        if ic == "trophy":
            ico = f'<path d="M{px + 18} {py + 18} h14 v8 a7 7 0 0 1 -14 0 z M{px + 25} {py + 33} v6 M{px + 19} {py + 39} h12" fill="none" stroke="{fg}" stroke-width="2.1" stroke-linecap="round"/>'
        elif ic == "crown":
            ico = f'<path d="M{px + 16} {py + 35} L{px + 18} {py + 21} L{px + 25} {py + 28} L{px + 32} {py + 21} L{px + 34} {py + 35} Z" fill="{fg}"/>'
        elif ic == "medal":
            ico = f'<circle cx="{px + 25}" cy="{py + 33}" r="8" fill="none" stroke="{fg}" stroke-width="2"/><path d="M{px + 21} {py + 17} L{px + 25} {py + 24} L{px + 29} {py + 17}" fill="none" stroke="{fg}" stroke-width="2"/>'
        elif ic == "spark":
            ico = _spark_star(px + 25, py + ph / 2, 9, fg)
        else:
            ico = f'<polygon points="{px + 25},{py + 18} {px + 28},{py + 25} {px + 35},{py + 25} {px + 29},{py + 30} {px + 31},{py + 37} {px + 25},{py + 33} {px + 19},{py + 37} {px + 21},{py + 30} {px + 15},{py + 25} {px + 22},{py + 25}" fill="{fg}"/>'
        pins_svg.append(
            f'<g transform="rotate({rot} {px + pw / 2:.1f} {py + ph / 2:.1f})">'
            f'<rect x="{px + 3}" y="{py + 4}" width="{pw}" height="{ph}" rx="12" fill="#07090F" opacity="0.72"/>'
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{bg}" stroke="{INK}" stroke-width="1.5"/>'
            f'{ico}'
            f'<text x="{px + 48}" y="{py + ph / 2 - 4:.1f}" font-family="{FONT_SANS}" font-size="13.5" font-weight="900" fill="{fg}">{esc(head)}</text>'
            f'<text x="{px + 48}" y="{py + ph / 2 + 12.5:.1f}" font-family="{FONT_MONO}" font-size="7.0" font-weight="700" fill="{fg}" opacity="0.82">{esc(yr)} · {esc(sub)}</text>'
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
        nw = max(92, int(len(label) * 6.8 + 26))
        nodes_svg.append(
            f'<line x1="{ocx}" y1="{ocy}" x2="{nx}" y2="{ny}" stroke="{col}" stroke-opacity="0.32" stroke-width="1.2"/>'
            f'<circle cx="{nx}" cy="{ny}" r="3.5" fill="{col}"/>'
            f'<rect x="{nx - nw / 2:.1f}" y="{ny - 12}" width="{nw:.1f}" height="24" rx="12" fill="#10141F" stroke="{col}" stroke-width="1.3"/>'
            f'<text x="{nx}" y="{ny + 3.2}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" font-weight="800" fill="{CREAM}">{esc(label)}</text>'
        )

    loc_clean = LOCATION_LABEL.upper()

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Research Orbit Map and ORCID Sign-off">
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
    <text x="797" y="188" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" font-weight="900" fill="{INK}">ORCID ↗</text>

    <rect x="0" y="248" width="{w}" height="42" fill="#0B0E15"/>
    <line x1="0" y1="248" x2="{w}" y2="248" stroke="{LINE}"/>
    {_pixel_p(26, 261, 2.7)}
    <text x="50" y="273" font-family="{FONT_MONO}" font-size="9.2" font-weight="800" fill="{CREAM}">DEV.WAHYU / @{esc(HANDLE_TAG.upper())}</text>
    <text x="{w / 2:.0f}" y="273" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" fill="{MUTED}">{esc(loc_clean)} · BUILT WITH PYTHON + GITHUB ACTIONS</text>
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
        f"Generated V5.1 Showcase Suite ({5 + len(LINK_KEYS) + len(PROJECTS)} SVGs) "
        f"in {OUT_DIR} for {USERNAME} ({metrics['total']} contributions)."
    )


if __name__ == "__main__":
    main()

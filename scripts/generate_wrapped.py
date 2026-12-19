"""Generate self-hosted 2026 Quant Wrapped SVG cards for GitHub Profile README."""
from __future__ import annotations

import datetime as dt
import html
import json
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
# KONFIGURASI PROFIL (Bebas diedit sesuai selera)
# ==========================================================
DISPLAY_NAME = os.environ.get("DISPLAY_NAME", "Peds")
SUBTITLE = os.environ.get(
    "PROFILE_SUBTITLE",
    "Management (Finance) @ UGM · Quant Research & Fintech Builder · Yogyakarta",
)
# Format: (nama_repo_asli, judul_tampilan_pendek, ticker, kategori)
FEATURED_REPOS = [
    ("meridian-market-intelligence", "Meridian Intel", "MRDN", "Quant Research"),
    ("peds-terminal", "PEDS Terminal", "PEDS", "Decision Support"),
    ("beranda-surorejo", "Portal Surorejo", "SRRJ", "Civic Transparency"),
    ("peds-portfolio", "Devian Space", "PORT", "Portfolio Engine"),
]

# ==========================================================
# PALET WARNA: QUANT TERMINAL x EDITORIAL NEO-BENTO
# ==========================================================
BG = "#09090B"
SURFACE = "#111114"
SURFACE_2 = "#18181B"
BORDER = "#27272A"
TEXT_MAIN = "#F4F4F5"
TEXT_MUTED = "#A1A1AA"

EMERALD = "#00E599"
CORAL = "#FF5C77"
VIOLET = "#A08BFF"
GOLD = "#FFB800"
COBALT = "#3B82F6"
INK = "#09090B"

FONT_SANS = "'Inter', 'Segoe UI', 'Helvetica Neue', system-ui, -apple-system, sans-serif"
FONT_MONO = "'JetBrains Mono', 'SF Mono', 'DejaVu Sans Mono', Menlo, ui-monospace, monospace"

MONTH_LABELS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DAY_FULL = ["Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays", "Saturdays", "Sundays"]

LANG_FALLBACK_COLORS = {
    "TypeScript": "#3178C6",
    "JavaScript": "#F7DF1E",
    "Python": "#00E599",
    "HTML": "#FF6B4A",
    "CSS": "#A08BFF",
    "SQL": "#FFB800",
    "Jupyter Notebook": "#FF8C42",
    "Shell": "#4ADE80",
}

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
        primaryLanguage {
          name
          color
        }
        languages(first: 8, orderBy: { field: SIZE, direction: DESC }) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
  }
}
"""


def fetch_github_data() -> dict[str, Any]:
    if not GITHUB_TOKEN:
        raise RuntimeError("GITHUB_TOKEN belum diset di environment variable.")

    from_dt = f"{YEAR}-01-01T00:00:00Z"
    to_dt = f"{YEAR}-12-31T23:59:59Z"
    payload = json.dumps(
        {
            "query": QUERY,
            "variables": {"login": USERNAME, "from": from_dt, "to": to_dt},
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": f"{USERNAME}-wrapped-generator",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"GitHub API HTTP {exc.code}: {body}") from exc

    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")
    return data["data"]["user"]


def compute_metrics(user: dict[str, Any]) -> dict[str, Any]:
    calendar = user["contributionsCollection"]["contributionCalendar"]
    total_contributions = int(calendar["totalContributions"])

    day_map: dict[dt.date, int] = {}
    for week in calendar["weeks"]:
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

    today_utc = dt.datetime.now(dt.timezone.utc).date()
    cutoff = min(today_utc, dt.date(YEAR, 12, 31))
    days_until_today = [(d, cnt) for d, cnt in days if d <= cutoff]

    longest_streak = 0
    running = 0
    for _, cnt in days_until_today:
        if cnt > 0:
            running += 1
            if running > longest_streak:
                longest_streak = running
        else:
            running = 0

    current_streak = 0
    idx = len(days_until_today) - 1
    if idx >= 0 and days_until_today[idx][0] == today_utc and days_until_today[idx][1] == 0:
        idx -= 1
    while idx >= 0 and days_until_today[idx][1] > 0:
        current_streak += 1
        idx -= 1

    best_month_idx = max(range(12), key=lambda i: monthly[i])
    best_month_name = MONTH_NAMES[best_month_idx]
    best_month_val = monthly[best_month_idx]

    if weekday_counts:
        best_day_idx = max(weekday_counts, key=lambda k: weekday_counts[k])
        best_day_val = weekday_counts[best_day_idx]
    else:
        best_day_idx, best_day_val = 0, 0

    repos = user["repositories"]["nodes"]
    public_repo_count = int(user["repositories"]["totalCount"])
    total_stars = sum(int(r["stargazerCount"]) for r in repos)
    repo_map = {r["name"]: r for r in repos}

    lang_sizes: defaultdict[str, int] = defaultdict(int)
    lang_colors: dict[str, str] = {}
    for r in repos:
        for edge in r["languages"]["edges"]:
            name = edge["node"]["name"]
            size = int(edge["size"])
            lang_sizes[name] += size
            color = edge["node"]["color"] or LANG_FALLBACK_COLORS.get(name, "#71717A")
            lang_colors[name] = color

    total_lang_bytes = sum(lang_sizes.values()) or 1
    sorted_langs = sorted(lang_sizes.items(), key=lambda kv: kv[1], reverse=True)
    top_langs = []
    if len(sorted_langs) <= 5:
        for name, size in sorted_langs:
            top_langs.append(
                {
                    "name": name,
                    "pct": round(size * 100 / total_lang_bytes, 1),
                    "color": lang_colors.get(name, "#71717A"),
                }
            )
    else:
        shown_bytes = 0
        for name, size in sorted_langs[:4]:
            shown_bytes += size
            top_langs.append(
                {
                    "name": name,
                    "pct": round(size * 100 / total_lang_bytes, 1),
                    "color": lang_colors.get(name, "#71717A"),
                }
            )
        other_bytes = total_lang_bytes - shown_bytes
        if other_bytes > 0:
            top_langs.append(
                {
                    "name": "Other",
                    "pct": round(other_bytes * 100 / total_lang_bytes, 1),
                    "color": "#52525B",
                }
            )

    if top_langs:
        diff = round(100.0 - sum(item["pct"] for item in top_langs), 1)
        top_langs[-1]["pct"] = round(max(0.0, top_langs[-1]["pct"] + diff), 1)

    return {
        "total": total_contributions,
        "monthly": monthly,
        "active_days": active_days,
        "longest_streak": longest_streak,
        "current_streak": current_streak,
        "best_month_idx": best_month_idx,
        "best_month_name": best_month_name,
        "best_month_val": best_month_val,
        "best_day_name": DAY_NAMES[best_day_idx],
        "best_day_full": DAY_FULL[best_day_idx],
        "best_day_val": best_day_val,
        "total_stars": total_stars,
        "public_repos": public_repo_count,
        "followers": int(user["followers"]["totalCount"]),
        "top_langs": top_langs,
        "repo_map": repo_map,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def render_hero(m: dict[str, Any]) -> str:
    w, h = 900, 316
    monthly = m["monthly"]
    cum = []
    acc = 0
    for val in monthly:
        acc += val
        cum.append(acc)
    max_cum = max(cum) or 1

    cx0, cy0, cw, ch = 534, 96, 308, 124
    points = []
    candles = []
    max_m = max(monthly) or 1
    for i in range(12):
        px = cx0 + (i * cw / 11)
        py = cy0 + ch - (cum[i] / max_cum) * (ch - 14)
        points.append((px, py))

        bar_h = max(3.0, (monthly[i] / max_m) * 44)
        bx = px - 5
        by = cy0 + ch - bar_h
        bcol = EMERALD if i == m["best_month_idx"] and monthly[i] > 0 else "#27272A"
        candles.append(
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="10" height="{bar_h:.1f}" rx="2" fill="{bcol}" opacity="0.9"/>'
        )

    line_d = " ".join(
        f"{'M' if i == 0 else 'L'} {px:.1f} {py:.1f}" for i, (px, py) in enumerate(points)
    )
    area_d = f"{line_d} L {points[-1][0]:.1f} {cy0 + ch:.1f} L {points[0][0]:.1f} {cy0 + ch:.1f} Z"
    last_x, last_y = points[-1]

    lead_lang = m["top_langs"][0]["name"] if m["top_langs"] else "TS"
    ticker_text = (
        f"● {YEAR} OUTPUT: {m['total']:,}   |   "
        f"ACTIVE: {m['active_days']}D   |   "
        f"STREAK: {m['longest_streak']}D   |   "
        f"STACK: {esc(lead_lang).upper()}   |   "
        f"REPOS: {m['public_repos']}   |   "
        f"PEAK: {m['best_month_name'].upper()} ({m['best_month_val']})   |   "
        f"DEVIANWAHYU.SPACE"
    )

    month_labels_svg = "".join(
        f'<text x="{cx0 + i * cw / 11:.1f}" y="{cy0 + ch + 18}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{TEXT_MUTED}">{MONTH_LABELS[i]}</text>'
        for i in range(12)
    )

    # Escape subtitle safely (handles raw "&" if user passes via env var)
    clean_subtitle = esc(SUBTITLE.replace("&amp;", "&"))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(DISPLAY_NAME)} {YEAR} Quant Wrapped Hero">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0D0D12"/>
      <stop offset="60%" stop-color="#09090B"/>
      <stop offset="100%" stop-color="#071912"/>
    </linearGradient>
    <linearGradient id="curveFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0.0"/>
    </linearGradient>
    <pattern id="gridDots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="#27272A" opacity="0.55"/>
    </pattern>
    <clipPath id="bottomRound">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="20"/>
    </clipPath>
  </defs>
  <style>
    .pulse {{ animation: pulseDot 2.2s ease-in-out infinite; transform-origin: {last_x:.1f}px {last_y:.1f}px; }}
    .liveBlink {{ animation: blinkLive 1.8s ease-in-out infinite; }}
    @keyframes pulseDot {{
      0%, 100% {{ transform: scale(1); opacity: 0.7; }}
      50% {{ transform: scale(2.1); opacity: 0; }}
    }}
    @keyframes blinkLive {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .pulse, .liveBlink {{ animation: none; }}
    }}
  </style>

  <g clip-path="url(#bottomRound)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#bgGrad)"/>
    <rect x="0" y="42" width="{w}" height="{h - 84}" fill="url(#gridDots)" opacity="0.7"/>

    <!-- Terminal Chrome Bar -->
    <rect x="0" y="0" width="{w}" height="41" fill="#111116"/>
    <line x1="0" y1="41" x2="{w}" y2="41" stroke="{BORDER}" stroke-width="1"/>
    <circle cx="24" cy="21" r="5" fill="#FF5F56"/>
    <circle cx="42" cy="21" r="5" fill="#FFBD2E"/>
    <circle cx="60" cy="21" r="5" fill="#27C93F"/>
    <text x="82" y="25" font-family="{FONT_MONO}" font-size="11.5" fill="{TEXT_MUTED}">{esc(USERNAME)} / wrapped-{YEAR}.terminal</text>

    <!-- Live Sync Pill -->
    <rect x="{w - 154}" y="10" width="132" height="22" rx="11" fill="#0A291D" stroke="{EMERALD}" stroke-opacity="0.45" stroke-width="1"/>
    <circle cx="{w - 138}" cy="21" r="3.5" fill="{EMERALD}" class="liveBlink"/>
    <text x="{w - 127}" y="25" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" fill="{EMERALD}">AUTO-SYNCED</text>

    <!-- Left Headline Block -->
    <text x="38" y="88" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.4" fill="{GOLD}">QUANT BUILDER REPORT · @{esc(USERNAME).upper()}</text>
    <text x="36" y="142" font-family="{FONT_SANS}" font-size="50" font-weight="800" letter-spacing="-1.5" fill="{TEXT_MAIN}">{esc(DISPLAY_NAME + ("'" if DISPLAY_NAME.endswith(("s", "S")) else "'s"))} {YEAR}</text>
    <text x="36" y="190" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="-1.4" fill="{EMERALD}">Code Wrapped<tspan fill="{GOLD}">.</tspan></text>
    <text x="38" y="220" font-family="{FONT_SANS}" font-size="11.8" fill="{TEXT_MUTED}">{clean_subtitle}</text>

    <!-- Tag Chips -->
    <rect x="38" y="236" width="98" height="22" rx="6" fill="{SURFACE_2}" stroke="{BORDER}"/>
    <text x="87" y="251" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.8" fill="{TEXT_MAIN}">FEB UGM &#39;27</text>
    <rect x="144" y="236" width="128" height="22" rx="6" fill="{SURFACE_2}" stroke="{BORDER}"/>
    <text x="208" y="251" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.8" fill="{TEXT_MAIN}">MULTI-ASSET LAB</text>
    <rect x="280" y="236" width="122" height="22" rx="6" fill="{SURFACE_2}" stroke="{BORDER}"/>
    <text x="341" y="251" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.8" fill="{EMERALD}">{m['public_repos']} PUBLIC REPOS</text>

    <!-- Right Equity Curve Card -->
    <rect x="514" y="60" width="350" height="198" rx="14" fill="{SURFACE}" fill-opacity="0.95" stroke="{BORDER}" stroke-width="1"/>
    <text x="534" y="83" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" letter-spacing="0.9" fill="{TEXT_MUTED}">CUMULATIVE OUTPUT ({YEAR})</text>
    <text x="844" y="83" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{EMERALD}">▲ {m['total']:,}</text>

    <line x1="{cx0}" y1="{cy0 + 24}" x2="{cx0 + cw}" y2="{cy0 + 24}" stroke="{BORDER}" stroke-dasharray="3,4"/>
    <line x1="{cx0}" y1="{cy0 + 64}" x2="{cx0 + cw}" y2="{cy0 + 64}" stroke="{BORDER}" stroke-dasharray="3,4"/>
    <line x1="{cx0}" y1="{cy0 + 104}" x2="{cx0 + cw}" y2="{cy0 + 104}" stroke="{BORDER}" stroke-dasharray="3,4"/>

    {"".join(candles)}
    <path d="{area_d}" fill="url(#curveFill)"/>
    <path d="{line_d}" fill="none" stroke="{EMERALD}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>

    <circle cx="{last_x:.1f}" cy="{last_y:.1f}" r="5.5" fill="{EMERALD}" class="pulse"/>
    <circle cx="{last_x:.1f}" cy="{last_y:.1f}" r="4.5" fill="{EMERALD}" stroke="{SURFACE}" stroke-width="2"/>

    {month_labels_svg}

    <!-- Bottom Ticker Strip -->
    <line x1="0" y1="{h - 42}" x2="{w}" y2="{h - 42}" stroke="{BORDER}" stroke-width="1"/>
    <rect x="0" y="{h - 41}" width="{w}" height="41" fill="#0D0D11"/>
    <text x="{w / 2:.0f}" y="{h - 17}" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.5" fill="{TEXT_MUTED}">{ticker_text}</text>
  </g>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="20" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
</svg>"""


def render_stats_grid(m: dict[str, Any]) -> str:
    w, h = 900, 392
    monthly = m["monthly"]
    max_m = max(monthly) or 1

    bars_svg = []
    bar_area_x = 34
    bar_area_w = 492
    bar_base_y = 192
    bar_max_h = 62
    slot_w = bar_area_w / 12
    for i, val in enumerate(monthly):
        bh = max(4.0, (val / max_m) * bar_max_h) if val > 0 else 4.0
        bx = bar_area_x + i * slot_w + 5
        bw = slot_w - 10
        by = bar_base_y - bh
        is_peak = i == m["best_month_idx"] and val > 0
        fill = INK if is_peak else "#047857"
        opacity = "1" if is_peak else "0.4"
        bars_svg.append(
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="{fill}" opacity="{opacity}"/>'
        )
        bars_svg.append(
            f'<text x="{bx + bw / 2:.1f}" y="{bar_base_y + 16}" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="{700 if is_peak else 500}" fill="{INK}">{MONTH_LABELS[i]}</text>'
        )

    total_str = f"{m['total']:,}"
    note_x = min(385, 52 + len(total_str) * 52)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{YEAR} Contribution Metrics Grid">
  <!-- TILE 1: TOTAL CONTRIBUTIONS -->
  <rect x="0" y="0" width="560" height="222" rx="22" fill="{EMERALD}"/>
  <text x="34" y="38" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{INK}" opacity="0.82">CONTRIBUTIONS · {YEAR}</text>
  <rect x="404" y="21" width="126" height="24" rx="12" fill="{INK}" fill-opacity="0.12"/>
  <text x="467" y="37" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{INK}">{m['active_days']} ACTIVE DAYS</text>
  <text x="32" y="112" font-family="{FONT_SANS}" font-size="76" font-weight="800" letter-spacing="-3" fill="{INK}">{total_str}</text>
  <text x="{note_x}" y="94" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{INK}" opacity="0.72">total commits, PRs</text>
  <text x="{note_x}" y="110" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{INK}" opacity="0.72">&amp; GitHub actions</text>
  {"".join(bars_svg)}

  <!-- TILE 2: LONGEST STREAK -->
  <rect x="576" y="0" width="324" height="222" rx="22" fill="{CORAL}"/>
  <text x="608" y="38" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{INK}" opacity="0.82">LONGEST STREAK</text>
  <path d="M852 24 c4 6 10 10 10 18 a10 10 0 1 1 -20 0 c0 -5 3 -9 6 -12 c0 4 2 6 4 6 c1 -4 1 -8 0 -12 z" fill="{INK}" fill-opacity="0.2"/>
  <text x="606" y="126" font-family="{FONT_SANS}" font-size="82" font-weight="800" letter-spacing="-3" fill="{INK}">{m['longest_streak']}</text>
  <text x="608" y="158" font-family="{FONT_SANS}" font-size="19" font-weight="700" fill="{INK}">{"day" if m['longest_streak'] == 1 else "days"} in a row</text>
  <rect x="608" y="176" width="218" height="26" rx="8" fill="{INK}" fill-opacity="0.12"/>
  <text x="717" y="193" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{INK}">CURRENT STREAK: {m['current_streak']} {"DAY" if m['current_streak'] == 1 else "DAYS"}</text>

  <!-- TILE 3: PEAK MONTH -->
  <rect x="0" y="238" width="289" height="154" rx="22" fill="{VIOLET}"/>
  <text x="28" y="272" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{INK}" opacity="0.78">PEAK MONTH</text>
  <text x="26" y="336" font-family="{FONT_SANS}" font-size="58" font-weight="800" letter-spacing="-2" fill="{INK}">{esc(m['best_month_name'])}</text>
  <text x="28" y="366" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{INK}" opacity="0.76">{m['best_month_val']} CONTRIBUTIONS</text>

  <!-- TILE 4: PEAK DAY -->
  <rect x="305" y="238" width="289" height="154" rx="22" fill="{GOLD}"/>
  <text x="333" y="272" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{INK}" opacity="0.78">PEAK DAY</text>
  <text x="331" y="336" font-family="{FONT_SANS}" font-size="58" font-weight="800" letter-spacing="-2" fill="{INK}">{esc(m['best_day_name'])}</text>
  <text x="333" y="366" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{INK}" opacity="0.76">{m['best_day_val']} ON {esc(m['best_day_full']).upper()}</text>

  <!-- TILE 5: STARS EARNED -->
  <rect x="610" y="238" width="290" height="154" rx="22" fill="{COBALT}"/>
  <text x="638" y="272" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="#FFFFFF" opacity="0.85">STARS EARNED</text>
  <path d="M854 256 L859 270 L873 275 L859 280 L854 294 L849 280 L835 275 L849 270 Z" fill="#FFFFFF" opacity="0.92"/>
  <text x="636" y="336" font-family="{FONT_SANS}" font-size="58" font-weight="800" letter-spacing="-2" fill="#FFFFFF">{m['total_stars']}</text>
  <text x="638" y="366" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="#FFFFFF" opacity="0.85">ACROSS {m['public_repos']} PUBLIC REPOS</text>
</svg>"""


def render_top_languages(m: dict[str, Any]) -> str:
    w, h = 900, 178
    bar_x, bar_y, bar_w, bar_h = 34, 72, 832, 24

    segments = []
    curr_x = bar_x
    langs = m["top_langs"] or [{"name": "TypeScript", "pct": 100.0, "color": "#3178C6"}]
    for idx, lang in enumerate(langs):
        seg_w = (lang["pct"] / 100.0) * bar_w
        if idx == len(langs) - 1:
            seg_w = (bar_x + bar_w) - curr_x
        if seg_w > 0:
            segments.append(
                f'<rect x="{curr_x:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="{bar_h}" fill="{lang["color"]}"/>'
            )
            curr_x += seg_w

    legend_items = []
    col_w = bar_w / min(len(langs), 5)
    for idx, lang in enumerate(langs):
        lx = bar_x + idx * col_w
        legend_items.append(
            f'<circle cx="{lx + 6:.1f}" cy="126" r="5.5" fill="{lang["color"]}"/>'
            f'<text x="{lx + 18:.1f}" y="130" font-family="{FONT_SANS}" font-size="13.5" font-weight="700" fill="{TEXT_MAIN}">{esc(lang["name"])}</text>'
            f'<text x="{lx + 18:.1f}" y="148" font-family="{FONT_MONO}" font-size="11.5" fill="{TEXT_MUTED}">{lang["pct"]:.1f}%</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Stack Allocation and Top Languages">
  <defs>
    <clipPath id="langBarClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="12"/>
    </clipPath>
  </defs>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="20" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="34" y="42" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{TEXT_MUTED}">STACK ALLOCATION · BY CODE VOLUME</text>
  <text x="{w - 34}" y="42" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{TEXT_MUTED}">SYNCED {esc(m['updated_utc'])}</text>

  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="12" fill="{SURFACE_2}"/>
  <g clip-path="url(#langBarClip)">
    {"".join(segments)}
  </g>

  {"".join(legend_items)}
</svg>"""


def render_spotlight(m: dict[str, Any]) -> str:
    w, h = 900, 152
    repo_map = m["repo_map"]
    gap = 14
    card_w = (w - 3 * gap) / 4
    accent_cycle = [EMERALD, GOLD, VIOLET, COBALT]

    cards = []
    for i, (rname, display_title, ticker, tag) in enumerate(FEATURED_REPOS):
        cx = i * (card_w + gap)
        info = repo_map.get(rname, {})
        lang = (info.get("primaryLanguage") or {}).get("name") or "Web"
        lcol = (info.get("primaryLanguage") or {}).get("color") or accent_cycle[i]
        stars = int(info.get("stargazerCount", 0))
        cards.append(
            f'<rect x="{cx + 0.75:.1f}" y="1" width="{card_w - 1.5:.1f}" height="{h - 2}" rx="18" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.5"/>'
            f'<rect x="{cx + 18:.1f}" y="20" width="52" height="20" rx="5" fill="{accent_cycle[i]}" fill-opacity="0.16"/>'
            f'<text x="{cx + 44:.1f}" y="34" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{accent_cycle[i]}">{esc(ticker)}</text>'
            f'<text x="{cx + card_w - 18:.1f}" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{TEXT_MUTED}">★ {stars}</text>'
            f'<text x="{cx + 18:.1f}" y="74" font-family="{FONT_SANS}" font-size="15.5" font-weight="700" fill="{TEXT_MAIN}">{esc(display_title)}</text>'
            f'<text x="{cx + 18:.1f}" y="94" font-family="{FONT_MONO}" font-size="10.5" fill="{TEXT_MUTED}">{esc(tag)}</text>'
            f'<circle cx="{cx + 23:.1f}" cy="122" r="4" fill="{lcol}"/>'
            f'<text x="{cx + 33:.1f}" y="126" font-family="{FONT_MONO}" font-size="10.5" fill="{TEXT_MUTED}">{esc(lang)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Featured Shipped Builds">
  {"".join(cards)}
</svg>"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    user = fetch_github_data()
    metrics = compute_metrics(user)
    (OUT_DIR / "hero.svg").write_text(render_hero(metrics), encoding="utf-8")
    (OUT_DIR / "stats-grid.svg").write_text(render_stats_grid(metrics), encoding="utf-8")
    (OUT_DIR / "top-languages.svg").write_text(render_top_languages(metrics), encoding="utf-8")
    (OUT_DIR / "spotlight.svg").write_text(render_spotlight(metrics), encoding="utf-8")
    print(f"Generated 4 SVG cards in {OUT_DIR} for {USERNAME} ({metrics['total']} contributions).")


if __name__ == "__main__":
    main()

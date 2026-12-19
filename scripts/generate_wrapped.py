"""Generate self-hosted 2026 Swiss Quant Dossier SVG cards for GitHub Profile README.

Switch visual themes by setting THEME env var (or editing DEFAULT_THEME below):
  - "dossier" : Warm Paper + Obsidian + Acid Lime + Signal Orange (Editorial Quant Desk)
  - "noir"    : Pitch Black + Carbon + Ice Cyan + Emerald (Institutional Monochrome)
  - "paper"   : Swiss Off-White + Ink + Cobalt + Vermilion (Print Research Monograph)
"""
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
THEME_NAME = os.environ.get("THEME", "dossier").strip().lower()
OUT_DIR = Path("wrapped/cards")

GRAPHQL_URL = "https://api.github.com/graphql"

# ==========================================================
# KONFIGURASI PROFIL (Bebas diedit kapan saja)
# ==========================================================
FULL_NAME = os.environ.get("FULL_NAME", "DEVIAN WAHYU")
HANDLE_TAG = os.environ.get("HANDLE_TAG", "PEDS")
LOCATION_LABEL = os.environ.get("LOCATION_LABEL", "YOGYAKARTA, ID · UTC+7")
SUBTITLE_1 = "Management (Finance) @ UGM '27  /  Quant Research & Fintech Builder"
SUBTITLE_2 = "Intern @ Mandiri Sekuritas  ·  Market Analyst @ Traders Family"
DOMAIN_FOOTER = "DEVIANWAHYU.SPACE"

# Format: (nama_repo_asli, ticker, judul_tampilan, domain, status)
LEDGER_REPOS = [
    ("meridian-market-intelligence", "MRDN", "Meridian Market Intelligence", "Quant & Macro", "ACTIVE"),
    ("peds-terminal", "PEDS", "PEDS Terminal DSS", "Decision Support", "SHIPPED"),
    ("beranda-surorejo", "SRRJ", "Portal Desa Surorejo", "Civic APBDes", "LIVE"),
    ("peds-portfolio", "PORT", "Devian Portfolio Engine", "Web Showcase", "LIVE"),
    ("peds-final", "FINL", "Peds Final Build", "Core App", "SHIPPED"),
]

FOCUS_ROWS = [
    ("MARKET DESK", "FX · Gold · Crypto · IHSG · US100"),
    ("QUANT & ML", "Python · Notebooks · Backtesting"),
    ("WEB STACK", "Next.js · TypeScript · SQL"),
    ("AFFILIATION", "FEB UGM '27 · Mandiri Sekuritas"),
]

# ==========================================================
# 3 PILIHAN TEMA VISUAL
# ==========================================================
THEMES: dict[str, dict[str, Any]] = {
    "dossier": {
        "bg": "#0A0B0D",
        "surface": "#121418",
        "surface_alt": "#1A1D24",
        "border": "#2A2E37",
        "text": "#F5F3EE",
        "muted": "#9CA3AF",
        "contrast_bg": "#F3F0E8",
        "contrast_text": "#0A0B0D",
        "contrast_muted": "#4B5563",
        "accent_1": "#D2FF00",  # Acid Lime
        "accent_1_ink": "#0A0B0D",
        "accent_2": "#FF5500",  # Signal Orange
        "accent_2_ink": "#F5F3EE",
        "accent_3": "#38BDF8",
        "heat": ["#181B22", "#354408", "#658400", "#9BC600", "#D2FF00"],
        "status_live": "#D2FF00",
        "status_live_ink": "#0A0B0D",
        "status_ship": "#F3F0E8",
        "status_ship_ink": "#0A0B0D",
        "status_active": "#FF5500",
        "status_active_ink": "#FFFFFF",
    },
    "noir": {
        "bg": "#050608",
        "surface": "#0E1014",
        "surface_alt": "#161920",
        "border": "#232833",
        "text": "#FAFAFA",
        "muted": "#8B93A4",
        "contrast_bg": "#11151C",
        "contrast_text": "#FAFAFA",
        "contrast_muted": "#8B93A4",
        "accent_1": "#38BDF8",  # Ice Cyan
        "accent_1_ink": "#050608",
        "accent_2": "#10B981",  # Institutional Emerald
        "accent_2_ink": "#050608",
        "accent_3": "#A78BFA",
        "heat": ["#141820", "#0C2D3D", "#0E5778", "#1F8EC0", "#38BDF8"],
        "status_live": "#10B981",
        "status_live_ink": "#050608",
        "status_ship": "#232833",
        "status_ship_ink": "#FAFAFA",
        "status_active": "#38BDF8",
        "status_active_ink": "#050608",
    },
    "paper": {
        "bg": "#F7F5EE",
        "surface": "#ECE8DD",
        "surface_alt": "#E1DCD0",
        "border": "#18191D",
        "text": "#121316",
        "muted": "#4B505A",
        "contrast_bg": "#121316",
        "contrast_text": "#F7F5EE",
        "contrast_muted": "#A1A7B3",
        "accent_1": "#1D4ED8",  # Swiss Cobalt
        "accent_1_ink": "#FFFFFF",
        "accent_2": "#EA580C",  # Editorial Vermilion
        "accent_2_ink": "#FFFFFF",
        "accent_3": "#0F766E",
        "heat": ["#E2DDD0", "#BFDBFE", "#60A5FA", "#2563EB", "#1E3A8A"],
        "status_live": "#1D4ED8",
        "status_live_ink": "#FFFFFF",
        "status_ship": "#121316",
        "status_ship_ink": "#F7F5EE",
        "status_active": "#EA580C",
        "status_active_ink": "#FFFFFF",
    },
}

FONT_SANS = "'Inter', 'Helvetica Neue', 'Segoe UI', system-ui, -apple-system, sans-serif"
FONT_MONO = "'JetBrains Mono', 'SF Mono', 'DejaVu Sans Mono', Menlo, ui-monospace, monospace"

MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DAY_FULL = ["Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays", "Saturdays", "Sundays"]

LANG_FALLBACK_COLORS = {
    "TypeScript": "#3178C6",
    "JavaScript": "#EAB308",
    "Jupyter Notebook": "#EA580C",
    "Python": "#10B981",
    "CSS": "#8B5CF6",
    "HTML": "#EF4444",
    "SQL": "#F59E0B",
    "Shell": "#22C55E",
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


def get_theme(name: str | None = None) -> dict[str, Any]:
    key = (name or THEME_NAME).strip().lower()
    return THEMES.get(key, THEMES["dossier"])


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
            "User-Agent": f"{USERNAME}-dossier-generator",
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
    restricted = int(user["contributionsCollection"].get("restrictedContributionsCount", 0))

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
                    "color": "#6B7280",
                }
            )

    if top_langs:
        diff = round(100.0 - sum(item["pct"] for item in top_langs), 1)
        top_langs[-1]["pct"] = round(max(0.0, top_langs[-1]["pct"] + diff), 1)

    return {
        "total": total_contributions,
        "restricted": restricted,
        "day_map": day_map,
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


def render_hero(m: dict[str, Any], theme_name: str | None = None) -> str:
    t = get_theme(theme_name)
    w, h = 900, 304
    monthly = m["monthly"]
    cum = []
    acc = 0
    for val in monthly:
        acc += val
        cum.append(acc)
    max_cum = max(cum) or 1

    # Sparkline inside right contrast box (x: 618..848, y: 158..208)
    sx0, sy0, sw, sh = 618, 158, 230, 50
    pts = []
    for i in range(12):
        px = sx0 + i * sw / 11
        py = sy0 + sh - (cum[i] / max_cum) * (sh - 6)
        pts.append((px, py))
    line_d = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f} {py:.1f}" for i, (px, py) in enumerate(pts))
    area_d = f"{line_d} L {pts[-1][0]:.1f} {sy0 + sh:.1f} L {pts[0][0]:.1f} {sy0 + sh:.1f} Z"
    spark_col = t["accent_2"] if (theme_name or THEME_NAME) in ("dossier", "paper") else t["accent_1"]

    scope_label = "PUBLIC + PRIVATE" if m["restricted"] > 0 else "PUBLIC GRAPH"
    issue_str = f"VOL. 02 · FY{YEAR}"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(FULL_NAME)} Dossier Hero">
  <style>
    .liveDot {{ animation: pulse 2s ease-in-out infinite; }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    @media (prefers-reduced-motion: reduce) {{ .liveDot {{ animation: none; }} }}
  </style>

  <!-- Outer Editorial Frame -->
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.5"/>

  <!-- Top Masthead Rule Bar -->
  <line x1="0" y1="36" x2="{w}" y2="36" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="24" cy="18" r="3.5" fill="{t['accent_1']}" class="liveDot"/>
  <text x="36" y="22" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['text']}">{esc(issue_str)}</text>
  <line x1="172" y1="0" x2="172" y2="36" stroke="{t['border']}" stroke-width="1"/>
  <text x="188" y="22" font-family="{FONT_MONO}" font-size="10" letter-spacing="1" fill="{t['muted']}">@{esc(USERNAME).upper()}</text>
  <line x1="400" y1="0" x2="400" y2="36" stroke="{t['border']}" stroke-width="1"/>
  <text x="416" y="22" font-family="{FONT_MONO}" font-size="10" letter-spacing="1" fill="{t['muted']}">{esc(LOCATION_LABEL)}</text>
  <text x="{w - 22}" y="22" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1" fill="{t['accent_1']}">LIVE SYNC · {esc(scope_label)}</text>

  <!-- Vertical Split Divider -->
  <line x1="590" y1="36" x2="590" y2="262" stroke="{t['border']}" stroke-width="1"/>

  <!-- Left Editorial Display Title -->
  <text x="34" y="74" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.6" fill="{t['accent_2']}">// QUANT RESEARCH &amp; BUILDER DOSSIER</text>
  <text x="32" y="132" font-family="{FONT_SANS}" font-size="56" font-weight="900" letter-spacing="-2.4" fill="{t['text']}">{esc(FULL_NAME)}</text>

  <!-- Offset Stamp Badge -->
  <rect x="34" y="148" width="112" height="32" rx="3" fill="{t['accent_1']}"/>
  <text x="90" y="170" text-anchor="middle" font-family="{FONT_MONO}" font-size="14" font-weight="800" letter-spacing="1.5" fill="{t['accent_1_ink']}">@{esc(HANDLE_TAG)}</text>
  <text x="160" y="170" font-family="{FONT_SANS}" font-size="24" font-weight="700" letter-spacing="-0.6" fill="{t['text']}">Code &amp; Markets<tspan fill="{t['accent_2']}">.</tspan></text>

  <text x="34" y="212" font-family="{FONT_SANS}" font-size="13" font-weight="600" fill="{t['text']}" opacity="0.92">{esc(SUBTITLE_1)}</text>
  <text x="34" y="233" font-family="{FONT_SANS}" font-size="12" fill="{t['muted']}">{esc(SUBTITLE_2)}</text>

  <!-- Right Contrast Stat Block -->
  <rect x="606" y="52" width="276" height="194" rx="5" fill="{t['contrast_bg']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="622" y="76" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="1.2" fill="{t['contrast_muted']}">FY{YEAR} CONTRIBUTIONS</text>
  <text x="866" y="76" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" fill="{spark_col}">▲ {m['active_days']}D</text>
  <text x="620" y="138" font-family="{FONT_SANS}" font-size="64" font-weight="900" letter-spacing="-2.8" fill="{t['contrast_text']}">{m['total']:,}</text>

  <!-- Mini Cumulative Curve -->
  <line x1="{sx0}" y1="{sy0 + sh}" x2="{sx0 + sw}" y2="{sy0 + sh}" stroke="{t['contrast_muted']}" stroke-opacity="0.35" stroke-width="1"/>
  <path d="{area_d}" fill="{spark_col}" fill-opacity="0.14"/>
  <path d="{line_d}" fill="none" stroke="{spark_col}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="3.5" fill="{spark_col}"/>

  <line x1="606" y1="220" x2="882" y2="220" stroke="{t['contrast_muted']}" stroke-opacity="0.25" stroke-width="1"/>
  <text x="622" y="237" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t['contrast_muted']}">{m['public_repos']} PUBLIC REPOS</text>
  <text x="866" y="237" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t['contrast_text']}">PEAK: {esc(m['best_month_name']).upper()}</text>

  <!-- Bottom Index Strip -->
  <line x1="0" y1="262" x2="{w}" y2="262" stroke="{t['border']}" stroke-width="1"/>
  <text x="34" y="287" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.8" fill="{t['muted']}">01 // EQUITY RESEARCH   ·   02 // QUANT &amp; ML   ·   03 // FINTECH BUILDS   ·   04 // CIVIC TECH</text>
  <text x="{w - 22}" y="287" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1" fill="{t['text']}">{esc(DOMAIN_FOOTER)}</text>
</svg>"""


def render_dossier_grid(m: dict[str, Any], theme_name: str | None = None) -> str:
    t = get_theme(theme_name)
    w, h = 900, 336

    # Left heatmap frame: x=0..566, y=0..336
    # True 53-week x 7-day dot matrix for YEAR
    day_map: dict[dt.date, int] = m["day_map"]
    jan1 = dt.date(YEAR, 1, 1)
    # Start grid on Sunday (or Monday) before jan1 so rows = Mon..Sun
    start = jan1 - dt.timedelta(days=jan1.weekday())
    end = dt.date(YEAR, 12, 31)
    max_cnt = max(day_map.values()) if day_map else 1
    max_cnt = max(max_cnt, 1)

    cell = 7.4
    gap = 2.0
    hx0 = 32
    hy0 = 88
    rects = []
    month_x_positions: dict[int, float] = {}
    cur = start
    col = 0
    while cur <= end:
        for row in range(7):
            if cur.year == YEAR:
                if cur.day == 1 and cur.month not in month_x_positions:
                    month_x_positions[cur.month] = hx0 + col * (cell + gap)
                cnt = day_map.get(cur, 0)
                if cnt == 0:
                    lvl = 0
                elif cnt <= max(1, max_cnt * 0.2):
                    lvl = 1
                elif cnt <= max(2, max_cnt * 0.45):
                    lvl = 2
                elif cnt <= max(4, max_cnt * 0.72):
                    lvl = 3
                else:
                    lvl = 4
                rx = hx0 + col * (cell + gap)
                ry = hy0 + row * (cell + gap)
                rects.append(
                    f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="1.6" fill="{t["heat"][lvl]}"/>'
                )
            cur += dt.timedelta(days=1)
        col += 1

    month_labels_svg = "".join(
        f'<text x="{mx:.1f}" y="{hy0 - 8}" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" fill="{t["muted"]}">{MONTH_NAMES[mo - 1].upper()}</text>'
        for mo, mx in sorted(month_x_positions.items())
    )

    legend_swatches = "".join(
        f'<rect x="{446 + idx * 12}" y="29" width="9" height="9" rx="1.5" fill="{col_hex}"/>'
        for idx, col_hex in enumerate(t["heat"])
    )

    streak_unit = "DAY" if m["longest_streak"] == 1 else "DAYS"
    curr_unit = "DAY" if m["current_streak"] == 1 else "DAYS"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="FY{YEAR} Contribution Heatmap and KPI Strips">
  <!-- LEFT PANEL: TRUE HEATMAP MATRIX -->
  <rect x="0.75" y="0.75" width="564.5" height="{h - 1.5}" rx="8" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
  <text x="26" y="38" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="{t['text']}">01 // COMMIT HEATMAP · {YEAR}</text>
  <text x="438" y="37" text-anchor="end" font-family="{FONT_MONO}" font-size="8.5" fill="{t['muted']}">LESS</text>
  {legend_swatches}
  <text x="512" y="37" font-family="{FONT_MONO}" font-size="8.5" fill="{t['muted']}">MORE</text>
  <line x1="0" y1="54" x2="566" y2="54" stroke="{t['border']}" stroke-width="1"/>

  <text x="24" y="{hy0 + 0 * (cell + gap) + 6:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.5" fill="{t['muted']}">M</text>
  <text x="24" y="{hy0 + 2 * (cell + gap) + 6:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.5" fill="{t['muted']}">W</text>
  <text x="24" y="{hy0 + 4 * (cell + gap) + 6:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.5" fill="{t['muted']}">F</text>
  {month_labels_svg}
  {"".join(rects)}

  <!-- Bottom Split Stats Inside Heatmap Card -->
  <line x1="0" y1="184" x2="566" y2="184" stroke="{t['border']}" stroke-width="1"/>
  <line x1="283" y1="184" x2="283" y2="{h}" stroke="{t['border']}" stroke-width="1"/>

  <!-- Peak Month -->
  <text x="26" y="216" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">PEAK MONTH</text>
  <text x="24" y="274" font-family="{FONT_SANS}" font-size="52" font-weight="900" letter-spacing="-2" fill="{t['text']}">{esc(m['best_month_name']).upper()}</text>
  <rect x="26" y="292" width="144" height="22" rx="3" fill="{t['surface_alt']}" stroke="{t['border']}"/>
  <text x="98" y="307" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t['accent_1'] if (theme_name or THEME_NAME) != 'paper' else t['accent_1']}">{m['best_month_val']} CONTRIBUTIONS</text>

  <!-- Peak Day -->
  <text x="309" y="216" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">PEAK DAY</text>
  <text x="307" y="274" font-family="{FONT_SANS}" font-size="52" font-weight="900" letter-spacing="-2" fill="{t['text']}">{esc(m['best_day_name']).upper()}</text>
  <rect x="309" y="292" width="154" height="22" rx="3" fill="{t['surface_alt']}" stroke="{t['border']}"/>
  <text x="386" y="307" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t['accent_2']}">{m['best_day_val']} ON {esc(m['best_day_full']).upper()}</text>

  <!-- RIGHT PANEL: 3 ARCHITECTURAL KPI STRIPS -->
  <!-- Strip 1: Longest Streak (Accent 1) -->
  <rect x="582" y="0" width="318" height="104" rx="8" fill="{t['accent_1']}"/>
  <text x="604" y="28" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="1.2" fill="{t['accent_1_ink']}" opacity="0.78">LONGEST STREAK</text>
  <text x="878" y="28" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t['accent_1_ink']}" opacity="0.78">NOW: {m['current_streak']} {curr_unit}</text>
  <text x="602" y="84" font-family="{FONT_SANS}" font-size="52" font-weight="900" letter-spacing="-2" fill="{t['accent_1_ink']}">{m['longest_streak']}</text>
  <text x="878" y="80" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t['accent_1_ink']}" opacity="0.88">{streak_unit} IN A ROW</text>

  <!-- Strip 2: Total Output (Contrast Paper / Dark) -->
  <rect x="582" y="116" width="318" height="104" rx="8" fill="{t['contrast_bg']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="604" y="144" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="1.2" fill="{t['contrast_muted']}">ACTIVE OUTPUT</text>
  <text x="878" y="144" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t['contrast_muted']}">{m['active_days']} DAYS</text>
  <text x="602" y="200" font-family="{FONT_SANS}" font-size="52" font-weight="900" letter-spacing="-2" fill="{t['contrast_text']}">{m['total']:,}</text>
  <text x="878" y="196" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['contrast_muted']}">TOTAL ACTIONS</text>

  <!-- Strip 3: Repo Footprint (Accent 2) -->
  <rect x="582" y="232" width="318" height="104" rx="8" fill="{t['accent_2']}"/>
  <text x="604" y="260" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="1.2" fill="{t['accent_2_ink']}" opacity="0.86">SHIPPED FOOTPRINT</text>
  <text x="878" y="260" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t['accent_2_ink']}" opacity="0.86">★ {m['total_stars']} EARNED</text>
  <text x="602" y="316" font-family="{FONT_SANS}" font-size="52" font-weight="900" letter-spacing="-2" fill="{t['accent_2_ink']}">{m['public_repos']}</text>
  <text x="878" y="312" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{t['accent_2_ink']}" opacity="0.9">PUBLIC REPOS</text>
</svg>"""


def render_stack_dna(m: dict[str, Any], theme_name: str | None = None) -> str:
    t = get_theme(theme_name)
    w, h = 900, 214

    bar_x, bar_y, bar_w, bar_h = 26, 72, 396, 18
    langs = m["top_langs"] or [{"name": "TypeScript", "pct": 100.0, "color": "#3178C6"}]

    segments = []
    curr_x = bar_x
    for idx, lang in enumerate(langs):
        seg_w = (lang["pct"] / 100.0) * bar_w
        if idx == len(langs) - 1:
            seg_w = (bar_x + bar_w) - curr_x
        if seg_w > 0:
            segments.append(
                f'<rect x="{curr_x:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="{bar_h}" fill="{lang["color"]}"/>'
            )
            curr_x += seg_w

    rows_svg = []
    for idx, lang in enumerate(langs[:5]):
        ry = 114 + idx * 19
        rows_svg.append(
            f'<rect x="26" y="{ry - 8}" width="9" height="9" rx="1.5" fill="{lang["color"]}"/>'
            f'<text x="44" y="{ry}" font-family="{FONT_SANS}" font-size="12" font-weight="700" fill="{t["text"]}">{esc(lang["name"])}</text>'
            f'<line x1="200" y1="{ry - 4}" x2="352" y2="{ry - 4}" stroke="{t["border"]}" stroke-dasharray="2,3"/>'
            f'<text x="422" y="{ry}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t["text"]}">{lang["pct"]:.1f}%</text>'
        )

    focus_svg = []
    for idx, (label, val) in enumerate(FOCUS_ROWS):
        fy = 76 + idx * 34
        focus_svg.append(
            f'<rect x="476" y="{fy - 14}" width="112" height="22" rx="3" fill="{t["surface_alt"]}" stroke="{t["border"]}"/>'
            f'<text x="532" y="{fy + 1}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{t["accent_1"]}">{esc(label)}</text>'
            f'<text x="602" y="{fy + 1}" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{t["text"]}">{esc(val)}</text>'
        )
        if idx < len(FOCUS_ROWS) - 1:
            focus_svg.append(
                f'<line x1="476" y1="{fy + 16}" x2="874" y2="{fy + 16}" stroke="{t["border"]}" stroke-opacity="0.7" stroke-width="1"/>'
            )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Codebase Allocation and Research Focus">
  <defs>
    <clipPath id="dnaBarClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="3"/>
    </clipPath>
  </defs>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="8" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
  <line x1="0" y1="44" x2="{w}" y2="44" stroke="{t['border']}" stroke-width="1"/>
  <line x1="450" y1="0" x2="450" y2="{h}" stroke="{t['border']}" stroke-width="1"/>

  <text x="26" y="27" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="1.2" fill="{t['text']}">02 // STACK ALLOCATION</text>
  <text x="424" y="27" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{t['muted']}">BY CODE VOLUME</text>

  <text x="476" y="27" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="1.2" fill="{t['text']}">03 // FOCUS MATRIX</text>
  <text x="874" y="27" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{t['muted']}">DESK &amp; LAB</text>

  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="3" fill="{t['surface_alt']}"/>
  <g clip-path="url(#dnaBarClip)">
    {"".join(segments)}
  </g>

  {"".join(rows_svg)}
  {"".join(focus_svg)}
</svg>"""


def render_shipped_ledger(m: dict[str, Any], theme_name: str | None = None) -> str:
    t = get_theme(theme_name)
    w, h = 900, 256
    repo_map = m["repo_map"]

    rows = []
    for idx, (rname, ticker, title, domain, status) in enumerate(LEDGER_REPOS):
        ry = 98 + idx * 32
        info = repo_map.get(rname, {})
        lang = (info.get("primaryLanguage") or {}).get("name") or "Web"
        lcol = (info.get("primaryLanguage") or {}).get("color") or t["accent_1"]
        stars = int(info.get("stargazerCount", 0))

        if status == "LIVE":
            s_bg, s_ink = t["status_live"], t["status_live_ink"]
        elif status == "ACTIVE":
            s_bg, s_ink = t["status_active"], t["status_active_ink"]
        else:
            s_bg, s_ink = t["status_ship"], t["status_ship_ink"]

        if idx > 0:
            rows.append(
                f'<line x1="20" y1="{ry - 21}" x2="880" y2="{ry - 21}" stroke="{t["border"]}" stroke-opacity="0.7" stroke-width="1"/>'
            )

        rows.append(
            f'<rect x="26" y="{ry - 12}" width="54" height="19" rx="3" fill="{t["surface_alt"]}" stroke="{t["border"]}"/>'
            f'<text x="53" y="{ry + 1}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" fill="{t["accent_1"]}">{esc(ticker)}</text>'
            f'<text x="98" y="{ry + 2}" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t["text"]}">{esc(title)}</text>'
            f'<text x="380" y="{ry + 2}" font-family="{FONT_MONO}" font-size="10.5" fill="{t["muted"]}">{esc(domain)}</text>'
            f'<circle cx="578" cy="{ry - 2}" r="4" fill="{lcol}"/>'
            f'<text x="590" y="{ry + 2}" font-family="{FONT_MONO}" font-size="10.5" fill="{t["text"]}">{esc(lang)}</text>'
            f'<text x="738" y="{ry + 2}" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{t["muted"]}">★ {stars}</text>'
            f'<rect x="794" y="{ry - 12}" width="80" height="19" rx="3" fill="{s_bg}"/>'
            f'<text x="834" y="{ry + 1}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="800" letter-spacing="0.8" fill="{s_ink}">{esc(status)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Shipped Builds Index Ledger">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="8" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
  <line x1="0" y1="42" x2="{w}" y2="42" stroke="{t['border']}" stroke-width="1"/>
  <text x="26" y="26" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="1.2" fill="{t['text']}">04 // SHIPPED BUILDS LEDGER</text>
  <text x="874" y="26" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{t['muted']}">SYNCED {esc(m['updated_utc'])}</text>

  <!-- Column Headers -->
  <text x="26" y="64" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" letter-spacing="1" fill="{t['muted']}">TICKER</text>
  <text x="98" y="64" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" letter-spacing="1" fill="{t['muted']}">PROJECT</text>
  <text x="380" y="64" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" letter-spacing="1" fill="{t['muted']}">DOMAIN</text>
  <text x="574" y="64" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" letter-spacing="1" fill="{t['muted']}">PRIMARY STACK</text>
  <text x="738" y="64" text-anchor="end" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" letter-spacing="1" fill="{t['muted']}">STARS</text>
  <text x="834" y="64" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" letter-spacing="1" fill="{t['muted']}">STATUS</text>
  <line x1="0" y1="73" x2="{w}" y2="73" stroke="{t['border']}" stroke-width="1"/>

  {"".join(rows)}
</svg>"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    user = fetch_github_data()
    metrics = compute_metrics(user)
    (OUT_DIR / "hero.svg").write_text(render_hero(metrics), encoding="utf-8")
    (OUT_DIR / "dossier-grid.svg").write_text(render_dossier_grid(metrics), encoding="utf-8")
    (OUT_DIR / "stack-dna.svg").write_text(render_stack_dna(metrics), encoding="utf-8")
    (OUT_DIR / "shipped-ledger.svg").write_text(render_shipped_ledger(metrics), encoding="utf-8")
    print(
        f"Generated 4 [{THEME_NAME}] SVG cards in {OUT_DIR} for {USERNAME} ({metrics['total']} contributions)."
    )


if __name__ == "__main__":
    main()

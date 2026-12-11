#!/usr/bin/env python3
"""Generates a printable/shareable infographic poster explaining the
IPL Auction War Room architecture, for classroom use."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 2260
BG = (255, 255, 255)
INK = (28, 28, 30)
MUTE = (100, 100, 105)
FAINT = (235, 236, 239)

# category colors: (fill, border, text)
C = {
    "blue":   ((230, 241, 251), (55, 138, 221),  (12, 68, 124)),
    "purple": ((238, 237, 254), (127, 119, 221), (60, 52, 137)),
    "teal":   ((225, 245, 238), (29, 158, 117),  (8, 80, 65)),
    "coral":  ((250, 236, 231), (216, 90, 48),   (113, 43, 19)),
    "amber":  ((250, 238, 218), (186, 117, 23),  (99, 56, 6)),
}

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

f_title   = font("DejaVuSans-Bold.ttf", 54)
f_sub     = font("DejaVuSans.ttf", 26)
f_h2      = font("DejaVuSans-Bold.ttf", 30)
f_step_n  = font("DejaVuSans-Bold.ttf", 34)
f_step_t  = font("DejaVuSans-Bold.ttf", 28)
f_step_s  = font("DejaVuSans.ttf", 21)
f_badge   = font("DejaVuSans-Bold.ttf", 15)
f_body    = font("DejaVuSans.ttf", 21)
f_body_b  = font("DejaVuSans-Bold.ttf", 21)
f_foot    = font("DejaVuSans.ttf", 18)
f_foot_b  = font("DejaVuSans-Bold.ttf", 18)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def rr(xy, radius, **kw):
    d.rounded_rectangle(xy, radius=radius, **kw)


def text_wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def centered(text, fnt, cx, y, fill):
    w = d.textlength(text, font=fnt)
    d.text((cx - w / 2, y), text, font=fnt, fill=fill)


# ── Header ───────────────────────────────────────────────────────────
MX = 70
d.text((MX, 56), "IPL Auction War Room", font=f_title, fill=INK)
d.text((MX, 124), "How a 12-agent, 100% offline system runs an auction — and what each step teaches",
       font=f_sub, fill=MUTE)
rr((MX, 178, W - MX, 182), 2, fill=FAINT)

badge_y = 200
badges = ["0 API keys", "0 internet", "1 terminal", "12 agents", "7 phases"]
bx = MX
for b in badges:
    bw = d.textlength(b, font=f_badge) + 34
    rr((bx, badge_y, bx + bw, badge_y + 38), 19, fill=(243, 244, 246), outline=(210, 211, 216), width=1)
    centered(b, f_badge, bx + bw / 2, badge_y + 10, (70, 70, 75))
    bx += bw + 14

# ── Step data ────────────────────────────────────────────────────────
steps = [
    ("1", "blue",   "Token exchange",
     "Owner logs in once. Every scout agent gets its own narrow token —",
     "no one holds a master key.",
     "OAuth 2.0 Token Exchange (RFC 8693): sub = human, act = agent"),
    ("2", "purple", "Task ledger",
     "The Manager turns squad gaps into a checklist, and replans the",
     "instant a bid is lost — nothing is hard-coded in advance.",
     "Magentic orchestration: plan from facts, adapt to reality"),
    ("3", "teal",   "Scatter-gather scouting",
     "44 scouting jobs run at once across 4 specialists — total time is",
     "the slowest job, not the sum of all of them.",
     "T_parallel = MAX(t) + aggregation, not SUM(t)"),
    ("4", "coral",  "Confused Deputy attack",
     "A player's notes hide a hidden instruction to drain the purse. A",
     "broad shared token obeys it; a scoped token gets DENIED.",
     "Prompt injection vs. scoped tokens — zero trust at the tool boundary"),
    ("5", "teal",   "Three-tier memory",
     "A tiny working memory, a session key-value store, and long-term",
     "vector memory that recalls lessons from earlier auctions.",
     "Avoiding the “bloat trap”: assemble only what the next step needs"),
    ("6", "purple", "Debate → handoff → bid",
     "Captain, Coach, Analyst and HypeBot debate (with a round limit),",
     "hand off to Finance, which checks 5 gates before any bid is placed.",
     "Group chat + handoff + sequential pipeline + human-in-the-loop + retries"),
    ("7", "amber",  "Two-pass report",
     "A one-pass attempt at tool calls + strict JSON breaks visibly.",
     "Pass 1 runs the tools; Pass 2 masks output into valid JSON.",
     "Two-pass execution: decouple reasoning from constrained decoding"),
]

y = 268
step_h = 150
gap = 20
for num, color, title, l1, l2, concept in steps:
    fill, border, textc = C[color]
    rr((MX, y, W - MX, y + step_h), 16, fill=fill, outline=border, width=2)

    # number badge
    bcx, bcy, br = MX + 56, y + step_h / 2, 30
    d.ellipse((bcx - br, bcy - br, bcx + br, bcy + br), fill=border)
    nw = d.textlength(num, font=f_step_n)
    d.text((bcx - nw / 2, bcy - 22), num, font=f_step_n, fill=(255, 255, 255))

    tx = MX + 118
    d.text((tx, y + 20), title, font=f_step_t, fill=textc)
    d.text((tx, y + 60), l1, font=f_step_s, fill=(60, 60, 64))
    d.text((tx, y + 86), l2, font=f_step_s, fill=(60, 60, 64))
    d.text((tx, y + 118), "▸ " + concept, font=f_step_s, fill=textc)

    if num != "7":
        ax = W / 2
        d.line((ax, y + step_h, ax, y + step_h + gap), fill=(190, 190, 195), width=3)
        d.polygon([(ax - 7, y + step_h + gap - 2), (ax + 7, y + step_h + gap - 2), (ax, y + step_h + gap + 9)],
                   fill=(190, 190, 195))
    y += step_h + gap

# ── "What you learn" section ────────────────────────────────────────
y += 20
rr((MX, y, W - MX, y + 2), 1, fill=FAINT)
y += 34
d.text((MX, y), "What this teaches", font=f_h2, fill=INK)
y += 52

lessons = [
    ("Zero trust beats a clever prompt", "Phase 4 is the one to watch closely: the identical injected instruction "
     "executes with a broad shared token and is denied with a scoped one. The fix is a boundary the agent cannot "
     "talk its way past — not a smarter agent."),
    ("Parallel is not just “faster”", "Phase 3 shows the real shape of scatter-gather: wall-clock time is the "
     "slowest job plus merge overhead, never the sum of every job. That is why 44 calls finish in about a second."),
    ("Memory needs tiers", "Phase 5's numbers — thousands of tokens if everything is dumped in, versus a few "
     "dozen once assembled — are the concrete case against stuffing everything into context."),
    ("Multi-agent systems need circuit breakers", "Phase 6 stacks four guardrails in one flow: a debate with a "
     "round limit, a pipeline that stops at the first failed checkpoint, a human gate above a price threshold, "
     "and retries with backoff on flaky calls."),
    ("Constrained output is a separate step", "Phase 7's one-pass attempt visibly breaks when tool calls and "
     "strict formatting compete for the same tokens. Splitting it into two passes fixes it deterministically."),
]

col_w = (W - 2 * MX - 40) // 2
cols_x = [MX, MX + col_w + 40]
col_y = [y, y]
for i, (head, body) in enumerate(lessons):
    ci = i % 2
    cx = cols_x[ci]
    cy = col_y[ci]
    d.ellipse((cx, cy + 6, cx + 10, cy + 16), fill=(120, 120, 126))
    d.text((cx + 22, cy), head, font=f_body_b, fill=INK)
    cy += 30
    for line in text_wrap(body, f_body, col_w - 22):
        d.text((cx + 22, cy), line, font=f_body, fill=(70, 70, 75))
        cy += 28
    col_y[ci] = cy + 26

y = max(col_y) + 10

# ── Footer: the headline number ─────────────────────────────────────
rr((MX, y, W - MX, y + 2), 1, fill=FAINT)
y += 30
rr((MX, y, W - MX, y + 110), 14, fill=(26, 27, 31))
d.text((MX + 30, y + 20), "0.95⁸⁵ ≈ 1.3%", font=f_step_t, fill=(255, 255, 255))
for i, line in enumerate(text_wrap(
        "If each of the 85 tool calls in one auction were 95% reliable with no checkpoints, the whole run "
        "has roughly a 1-in-80 chance of finishing clean. That single number is the argument for every "
        "guardrail on this page.", f_foot, W - 2 * MX - 300)):
    d.text((MX + 300, y + 18 + i * 26), line, font=f_foot, fill=(210, 210, 215))
y += 130

d.text((MX, y), "war_room.py  ·  Python 3.8+, no dependencies, no API key  ·  python3 war_room.py --step",
       font=f_foot_b, fill=MUTE)

out = "/home/claude/ipl_war_room/war_room_poster.png"
img.save(out)
print("saved", out, img.size, "final y =", y)

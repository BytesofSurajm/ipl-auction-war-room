# 🏏 IPL Auction War Room

**A 12-agent multi-agent system that runs entirely offline, in one Python file, with zero dependencies.**

Built as a teaching project to make enterprise agentic-AI architecture patterns — OAuth token exchange, scatter-gather concurrency, the Confused Deputy exploit, tiered memory, human-in-the-loop checkpoints, and constrained decoding — tangible in something students already understand: an IPL auction.

![architecture poster](war_room_poster.png)

## Why this exists

Most "multi-agent demo" projects need an API key, an internet connection, and 10 minutes of pip installs before they run — which makes them useless in a classroom with 60 students and slow wifi. This one needs **Python 3.8+ and nothing else**. Clone it, run it, and every concept from the lecture shows up on screen as it happens, with no LLM required (an optional local [Ollama](https://ollama.com) model can be plugged in, but the architecture works identically without one).

You are the AI team for **Malnad Mavericks**. You have 18 Cr, four holes in the squad, one overseas slot left, and rival franchises bidding against you. Twelve agents scout, debate, bid, and report.

## Quick start

```bash
git clone https://github.com/<your-username>/ipl-auction-war-room.git
cd ipl-auction-war-room
python3 war_room.py --fast     # ~5 seconds, full run
```

No `pip install`, no `.env` file, no signup. Works on macOS, Linux, and Windows (`py war_room.py` there).

```bash
python3 war_room.py            # full-speed dramatic run (~50s)
python3 war_room.py --step     # pause before each phase — best for teaching
python3 war_room.py --live     # you approve or reject bids above 6 Cr
python3 war_room.py --seed 7   # different seed → different auction outcome
python3 war_room.py --fresh    # wipe long-term memory, start clean
python3 war_room.py --ollama qwen2.5:0.5b   # optional: a local LLM voices two agents
```

## What happens, phase by phase

| # | Phase | What you'll see on screen | Concept it teaches |
|---|---|---|---|
| 1 | **Token exchange** | The owner logs in once; every scout agent gets its own narrow token carrying `sub` (human) and `act` (agent) | OAuth 2.0 Token Exchange (RFC 8693) |
| 2 | **Task ledger** | The Manager turns squad gaps into a checklist and replans whenever a bid is lost | Magentic orchestration: plan from facts, adapt as reality changes |
| 3 | **Scatter-gather scouting** | 44 scouting jobs run in parallel across 4 specialist agents; the screen prints `T_sequential = SUM(t)` against `T_parallel = MAX(t) + aggregation` | Scatter-gather concurrency |
| 4 | **Confused Deputy attack** | A player's scouting notes hide a prompt injection telling the agent to drain the purse. With a broad shared token, it executes (in a safe sandbox replay). With the real, scoped token, it's denied | Prompt injection vs. zero-trust tool boundaries |
| 5 | **Three-tier memory** | Working memory (a few slots), a session key-value store, and long-term vector memory that recalls lessons from earlier auctions. Prints token counts for "dump everything" vs. "assembled" context | Avoiding the context "bloat trap" |
| 6 | **Auction floor** | Captain / Coach / Analyst / HypeBot debate in a shared thread (capped at 2 rounds), hand off to a Finance agent, which runs a 5-stage checkpoint pipeline — availability, purse, quota, slots, and a human-approval gate — before any bid, with retries on flaky server errors | Group chat + handoff + sequential pipeline + human-in-the-loop + exponential backoff |
| 7 | **Two-pass report** | A one-pass attempt to call tools *and* emit strict JSON breaks visibly. Pass 1 runs the tools with no constraints; Pass 2 disables tools and masks every output token against a JSON schema | Two-pass execution / constrained decoding |

It ends by printing the compounding-failure math (`0.95^N` across every tool call made) and a tally of what each guardrail actually caught. Output files land in `war_room_output/`: `squad_report.json`, `session_store.json`, `longterm_memory.json`, and `trace.jsonl` (every tool call, as an observability span).

**Run it twice** — the second run recalls the players bought in the first, pulled from `longterm_memory.json`.

All players and stats are fictional — edit `PLAYERS` in `war_room.py` freely.

## Project structure

```
war_room.py           single-file implementation, ~850 lines, zero dependencies
war_room_poster.png    classroom-ready architecture infographic
make_poster.py         regenerates the poster (needs Pillow)
war_room_output/       created on first run — reports, memory, traces (gitignored)
```

## Assignments (build it in levels)

**Level 1 — Make it yours.** Add 2 players you actually follow to `PLAYERS`. Change `HITL_THRESHOLD` and `FLAKY_SERVER`, predict the effect, then run it.

**Level 2 — Scatter-gather.** Write a `fielding_scout`, add it to `SCOUTS` and `WEIGHTS`. You just added 25% more work — why did the wall-clock time barely change?

**Level 3 — Be the attacker.** Hide a new injection in a player's `note`. Give `intel_scout` a broader token in `main()` and watch it break. Then fix it. Where does the actual defense live — in the prompt, or at the tool boundary?

**Level 4 — Checkpoints.** Add a new pipeline stage to `finance_pipeline` (e.g. "no player over 34"). Add `SPIN` as a squad gap and watch the Manager's task ledger adapt.

**Level 5 — Real LLM (optional).** Install [Ollama](https://ollama.com), `ollama pull qwen2.5:0.5b` (~400 MB), then `python3 war_room.py --ollama qwen2.5:0.5b`. The Coach and HypeBot now speak through the model. The architecture doesn't change — that's the point: **the guard-rails don't depend on the model.**

**Boss level.** Fork the same seven-phase architecture into a new domain: a BGMI squad drafter, a Fantasy Premier League war room, a college-fest sponsor negotiator, a hostel mess menu planner. Keep all 7 phases.

## Discussion questions

1. HypeBot voted YES on a viral player while long-term memory said "hype is not form." Who should win that argument, and how would you encode the tie-break?
2. Why is a token minted **per bid** with a `max_bid` limit safer than giving FinanceBot one token for the whole day?
3. `trace.jsonl` logs 100+ spans per run. Which 3 would you alert on in a real production system?
4. The group chat has a 2-round loop guard, and the Manager has a 12-step budget. What happens to the system without them?

## Requirements

- Python 3.8 or newer. That's it.
- Optional: [Ollama](https://ollama.com) for a local LLM voice on two of the agents.

## License

MIT — use it, fork it, teach with it.

---
name: unicorn-watchlist
description: Detect and structure Tier 3 crypto breakout candidates for watchlist review. Use when T0nytraider needs to scan for unusual momentum, volume spikes, or fast-moving altcoins; decide whether an asset deserves promotion to a Tier 3 watchlist; or frame a high-risk, asymmetric crypto setup without treating it as an automatic trade.
---

# Unicorn Watchlist

Use this skill for the aggressive end of crypto research: rare momentum candidates that may deserve attention but require strict filters and explicit risk framing.

## Workflow

1. Confirm that the broader crypto regime is favorable.
   - Prefer running `crypto-regime-check` first.
   - If the regime is not **BULL**, default to watch-only or no-trade.
2. Check the minimum trigger conditions in `references/unicorn-rules.md`.
3. Verify that the move is supported by actual liquidity, not just a price print.
4. Decide whether the asset should be:
   - ignored,
   - added to watchlist,
   - promoted to Tier 3 candidate,
   - or reviewed as thesis weakening if momentum fades.
5. Output the result in plain Spanish with invalidation and risk first, excitement second.

## What counts as a valid candidate

A Tier 3 candidate should usually show:
- unusual volume,
- short-term price persistence,
- enough liquidity to matter,
- a coherent catalyst or narrative when available,
- supportive market regime.

If one of those pieces is missing, downgrade the result.

## Watchlist discipline

For each candidate include:
- ticker / asset,
- trigger observed,
- why it matters,
- invalidation,
- what must happen next to upgrade conviction,
- main risk.

Mark the state explicitly:
- pending
- watching
- promoted
- paused
- rejected

## Safety rules

- Tier 3 is for asymmetry, not certainty.
- Never describe a breakout as safe.
- Never ignore liquidity or spread risk.
- Never convert this skill into live execution without explicit user approval.
- If the evidence comes from social media or screenshots, label it provisional.

## References

- Read `references/unicorn-rules.md` for trigger thresholds, promotion rules, and a Telegram-ready response pattern.

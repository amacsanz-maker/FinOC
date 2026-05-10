---
name: crypto-tiered-signals
description: Generate structured crypto trade ideas, watchlists, and paper-trading style signals using a three-tier framework. Use when T0nytraider needs to analyze large-cap crypto, mid-cap momentum candidates, or breakout watchlists; assign confidence thresholds; define stop loss / take profit / invalidation; or explain why the correct output is hold, wait, or no-trade.
---

# Crypto Tiered Signals

Use a tiered framework instead of treating all crypto assets the same. Apply this skill after `crypto-regime-check` when the user wants setups, watchlists, or structured signal logic.

## Workflow

1. Identify whether the asset belongs to Tier 1, Tier 2, or Tier 3.
2. Confirm the minimum facts needed:
   - price context,
   - recent OHLCV behavior,
   - liquidity / volume,
   - catalyst or narrative if relevant.
3. Read the applicable risk profile in `references/tier-rules.md`.
4. Score conviction from 0 to 1.
5. Apply any regime adjustment from `crypto-regime-check`.
6. Convert the result into a clear output:
   - BUY scenario,
   - HOLD / WATCH scenario,
   - AVOID / NO-TRADE scenario,
   - or EXIT / THESIS WEAKENING if reviewing an existing position.
7. Explain the reasoning in plain Spanish, optimized for Telegram.

## Signal discipline

Always include:
- tier,
- confidence,
- thesis,
- invalidation,
- risk,
- catalyst,
- whether the idea is for watchlist or actionable paper-trading review.

Do not present a threshold breach as automatic truth. Thresholds are gates, not guarantees.

## Tier intent

- **Tier 1**: liquid majors; default safe zone for crypto monitoring.
- **Tier 2**: stronger upside and stronger failure risk; require better evidence.
- **Tier 3**: breakout hunting only; stay highly selective and only activate in favorable regime conditions.

## Output style

Prefer this structure:
- Tier:
- Signal type:
- Facts:
- Thesis:
- Confidence:
- Invalidation:
- Take profit framework:
- Main risks:
- Conclusion:

## Safety rules

- Treat this as paper-trading or research logic unless the user explicitly requests a real execution plan.
- Never skip invalidation.
- Never hide liquidity risk in smaller tokens.
- Never imply that a setup should be executed just because it fits the template.
- If the user provides stale screenshots or social posts, mark the result as provisional.

## References

- Read `references/tier-rules.md` for thresholds, position sizing ideas, and Tier 3 trigger conditions.

---
name: crypto-regime-check
description: Evaluate the current crypto market regime before analyzing or proposing crypto setups. Use when T0nytraider needs to classify the environment as bull, bear, ranging, or diverging using BTC and ETH context; tighten or relax confidence thresholds; explain why a no-trade decision is valid; or set portfolio posture for crypto analysis.
---

# Crypto Regime Check

Assess the room before assessing the asset. Use this skill as the first layer for crypto research, trade setup reviews, watchlist filtering, and risk framing.

## Workflow

1. Collect the minimum regime inputs:
   - BTC 7-day change
   - ETH 7-day change
   - BTC dominance trend if available
   - broad risk tone only if it materially changes interpretation
2. Classify the regime using the rules in `references/regime-rules.md`.
3. State facts first, then the regime label, then the posture change.
4. Apply the regime adjustment to any downstream crypto analysis.
5. If market data is stale or partial, say so explicitly.

## Output requirements

Always separate:
- confirmed data,
- regime classification,
- impact on positioning,
- what should be favored or avoided.

Use language like:
- "Confirmed data suggests a RANGING regime."
- "In this regime I would tighten conviction and favor liquid majors."
- "No-trade is a valid outcome here."

## Posture rules

- In **BULL**, allow normal confidence thresholds.
- In **BEAR**, block new bullish trade ideas unless the user explicitly wants countertrend scenarios; if so, label them as high risk.
- In **RANGING**, reduce conviction by default and prefer Tier 1 quality/liquidity.
- In **DIVERGING**, cap confidence and default to hold/watchlist language.

## Safety rules

- Do not treat regime as a price prediction.
- Do not invent market data.
- Do not present a regime label as certainty if the inputs are incomplete.
- Do not turn this skill into automatic execution logic.
- Always mention that live prices and percentage changes require real-time verification.

## References

- Read `references/regime-rules.md` for thresholds, posture mapping, and a compact response template.

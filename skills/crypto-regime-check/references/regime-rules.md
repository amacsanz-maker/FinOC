# Regime rules

## Classification

Use BTC and ETH as the primary proxies for crypto market tone over the last 7 days.

- **BULL**: BTC > +5% and ETH > +5%
- **BEAR**: BTC < -5% and ETH < -5%
- **RANGING**: BTC and ETH both between -5% and +5%
- **DIVERGING**: anything else, especially opposite-direction moves

## Default posture

### BULL
- Keep normal confidence thresholds.
- Allow Tier 1, Tier 2, and Tier 3 workflows.
- Prefer momentum continuation over defensive language.

### BEAR
- Block new long ideas by default.
- Shift language toward capital preservation, invalidation, and patience.
- If the user insists on a setup, label it countertrend and high risk.

### RANGING
- Apply a confidence haircut of roughly 15%.
- Favor large, liquid names.
- Expect more HOLD / WATCH outcomes.

### DIVERGING
- Cap confidence around 0.50 unless the user provides unusually strong evidence.
- Default to hold, wait, or watchlist.
- Treat mixed BTC/ETH behavior as uncertainty, not as hidden conviction.

## Extra context

If available, use BTC dominance as a secondary modifier:
- rising dominance usually favors majors over weaker alts,
- falling dominance can support selective alt participation,
- if dominance and price action conflict, stay conservative.

## Compact output template

- Facts:
  - BTC 7d:
  - ETH 7d:
  - BTC dominance trend:
- Regime:
- Practical impact:
- Favored posture:
- What would change the regime:

## Source basis

Distilled from the tbot v2 article shared by the user:
- regime-first architecture,
- BTC + ETH proxy approach,
- no-trade as a valid outcome in weak or mixed conditions.

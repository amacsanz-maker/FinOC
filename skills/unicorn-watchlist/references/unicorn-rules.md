# Unicorn rules

## Purpose

Use this skill to isolate Tier 3 breakout candidates before they are treated as serious setups.

## Minimum trigger conditions

A candidate should usually meet all of these:
- crypto regime is **BULL**,
- volume spike above **200%** of the 7-day average,
- **3 consecutive positive 30-minute bars**,
- enough visible liquidity / volume to avoid obvious false positives.

If one condition is missing, default to `watching` or `rejected`.

## Promotion logic

### Rejected
Use when:
- the regime is not favorable,
- volume is weak or unreliable,
- price move is isolated and unsupported,
- liquidity is too thin.

### Watching
Use when:
- the setup is interesting but not fully confirmed,
- one validation is still pending,
- the narrative exists but price structure is incomplete.

### Promoted
Use when:
- all trigger conditions are present,
- liquidity is acceptable,
- the move still has room,
- invalidation is identifiable.

### Paused
Use when:
- the candidate was valid but momentum faded,
- the regime worsened,
- the spread or volatility became too disorderly.

## Risk framing

Default Tier 3 framework from the article:
- confidence threshold: **0.78**
- position size idea: **1.5%** of portfolio
- take profit idea: **15%**

Always state these as framework values, not promises.

## Suggested output

- Estado:
- Activo:
- Señal observada:
- Confirmaciones:
- Riesgo principal:
- Invalidez:
- Qué falta para mejorar la tesis:
- Conclusión:

## Red flags

Downgrade or reject when you see:
- low-liquidity pumps,
- newsless spikes with no follow-through,
- extreme spread,
- suspicious social-only narratives,
- market regime conflict.

## Source basis

Distilled from the user-provided tbot v2 article:
- Unicorn Hunter concept,
- 30-minute breakout scan,
- regime-gated activation,
- paper-trading-first discipline.

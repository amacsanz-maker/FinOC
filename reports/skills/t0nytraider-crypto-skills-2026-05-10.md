# Skills creados para T0nytraider

Fecha: 2026-05-10
Fuente: artículo PDF sobre tbot v2 compartido por el usuario.

## Skills

### 1) `crypto-regime-check`
Ubicación:
- `skills/crypto-regime-check/SKILL.md`
- `skills/crypto-regime-check/references/regime-rules.md`

Qué hace:
- clasifica régimen crypto en BULL / BEAR / RANGING / DIVERGING,
- usa BTC y ETH como proxies,
- ajusta postura y convicción antes de evaluar activos.

### 2) `crypto-tiered-signals`
Ubicación:
- `skills/crypto-tiered-signals/SKILL.md`
- `skills/crypto-tiered-signals/references/tier-rules.md`

Qué hace:
- estructura señales y watchlists en 3 tiers,
- aplica thresholds de confianza,
- define invalidación, take profit y riesgos,
- mantiene enfoque de paper trading / research-first.

### 3) `unicorn-watchlist`
Ubicación:
- `skills/unicorn-watchlist/SKILL.md`
- `skills/unicorn-watchlist/references/unicorn-rules.md`

Qué hace:
- aísla candidatos Tier 3,
- exige régimen favorable y breakout confirmado,
- define estados `watching / promoted / paused / rejected`,
- prioriza liquidez, invalidación y prudencia.

## Paquetes generados
- `skills/dist/crypto-regime-check.skill`
- `skills/dist/crypto-tiered-signals.skill`
- `skills/dist/unicorn-watchlist.skill`

## Criterios incorporados desde el artículo
- régimen de mercado antes de evaluar activos,
- no-trade como resultado válido,
- separación Tier 1 / Tier 2 / Tier 3,
- Tier 3 solo en régimen favorable,
- transparencia y prudencia antes de capital real.

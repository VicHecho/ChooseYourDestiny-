# Sky conditions around launch snipes: running log

Purpose: note the astrology around launch-snipe setups (wallets buying a token in the first seconds of its launch), per Vic, Dec 7 2026.
Tags come from the bot's own astro code (planetary hours for New York, 40.71 N, 74.01 W). This is a log of observations, not a tested result.

## Entry 1: wallet DHr6UAXD…1qRr, Dec 1–8 2026 (from `/check`, 30-day window)
24 snipes (launch lag ≤60 s) vs 49 ordinary buys. All 24 snipes closed in profit (+2.1 to +17.0 SOL each).

| | Snipes (24) | Ordinary buys (49) |
|---|---|---|
| Moon phase | New Moon 18, Waning Crescent 4, Last Quarter 2 | Last Quarter 30, Waning Crescent 17, New Moon 2 |
| Moon sign | Scorpio 19, Virgo 2, Sagittarius 2, Libra 1 | Virgo 30, Libra 10, Scorpio 9 |
| Day ruler | Sun 13, Moon 7 | Moon 22, Venus 10, Jupiter 7 |
| Planetary hour | Venus 8, Saturn 4, Sun 4, Jupiter 3, Mars 3, Moon 2 | Saturn 10, Jupiter 10, Mercury 9, Mars 7, Venus 6 |
| Moon–Jupiter | square separating 12, square applying 4, none 6 | none 37 |
| Retrogrades | none (Mercury and Venus direct) | — |

Biggest burst: Sun 2026-12-07 09:18–09:59 UTC (Sunday, Sun and Venus hours, New Moon in Scorpio, Moon separating square Jupiter): 13 snipes in 41 minutes, all profitable.

**Caution:** the snipes are bunched into a few sessions (mostly Dec 7), and the wallet switched to sniping that day, so the sky pattern mostly reflects *when* it switched. Treat this as one data point. Of note against Vic's rule "Moon separating square Jupiter = market goes down": these profitable launches happened during a separating square.

## To collect
Each new `/check` with snipes: add an entry. A pattern counts only once it repeats across several wallets and different weeks.

## Entry 2: wallet ApEGuisw…dqq3, Nov 12 – Dec 7 2026 (from `/check`)
64 snipes (launch lag ≤60 s) vs 395 ordinary buys. Snipes won 39/64 and made +235 SOL; ordinary buys won 196/395 and made only +35 SOL. Most of this wallet's profit is snipes a copier can't match.

Spread over a full lunar month, its snipes happened in every moon phase, so no phase "attracted" them. By result:

| Moon phase at snipe | Snipes | Wins | P&L (SOL) |
|---|---|---|---|
| First Quarter | 11 | 7 | +59.7 |
| Last Quarter | 11 | 8 | +63.7 |
| Waxing Gibbous | 7 | 4 | +63.1 |
| Full Moon | 3 | 3 | +19.9 |
| Waxing Crescent | 5 | 3 | +9.2 |
| Waning Gibbous | 4 | 3 | +7.7 |
| Waning Crescent | 9 | 4 | +7.6 |
| New Moon | 14 | 7 | +4.5 |

Other tags: Moon separating square Jupiter in 11 snipes vs 0% of ordinary buys; Moon applying square Mars in 6 snipes vs 0% of ordinary buys. Moon in Scorpio 12 snipes vs 2% of ordinary buys. Mercury and Venus were direct for 62 of 64.

**Cross-check with entry 1:** both wallets sniped the same launches on the morning of Dec 7 (tokens "1", "One", "STC"), so the shared "New Moon in Scorpio, Moon separating square Jupiter" tag is one event seen twice, not two confirmations. Over ApEG's whole month, New Moon snipes were its *weakest* (+4.5 SOL from 14), while the quarter moons and Waxing Gibbous carried the profit. Watch list: snipes at the quarter moons vs the New Moon.

## Entry 3: the "skipped" trades (price glitches in ApEG's `/check`, Dec 1–4 2026)
Nine trades where the old copy simulator filled at a junk price and reported fake profits (+8.5 to +419 SOL on a 0.5 SOL copy). The whale itself lost money on 5 of the 9. PR #5 makes `/check` skip fills like these.

| Time (UTC) | Fake copy | Whale | Moon | Hour / day | Other |
|---|---|---|---|---|---|
| Dec 1 15:59 | +30.2 | −0.86 | Last Quarter, Virgo | Saturn hr, Mars day | |
| Dec 1 17:55 | +419.4 | −0.69 | Last Quarter, Virgo | Mars hr, Mars day | |
| Dec 3 05:18 | +53.7 | +0.33 | Waning Crescent, Libra | Mars hr, Mercury day | |
| Dec 3 15:02 | +8.5 | +0.07 | Waning Crescent, Libra | Venus hr, Jupiter day | |
| Dec 3 15:13 | +46.2 | −0.73 | Waning Crescent, Libra | Mercury hr, Jupiter day | |
| Dec 3 15:17 | +100.2 | −0.60 | Waning Crescent, Libra | Mercury hr, Jupiter day | |
| Dec 4 14:19 | +23.2 | +0.03 | Waning Crescent, Libra | Moon hr, Venus day | Moon sextile Jupiter (applying) |
| Dec 4 17:26 | +135.2 | +0.38 | Waning Crescent, Libra | Sun hr, Venus day | Moon sextile Jupiter (applying) |
| Dec 4 17:45 | +147.2 | −0.33 | Waning Crescent, Libra | Venus hr, Venus day | Moon sextile Jupiter (applying) |

No Moon–Mars or Moon–Venus aspects; Mercury and Venus direct for all nine. Days: Jupiter 3, Venus 3, Mars 2, Mercury 1.

**Caution:** the copy simulation only covers the wallet's most recent 100 trades (Dec 1–7), and the Moon was in Virgo/Libra and waning for most of that stretch, so these tags mostly reflect the window, not the glitches. The glitches are bad price data (tiny or broken trades on thin tokens), not market moves. Logged per Vic for completeness; not a trading signal.

## Entry 4: wallet B6f55Kyf…ZsKR ("skrr", GMGN KOL), Nov 15 – Dec 15 2026 (from `/check`)
4 buys flagged as launch snipes out of 78 trades. All four have *negative* launch lags: the wallet bought before the token's current trading pair existed, i.e. around a migration to a new pool, not at a true launch. Weak data; logged for completeness.

| Time (UTC) | Token | Lag | Whale P&L (SOL) | Moon | Hour / day | Moon–Mars / Moon–Jupiter | Retrogrades |
|---|---|---|---|---|---|---|---|
| 2026-11-18 10:50 | RIPJASON | -143293 s | +2.9 | First Quarter, Pisces | Venus hr / Mars day | - / - |  |
| 2026-12-04 06:21 | GYATT | -191964 s | -0.4 | Waning Crescent, Libra | Moon hr / Jupiter day | - / - |  |
| 2026-12-07 01:39 | SI-01 | -30014 s | +23.1 | New Moon, Scorpio | Venus hr / Sun day | - / square applying |  |
| 2026-12-14 23:21 | NVIDIA | -25 s | +0.0 | Waxing Crescent, Aquarius | Mercury hr / Moon day | - / opposition separating |  |

The one sizeable winner (SI-01, +23.1 SOL) was again on Dec 7 at the New Moon in Scorpio with the Moon applying a square to Jupiter: the same morning as the snipe bursts in entries 1–2. Still one event, now seen across three wallets.

## Entry 5: wallet DxM1hfY8…spPv ("RC", GMGN KOL), Nov 14 – Dec 14 2026 (`/check` after PR #8)
One launch snipe out of 15 complete trades, a near-breakeven flip. Logged for completeness.

| Time (UTC) | Token | Lag | Whale P&L (SOL) | Moon | Hour / day | Moon–Mars / Moon–Jupiter | Retrogrades |
|---|---|---|---|---|---|---|---|
| 2026-12-02 21:51 | JEW | 35 s | +0.3 | Last Quarter, Libra | Sun hr / Mercury day | - / - |  |

## Entry 6: wallet 4BdKaxN8…EFUk ("jijo", GMGN KOL), Dec 14 2026 only (window cut to 1 day: ~10,000 non-trade transactions a day)
One launch snipe, the only complete trade the bot could see.

| Time (UTC) | Token | Lag | Whale P&L (SOL) | Moon | Hour / day | Moon–Mars / Moon–Jupiter | Retrogrades |
|---|---|---|---|---|---|---|---|
| 2026-12-14 23:49 | DOOM | 23 s | +1.2 | Waxing Crescent, Aquarius | Mercury hr / Moon day | - / opposition separating |  |

## Entry 7: wallet 498g1rVn…AayQ ("Frank", GMGN KOL), Nov 18 – Dec 14 2026 (window cut to 26 days by the 10,000-transaction limit)
One snipe out of 10 complete trades. Its lag is −8 s: the wallet bought 8 s before the token's current trading pool opened, so this is either a true launch buy or a buy just before the token moved to a new pool (as in entry 4). Still held at the time of the check.

| Time (UTC) | Token | Lag | Whale P&L (SOL) | Moon | Hour / day | Moon–Mars / Moon–Jupiter | Other |
|---|---|---|---|---|---|---|---|
| 2026-12-12 22:52 | NWB | -8 s | +1.8 (unsold) | Waxing Crescent, Aquarius | Moon hr / Saturn day | - / - | Moon–Venus square applying; Mercury and Venus direct |

**Note:** entries 6 and 7 are two different wallets with small snipes (+1.2 and +1.8 SOL) two days apart, both with a Waxing Crescent Moon in Aquarius. That is one pass of the Moon through one sign, so it repeats the timing, not a pattern. Frank's real profit came from ordinary buys held hours to days (TWO +206 SOL, bought 80 minutes after launch).

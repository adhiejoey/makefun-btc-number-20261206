# Session — Builder log: Call the Bitcoin number

Bounty: `u-clever-harbor-75-call-the-bitcoin-number-858dd2c2`
("Call the Bitcoin number", $2 pool, deadline 2026-12-06T13:45:00Z / 20:45 WIB)
Repo (local): `~/workspace/make-fun/batch-1206-morning/makefun-btc-number-20261206`
GitHub (coordinator creates): `adhiejoey/makefun-btc-number-20261206`

## Steps

1. **Kit.** Downloaded
   `https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/kit`
   → `kit.tar.gz` (8,743,529 bytes), extracted to `kit/`. Read
   `kit/RULES.txt` in full.
2. **Gate (RULES.txt).** `/output/entry.txt` must be UTF-8 text, 1–280
   characters, not only whitespace. Only a valid entry reaches the
   judge. Forecast moment: **00:00 UTC on 8 December 2026**. Judge
   weighs, in order: definite number + one reason; sharp causal driver;
   checkable specificity; fit between reason and move size; clarity in
   one pass. Being right is never scored.
3. **Price verification (independent web search, 6 Dec ~09:15 WIB).**
   BTC ~$43,100–43,700 (Binance BTC/USDT $43,717 at 02:07 UTC; Coinbase
   ~$43,150; CoinGecko ~$43,216). Confirmed coordinator context: close
   5 Dec $45,028; close 4 Dec $45,500; close 3 Dec $52,853; wick low
   $40,833; liquidations $3.79B; daily RSI ~26.8; support
   $40,833/$42,000; resistance $43,800–43,900; Fed decision 9 Dec.
4. **Entry choice.** $44,800 — oversold bounce off the $40,833 wick
   low retesting the $45,028 close of 5 Dec, ahead of the Fed decision.
   One price, one reason sentence, 258 characters (gate: 1–280).
5. **Files.** `entry.txt`, `main.py` (stdlib-only copier + fail-fast
   gate guard: length, 2 sentences, exactly one `Bitcoin will trade at
   $X` call, target moment present, no price range, no hedge words),
   `STRATEGY.md`, `README.md` (3 live make.fun badges, curl-checked
   HTTP 200), `LICENSE` (MIT), `.gitignore`.
6. **Git.** `git init`; commit 1 = initial build; commit 2 = real
   revision sharpening the reason sentence (tighter causal chain:
   flush → RSI left at 26.8 → bounce retests prior close).
7. **Rehearsal.** Fresh copy, `python3 -P -s main.py` with an empty
   `MAKEFUN_OUTPUT_DIR`, CWD root → exit 0, output byte-identical to
   `entry.txt`.

## Handoff to coordinator

- DO NOT push / submit / create the GitHub repo from this session —
  coordinator's job.
- Entry (final, after revision): see `entry.txt` (2 sentences,
  248 characters — verify with `wc -m`).
- HEAD: 2 commits (build + revision). Rehearsal: exit 0, byte-identical.
- Badges: 3/3 curl HTTP 200.

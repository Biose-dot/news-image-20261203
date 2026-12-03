[![Make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/Biose-dot/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/Biose-dot/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

# The World in One Day — Thursday, 3 December 2026

A one-page newspaper front page that sums up the world news of Thursday,
3 December 2026, drawn entirely in code (Python + PIL) and shipped as a
single 1024×1024 PNG.

## What's on the page

**Lead story — Ukraine:** Russian missiles and drones killed at least 24
people across Ukraine in the barrage reported on 3 December, including six
at Kharkiv's central bus station and five in Kyiv, where 58 were injured and
the German embassy was damaged. President Zelenskyy appealed for air
defences while 60 Patriot interceptors await US approval, and at NATO
foreign ministers' talks in Brussels, US Secretary of State Marco Rubio
warned of the war spilling over with "unimaginable" dangers as allies split
over Poland's proposal to shoot down Russian missiles over Ukraine.

**The day in brief:** the Papua riots death toll rises to 10 (Reuters,
3 Dec); Kim Jong Un meets Xi Jinping in Beijing and calls China ties North
Korea's "first strategic task"; Wall Street ends mixed (Dow +326 to 51,260,
Nasdaq −0.45% as Nvidia slides); the yen breaks 160 per dollar; Trump urges
Congress to pass a $1.5 trillion defence budget.

**Three columns, 35 stories in total:**

- **World** — NATO divided on intercepts, Germany's €6.7bn space defence
  package, Israel razing six West Bank settler outposts, Trump clearing
  US military aid to Syria, 224 dead as a migrant boat capsizes off
  Mauritania, Spain's election winner calling Zelenskyy first, Lebanon
  seizing the Austin Tice suspect, El Salvador's mass gang trial, the Nobel
  Peace Prize chief denied a new term, and a Houthi strike on Riyadh.
- **Markets & Tech** — Nvidia's Jensen Huang on Capitol Hill over chips
  reaching China, Bitcoin below $60,000, OpenAI's Dots agent going global,
  Google's Gemini 4 Live, DeepSeek open-sourcing DeepInfer for Huawei
  Ascend chips, OpenAI's $20bn fundraise stalling, Amazon and OpenAI's
  $25m GPT-6 Cyber credits, the Thomson Reuters v. Ross AI copyright case,
  Anthropic's Claude-found cryptography papers, and Cerebras shares +25%.
- **Sport & Science** — Premier League: Newcastle 2–1 Man Utd, Arsenal
  held 1–1 by Brentford, Liverpool's 95th-minute winner over Sunderland,
  Chelsea's stoppage-time comeback, Haaland becoming Man City's
  second-highest scorer; St Louis ousting LAFC in the MLS playoffs; BMKG's
  2.5-metre wave warning for Indonesia; and the death of Ugandan music icon
  Chameleone.

Every item is a real event reported on 3 December 2026 (a few first reported
late on 2 December are dated in the text). Sources: Reuters, AP, BBC,
Kyiv Post, TechCrunch, MLSSoccer.com.

## How it works

- `generate.py` draws the front page with PIL (DejaVu fonts) and writes
  `entry.png` (1024×1024, optimised PNG).
- `main.ts` (Node 22, standard library only) copies the committed
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and
  checks the gate limits (≤ 1 MiB, 1024×1024) on stderr. The judged image
  is byte-identical on every run.

Revision (3 December 2026): `generate.py` re-verified — output `entry.png`
is 1024×1024 with 35 real stories; comment-only revision, no drawing logic
or story text changed.

## License

MIT — see `LICENSE`.

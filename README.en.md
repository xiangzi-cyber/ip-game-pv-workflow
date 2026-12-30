[简体中文](README.md) · [English](README.en.md)

# IP Game Promo PV Workbench · ip-game-pv-workflow

**One person + a team of AIs: a game trailer with a real brand feel.**

Songwriting, music generation, AI video, staged gameplay, editing, branding and the Bilibili premiere — the whole making of the *Stack Duck Co-op* trailer is here. Each of the 24 mistakes made along the way became a check.

**[Play *Stack Duck Co-op* online](https://apiaoqzh.site/duckov/)** · [Hand it to your agent](#hand-it-to-your-agent) · [Mini-game workbench](https://github.com/xiangzi-cyber/duck-minigame-kit)

[![Stack Duck Co-op 15-second teaser — click for the full trailer on Bilibili](docs/media/pv-teaser.gif)](https://www.bilibili.com/video/BV1nKyYzWEJ6/)

**Case study: the *Stack Duck Co-op* trailer.** The duck nobody could catch became the hero: a 90-second duck-chase extraction where humans and AI agents share one leaderboard. Above is the 15-second teaser — **[click it for the full trailer on Bilibili](https://www.bilibili.com/video/BV1nKyYzWEJ6/)**. Contains AI-generated footage and staged gameplay.

## Hand it to your agent

Send this to the agent you already use (Claude, Codex, Cursor…):

> Please install ip-game-pv-guide from https://github.com/xiangzi-cyber/ip-game-pv-workflow and walk me through making a promo trailer for my game. First ask me whose story it tells, the real feeling of that moment, what viewers should do after watching, which platform and how long; only move on once each stage passes its gate.

The project uses the Agent Skills format, so you can also install it with:

```sh
npx skills add xiangzi-cyber/ip-game-pv-workflow --skill ip-game-pv-guide
```

Agents with file and terminal access can read [`skills/ip-game-pv-guide/SKILL.md`](./skills/ip-game-pv-guide/SKILL.md) directly.

Version: see `VERSION` | Author: 小金鱼箱子 (Xiaojinyu Xiangzi)

> Most documents and diagrams are in Chinese.

---

## The whole process

![Overview](./docs/images/overview.png)

Nine stages in four blocks:

- **Pre-production**: settle goal, length, channels and selling points, then a structure script timed to the second
- **Production**: write lyrics and make music while capturing footage
- **Post-production**: get the content right first, then apply branding and make covers
- **Release**: publish to plan, then review with data

The yellow tags in the diagram are **three lock points**. Changing something after its lock point sets off a chain of rework, so confirm carefully before locking.

---

## The nine stages at a glance

| Stage | In one line | Key output | Diagram |
|---|---|---|---|
| 0 Brief | Settle every decision that affects the whole before starting | Project brief | [view](./docs/images/stage-00.png) |
| 1 Structure script | Turn the idea into a structure timed to the second | Beat sheet, shot list 🔒 | [view](./docs/images/stage-01.png) |
| 2 Lyrics | One AI writes, Claude critiques; writing and reviewing stay separate | Final lyrics | [view](./docs/images/stage-02.png) |
| 3 Music | Generate, mix, cut to the beat at exactly the right length | Final audio, timing sheet 🔒 | [view](./docs/images/stage-03.png) |
| 4 Footage | Only shoot what's on the list; review every clip on arrival | Footage log | [view](./docs/images/stage-04.png) |
| 5 Edit | Get the content right first: order, rhythm, key captions | Rough cut, edit decision list 🔒 | [view](./docs/images/stage-05.png) |
| 6 Branding | Don't touch the structure; make every frame recognisably yours | Branded cut | [view](./docs/images/stage-06.png) |
| 7 Cover | Make people want to click in the feed | Covers per platform | [view](./docs/images/stage-07.png) |
| 8 Release | Ship to plan, then review with data | Published work, run log | [view](./docs/images/stage-08.png) |

🔒 = locked at the end of that stage

---

## How it differs from an ordinary template

### 1. Every rule comes from a real failure

For example:
- Garbled text on an AI-generated certificate made it into the final cut → review every clip second by second on arrival
- Gameplay showed "5th place" while the story said "made it first" → check footage for narrative consistency
- A 4-minute song was written, then cut to 90 seconds → structure script first, song second

All 24 cases: [failure case library](./cases/失败案例库.md) (Chinese).

### 2. It evolves

![Self-evolving system](./docs/images/evolution.png)

After each project it records where things stalled, what was redone and which rules were skipped. With enough evidence it proposes changes, which **only take effect after you approve them**. Baselines such as truthfulness and information security can only get stricter, never looser.

---

## How to use it

| Mode | How |
|---|---|
| **Read it yourself** | Follow the table above, stage by stage, with each diagram and document |
| **Let an AI guide you** | Give the `skills/` folder to an agent that supports Skills (Claude, Codex…) and say "help me make a new PV" |
| **Promo cards** | Use [ip-promo-cards](./skills/ip-promo-cards/SKILL.md) alone: gameplay cards, covers and posts from templates; one set of assets, three uses |
| **Record gameplay** | Use [game-footage](./skills/game-footage/SKILL.md) alone: agent-played recording or engine-staged rendering, with shot-scale rules |
| **IP video only** | Use [ip-video-prompt](./skills/ip-video-prompt/SKILL.md) alone: turn your IP's story into prompts for video models |
| **Small commission piece** | Use the light version, 1–2 days: [light version](./07-轻量版-商单小作品.md) |

---

## Files

```
├── README.md              ← Chinese homepage (README.en.md: this page)
├── docs/图解.md           ← all diagrams + explanations
├── 00-复盘与优化.md        ← why the process looks the way it does
├── 01–08 topic docs       ← detailed practice and lessons for each part
├── cases/失败案例库.md     ← 24 real pitfalls
├── skills/                ← Skills for AI (1 lead + 9 stage + 4 tools)
├── templates/             ← Codex task cards, release checklist
├── evolution/             ← run logs, feedback inbox
└── tools/diagrams.py      ← script that draws the diagrams
```

---

Have a suggestion or hit a new pitfall? Open an Issue with the "suggestion" or "pitfall report" template.

Made by **小金鱼箱子**. "Duck Stack" (叠叠鸭) is an original IP, © 小金鱼箱子, copyright registered, all rights reserved. Sister project: [Duck Stack mini-game workbench](https://github.com/xiangzi-cyber/duck-minigame-kit).

**License**: free for personal learning, research and non-commercial sharing; **commercial use requires the author's prior written permission**; the Duck Stack name and character are not licensed. See [LICENSE](./LICENSE).

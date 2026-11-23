# IP 游戏宣传 PV 工作流

> 一个人 + 一群 AI，做出一支有品牌感的游戏宣传 PV，并完成发布。
> 来源：《叠叠鸭科夫》PV（2026-11，1:31，B 站首发并参加 AI 创造公开赛）。
> 作者：小金鱼箱子 ｜ 每做完一个项目，回来补一条经验。

---

## 一、总流程

![总览](./docs/images/overview.png)

> 每个阶段的图解见 [docs/图解.md](./docs/图解.md)。

> 优化后的流程见 [00-复盘与优化.md](./00-复盘与优化.md)：把决策前置，设三个锁定点。

```
前期：0 立项简报 → 1 结构脚本 →【脚本锁定】
制作：2 歌词 → 3 音乐【音乐锁定】 ∥ 4 素材采集
后期：5 剪辑【画面锁定】→ 6 品牌包装 ∥ 7 封面
发行：8 交付与发行 → 复盘
```

| 专题文档 | 内容 |
|---|---|
| [00-复盘与优化.md](./00-复盘与优化.md) | 返工源、关键成功因素、优化后的流程 |
| [cases/失败案例库.md](./cases/失败案例库.md) | **核心**：每条关卡背后的真实失败，持续追加 |
| [01-歌词与主题曲.md](./01-歌词与主题曲.md) | 歌词经验、豆包模板、评审问法 |
| [02-音乐生成与后期.md](./02-音乐生成与后期.md) | 平台选择、prompt、混音、节拍剪辑、音效 |
| [03-素材与实机镜头.md](./03-素材与实机镜头.md) | AI 视频、实机演绎、实录 |
| [04-剪辑结构与品牌包装.md](./04-剪辑结构与品牌包装.md) | 90 秒结构、品牌规范、字幕、署名 |
| [05-封面.md](./05-封面.md) | 封面规格与筛选 |
| [06-发布与宣发.md](./06-发布与宣发.md) | 投稿、宣发、网站版 |
| [07-轻量版-商单小作品.md](./07-轻量版-商单小作品.md) | 1–2 天的轻量流程 |

引导 Skill（给 Agent 用）：

![协作方式](./docs/images/collaboration.png)

- 主导：[skills/ip-game-pv-guide](./skills/ip-game-pv-guide/SKILL.md)，负责调度、锁定节点、验收、进度
- 分段：[pv-00-brief](./skills/pv-00-brief/SKILL.md) · [pv-01-script](./skills/pv-01-script/SKILL.md) · [pv-02-lyrics](./skills/pv-02-lyrics/SKILL.md) · [pv-03-music](./skills/pv-03-music/SKILL.md) · [pv-04-footage](./skills/pv-04-footage/SKILL.md) · [pv-05-edit](./skills/pv-05-edit/SKILL.md) · [pv-06-brand](./skills/pv-06-brand/SKILL.md) · [pv-07-cover](./skills/pv-07-cover/SKILL.md) · [pv-08-release](./skills/pv-08-release/SKILL.md)
- 工具 Skill：[ip-video-prompt](./skills/ip-video-prompt/SKILL.md)，IP 故事 → 分镜 → H3 视频提示词（可单独使用，素材阶段调用）
- 每个分段完成后提交【阶段报告】，主导验收通过才进入下一阶段

自进化：

![自进化系统](./docs/images/evolution.png)

- [skills/pv-evolve](./skills/pv-evolve/SKILL.md)：读取运行记录、反馈、Issues，按证据门槛生成修改提案，经批准后合入
- [evolution/](./evolution/)：运行记录与反馈收件箱 ｜ [CHANGELOG.md](./CHANGELOG.md) ｜ 当前版本见 [VERSION](./VERSION)
- 外部建议：在 GitHub Issues 用「改进建议」「踩坑报告」模板提交

模板：
- [templates/Codex任务卡模板.md](./templates/Codex任务卡模板.md)
- [templates/发布检查清单.md](./templates/发布检查清单.md)

---

## 图解

<table>
<tr><td><img src="./docs/images/stage-00.png" width="300"><br>0 立项简报</td><td><img src="./docs/images/stage-01.png" width="300"><br>1 结构脚本</td><td><img src="./docs/images/stage-02.png" width="300"><br>2 歌词</td></tr>
<tr><td><img src="./docs/images/stage-03.png" width="300"><br>3 音乐</td><td><img src="./docs/images/stage-04.png" width="300"><br>4 素材采集</td><td><img src="./docs/images/stage-05.png" width="300"><br>5 剪辑</td></tr>
<tr><td><img src="./docs/images/stage-06.png" width="300"><br>6 品牌包装</td><td><img src="./docs/images/stage-07.png" width="300"><br>7 封面</td><td><img src="./docs/images/stage-08.png" width="300"><br>8 交付与发行</td></tr>
</table>

### IP 视频导演（ip-video-prompt）

![IP 视频工作流程](./docs/images/ipv-1-flow.png)

<table>
<tr><td><img src="./docs/images/ipv-2-text-safety.png" width="460"><br>文字安全：不画带字的东西</td><td><img src="./docs/images/ipv-3-editability.png" width="460"><br>可剪辑性：PV 只用其中几秒</td></tr>
</table>

> 点图片可看大图。全部图解集中在 [docs/图解.md](./docs/图解.md)。

---

## 二、第 0 步：备料（开工前必须想清楚）

| 项目 | 叠叠鸭的答案 | 为什么重要 |
|---|---|---|
| 这支片子讲谁的故事？哪个是我？ | 排第 6 的鸭子就是我 | 有"我"，片子才有魂 |
| 我那一刻的真实感受（原话） | 「久违的属于我的正义终于到了」 | 全片最好的一句，AI 编不出来 |
| 看完要观众做什么 | 点开就玩 | 决定结尾怎么收 |
| 发在哪、横屏还是竖屏、多长 | B 站横屏，约 90 秒 | 决定结构和素材比例 |
| 产品真有的卖点（不许虚构） | 90 秒撤离、Agent 下场、同榜 | 防止虚假宣传 |
| 品牌资产 | 配色、字体、logo、宣传卡片 | 决定品牌感 |
| 预算和 AI 额度 | Codex 本周只剩 30% | 决定任务怎么分 |

## 三、贯穿全程的原则

1. **真实第一。**游戏画面只用真实规则跑出来的；AI 想象的画面只用来讲故事，并标注「概念画面」。实机演绎标「游戏实机画面演绎」。
2. **一个人看不见自己的毛病。**写的和审的分开：豆包写，Claude 挑刺；Claude 剪，剪辑指导和我来挑。
3. **带着具体问题去问。**不要说「帮我看看」，要说「0:36 那句字幕对不对」「前 5 秒能不能留住人」。
4. **每一版都留档。**v1、v2…v5.4，出问题可以回退。我按时间戳提意见，AI 按时间戳改。
5. **AI 任务拆细。**一张任务卡只做一件事，写清楚输入、输出、验收标准（见模板）。
6. **安全。**任何截图、分享链接、文档里都不能出现 token、密钥、MCP 配置。发出去之前先检查一遍。
7. **尊重别人，也尊重自己。**片尾署名写清楚每个人、每个 AI 做了什么。

## 四、什么时候算「做完了」

- 内容和故事：我自己看三遍，不再想改情节 → 停，转去做品牌感。
- 品牌感：截任意一帧，都能看出是叠叠鸭（配色、字体、logo、窗口框）。
- 细节：没有乱码画面、没有遮脸的字、没有突兀的音效、没有虚构的玩法。

---

## 五、上传 Git 前注意

- `.gitignore` 已排除视频、音频、大图。仓库里只放文档和脚本。
- 不要把原项目里带账号信息的指令文件直接放进来（例如 Agent 录制指令），要先删掉凭证再放。
- 游戏源码（duckduck）不放进这个仓库。

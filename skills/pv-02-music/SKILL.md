---
name: pv-02-music
description: IP 游戏宣传 PV 的音乐阶段：写 Suno/Mureka prompt、挑歌、混音、按节拍剪到目标时长、加音效。主导 Skill 进入阶段 2，或用户要生成和处理宣传曲时使用。
---

# 阶段 2 · 音乐

> 分段 Skill，通常由主导 Skill「ip-game-pv-guide」调用；也可以单独使用。
> 开始前先读项目文件夹里的 `PV进度.md`，拿到前面阶段的结论。只做本阶段的事，不越界。
> 详细经验见仓库根目录对应文档。

## 生成
- 平台：要能下载 **WAV 和分轨**（人声 / 伴奏）。Suno 免费不能下载；Mureka 新用户试用可下载分轨。
- 段落标签用方括号并写动态：`[Verse - minimal beat, vocal upfront]` `[Pre-Chorus - building snare roll]` `[Chorus - full drums, big drop]`；圆括号会被唱出来。
- 清亮人声：`bright, clear, light boyish tenor, airy, not deep, not thick`；不要 spoken narration、deadpan、half-spoken、close-mic。
- Exclude：`lo-fi, muffled, distorted vocal`（要萌词凶曲时再加 anime、power ballad、belting）。
- 开头先唱钩子：`[Intro - sung hook, bright high voice]`。
- 拟声（如鸭叫）AI 只会唱成字，真音效后期插。
- 一次只改一处；多抽几次，用耳朵挑 2–3 版。

## 后期
1. 人声 EQ 提亮 + 压缩 + 轻回声；伴奏 EQ 让出人声频段；混合后响度 -14 LUFS、峰值 -1 dB。
2. 测 BPM 和节拍，**所有剪辑点落在强拍**；按 PV 结构拼：钩子 → 主歌 → 预副歌 → 副歌 → 空拍插音效 → 纯伴奏段 → 最后副歌 → 尾奏淡出 3 秒。
3. 音效用有免费授权的音源；降约 8 dB、软化起音、加一点混响。
4. 输出：成品音频 + 关键时间点表（钩子、副歌、空拍、纯伴奏段、结尾），交给剪辑阶段。

## 关卡
- 前 10 秒有钩子
- 不看歌词能听清大部分字
- 副歌明显比主歌更炸
- 有一段可用的纯伴奏
- 剪辑点无接缝
- 音效不吓人、不抢人声
- 外放和耳机都听过
- 已输出关键时间点表

## 交回给主导的阶段报告（必须用这个格式）

```
【阶段报告】阶段 2 · 音乐
产出：<文件名 / 链接 / 版本号>
关卡：
  ✅ / ❌ <逐条对应下面的关卡>
跳过的关卡及原因：<没有就写「无」>
需要用户决定：<没有就写「无」>
建议下一步：<一句话>
```

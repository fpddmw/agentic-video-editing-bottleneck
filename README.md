# 视频剪辑 Agent 瓶颈诊断

给 Agent 同一份剪辑要求之后，逐步检查候选素材、视觉与声音证据、时间定位、叙事编排、出片和审片。完整矩阵包含 15 次首轮工作流、12 次 Oracle、8 次独立配对验证，以及 8 次审片试验。

在魔搭可以直接阅读完整展板、播放公开成片和查阅时间线。 [打开在线展板](https://www.modelscope.cn/studios/fpddmw/agentic-video-editing-bottleneck?mode=full)

[展板 HTML 源文件](full-matrix.html) · [逐项工作流与时间线](data/full-matrix.json) · [模块逐项结果](data/full-module-observations.json) · [实验方法](docs/PROTOCOL.md)

## 公开成片

- NASA 在轨 Vlog 保留四个工作流的网页转码。素材与原声由 NASA / Don Pettit 提供。 [原生 Codex](assets/orbit-native.mp4) · [Codex + VIVID](assets/orbit-vivid.mp4) · [OpenStoryline](assets/orbit-openstoryline.mp4) · [AVT](assets/orbit-avt.mp4)
- Cinestudy 集市访谈由 Greg Sabo 执导并负责 A 机摄影，Greg Sabo 和 Peter John Ross 联合制作并主持，Peter John Ross 负责 B 机。剪辑来自列出的实验工作流及 Codex。© Copyright Sonnyboo™ All Rights Reserved ®。#CINESTUDY #SONNYBOO #SABOROSS。[素材与发布要求](https://cinestudy.org/2026/02/20/edit-this-podcast-documentary/) · [原生 Codex](assets/interview-native.mp4) · [Codex + VIVID](assets/interview-vivid.mp4) · [video-use](assets/interview-video-use.mp4)

## 先导实验记录

[先导展板](index.html) · [历史验收记录](docs/STATUS.md) · [先导数据](data/summary.json) · [WeVisCut 等早期补测](data/legacy-cases.json)

### 从罗曼望远镜装配开始

固定旁白要求在第五句展示装配延时。旧成片用了硬件近景。文字检索把正确素材的 40–50 秒段排到第一，但自动居中取出的约 4 秒仍不足以展现装配进程。人工给出 22 秒附近的区间后，替换第 5 句对应的 95 帧，其他解码画帧和旁白保持一致。原片第二句的黑场也依然存在。

| 对照 | NASA 源片区间 | 画面 |
| --- | --- | --- |
| 原生 VideoAgent 成片 | 硬件集锦 30.000–33.969 秒 | [原选段](assets/roman-original.mp4) |
| Qwen 文字检索后居中取段 | 装配延时 43.021–46.979 秒 | [自动选段](assets/roman-retrieved-center.mp4) |
| 人工定位光学组件装配阶段 | 装配延时 22.000–25.958 秒 | [人工选段](assets/roman-human-window.mp4) |

建议直接看画面核对一句要求：这几秒能否看出部件如何装到一起？三段公开样本提取自相同的成片区间，均为静音。素材由 NASA Goddard Space Flight Center / Scott Wiessinger 提供。 [原片与哈希](data/roman-sources.json) · [NASA 素材使用指南](https://www.nasa.gov/nasa-brand-center/images-and-media/)

### 其他先导结果

- **感知与切分**　12 个事件。1 FPS、4 FPS 和等预算主动选帧都答对 11 个。10 秒固定切片单段完整覆盖 7 个事件，重叠窗口覆盖 10 个，允许拼接相邻固定窗口后覆盖 12 个。 [感知记录](data/perception.jsonl) · [切分结果](data/segmentation.json)
- **检索**　冻结 51 个候选，做了 20 条查询，其中 16 条可回答。ImageBind、Qwen 视频向量和 Qwen 视觉描述转文本向量的 Hit@1 分别是 10/16、7/16、11/16。计分按标注的可替代时段，4 条无答案单独检查。 [查询与标注](data/queries.json) · [拒识记录](data/rejection.jsonl)
- **完整工作流**　AgenticVBench 的 TED 和 Skateboarding 各做两次。TED 两条均为 75 秒，滑板两次均在 30 分钟预算耗尽时停在素材定位。成片按 Brief 逐项看片和做文件检查。VIVID 组在 macOS 使用其上游媒体工具，共用 Codex 和 FFmpeg。 [时间线与看片记录](data/manual-review.json) · [任务来源与版本](data/benchmarks.json)
- **已有失败复测**　罗曼用了精确区间和自动检索两种替换。在轨 Vlog 固定 11 个候选、使用 Qwen3.5 9B，给另一组增加同期声转录。无关开场被去掉，但所选窗口仍没有拍到真正喝水。 [Vlog 选段](data/orbit-intervention-caption-asr.json)
- **WeVisCut 意图拆解**　两条 Gallery 成片和一条人类纪录片剪辑，共 33 个窗口。用固定版本的公开 Stage 2，对照仅旁白与加入画面描述两种输入。公开数据保留章节意图、视觉策略和时间戳，可与逐段观察对照。 [意图与证据](data/history/weviscut-intent.json) · [看片记录](data/history/weviscut-intent-review.json)

## 复看与复跑先导试验

下载或克隆仓库后，在浏览器中打开 `index.html`。可以用 Python 3 重算公开表格，也可以用 FFmpeg 从 NASA 原片重建三段视觉对照。

```sh
python3 scripts/check_results.py
python3 scripts/replay_roman.py
```

第二条命令默认从 NASA 下载素材，校验 SHA-256 后生成 `replay/`。已有源片可以用 `--media-dir` 指定。脚本复现已经记录的三个源区间，独立于 Agent 检索与原旁白渲染。公开结果附上素材标识、版本、时间戳、人工复核和检索明细。完整的 Agent 环境还依赖原工作区的模型权重与运行器。

TED 和滑板素材从 AgenticVBench 的关联镜像取得。TED 的公开许可限制二次剪辑传播，仓库提供原讲座链接、时间线索引和验收记录。 [TED 使用政策](https://www.ted.com/about/our-organization/our-policies-terms/ted-talks-usage-policy) · [AgenticVBench](https://github.com/PhiloLabs/agentic-vbench)

指标适用于这批任务。同一批滑板任务的两次超时记录不用于比较成片质量。 [计划与验收范围](docs/STATUS.md)

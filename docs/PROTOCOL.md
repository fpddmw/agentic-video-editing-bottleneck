# 完整实验怎么跑

公开数据记录每次运行的任务、模型、时间线、实际出片和核验。一个任务能成功解码、满足时长、完成 Brief 是三个不同的检查项。公开版的每个案例保留来源和能复核的记录。

## 完整工作流

第一轮包含 15 个任务和系统组合。NASA 在轨 Vlog 对比原生 Codex、Codex 接入 VIVID、OpenStoryline 和 AVT。Cinestudy 访谈对比原生 Codex、Codex 接入 VIVID 和 video-use。TED、Panel、Skateboarding、Skating 各做原生和 VIVID 两组。视频验收从成片和时间线出发，逐项看素材、剪入位置、原声、主体和画面格式。 [AgenticVBench](https://github.com/PhiloLabs/agentic-vbench)

原生组与 VIVID 组共享模型、素材和任务输入。VIVID 组用上游媒体工具完成观察、证据记录和检查，Codex 编排各步骤，FFmpeg 渲染。运行环境是 macOS。上游 VIVID managed worker 的 Linux 与 OpenRouter 环境单独记录。 [VIVID](https://github.com/yuwenhan07/VIVID)

AVT 组保留分段、字幕描述、筛选和故事编排，使用本地千问模型适配。video-use 组保留原版的转录打包、EDL、画面与波形检查和渲染工具，词级时间戳由本地 Whisper 提供。 [AVT](https://github.com/ylingfeng/AVT) · [video-use](https://github.com/browser-use/video-use) · [OpenStoryline](https://github.com/FireRedTeam/FireRed-OpenStoryline)

媒体检查用 FFprobe 记录实际时长、画面大小、编解码器和声道数。FFmpeg 完整解码后，再对照起止时间、抽帧和原录音检查关键要求。标题暗场仍需看片确认。超过单次预算、编码中断或成片损坏的原始尝试有保留记录。技术恢复沿用对应的镜头、字幕和时间线，并保留后处理记录。

## 干预与独立案例

Oracle 对照用四个素材案例，每个给三种逐步增加的证据。第一种给可选的正确候选，第二种补充事件发生区间，第三种再给事件先后或因果关系。Agent 每次独立选镜头和出片。

独立验证包含 React Conf 主题演讲、Piper、博尔特北京百米决赛和联合国气候行动峰会演讲。每个任务比较 VIVID 基线和增加剪入区间核验的版本。核验版从实际源区间、转录和已渲染片段取证，复查关键动作和叙事条件。

Piper 两组的 macOS 系统朗读返回了空音轨。技术恢复沿用各组已选好的镜头和旁白文本，用同一个本地 Piper TTS 声线 `en_US-lessac-medium` 生成旁白。复听时检查生成语音、原片环境声和尾卡。 [Piper TTS](https://github.com/OHF-Voice/piper1-gpl)

## 模块实验

| 模块 | 输入与比较 | 检查项 |
| --- | --- | --- |
| 切分 | 固定窗口、重叠窗口、镜头检测、镜头与语句边界 | 单候选与相邻合并覆盖、时间重叠、索引规模 |
| 感知 | 24 个事件，1 FPS、4 FPS、等预算主动选帧及原生视频输入 | 每事件判定、时间戳、模型与观察成本 |
| 检索 | 40 条需求，包括 8 条无答案，冻结每个素材池的候选集 | 前 1、5、10 条命中，正确片段是否被最终剪入 |
| 定位 | 固定候选，比较整段、稀疏帧、密集帧以及加入音画提示 | 入出点误差与事件保留 |
| 规划 | 六条 MEDit-Bench 原片及 18 条原始意图，依次提供模型描述、看片核对的描述、必需候选及顺序 | 三份参考的 Temporal F1 和 mIoU、必需候选、顺序 |
| 审片 | 两条已有错误的初稿，四种不同核验条件 | 问题发现、定位、修复与原内容保留 |

感知中的原生视频输入使用完整权重的 Qwen3-VL-2B。旧抽帧条件使用本机量化模型。样本内的差异同时受输入方式和运行权重影响。比较另有两个使用完整权重的接触图检查。 [Qwen3-VL-2B](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct)

规划取公开镜像中按文件大小排序最小的六条可下载原片，复用作者发布的意图和三份人工标注。每条原片均分成 24 个候选，每个候选用两帧写描述。四个条件共享候选及展示顺序，模型给出剪入顺序，固定取每个所选候选的居中 18 秒。E3 的必需候选来自多份参考的重叠，E4 再提供至少两份参考一致的顺序。逐参考算 Temporal F1 和 mIoU 后取平均。这些指标会受到固定候选和固定截取限制。公开表提供意图和剪辑时间码，难度分层缺少公开标签。 [原始标注](https://huggingface.co/datasets/kattyan/MEDit-Bench/tree/87c88bc316ac457088342fa988383f0c3400e091) · [原片镜像索引](https://huggingface.co/datasets/TornadoLabs/medit-bench/tree/f27e04154b7117799614895d61aefd9cc262ee73)

## 素材和公开结果

素材来源记录包含原任务名、上游版本、原片链接、大小和 SHA-256。素材时间戳以原文件为准。罗曼望远镜的静音对照可直接播放，其他第三方素材随使用授权分发。公开版提供可用的时间线与复核证据，模型输出按研究案例呈现。

滑板 Brief 把 Kroon 的阶段性领先写成最终获胜。官方公布 Winberg 以 91.11 分夺冠，Kroon 以 85.16 分排第四。原任务轨迹与事实修订版可用于对照目标遵循和事实保真。 [赛事主办方公布的成绩](https://simple.session.ee/news/intense-skateboarding-battle-sky-brown-and-hampus-winberg-crowned-champions)

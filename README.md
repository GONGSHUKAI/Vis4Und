# Vis4Und

论文精读与基础知识：https://gongshukai.github.io/Vis4Und/

<!-- catalog:start -->
## 论文

### LLM（7 篇）

- [LLaVA-OneVision-2.5](https://gongshukai.github.io/Vis4Und/papers/llava-onevision-2.5/)（多模态大模型 / Full-Duplex · arXiv:2612.38897）— 通过 APC 码流峰值块分词与 Fork-and-Commit 全双工架构，单权重统一离线视频理解与 30 fps 实时流交互。
- [Full-Duplex Is the Next ReAct](https://gongshukai.github.io/Vis4Und/papers/full-duplex-2027/)（多模态大模型 / Agentic RL / Full-Duplex · Blog · Yiwen Shao）— 80 ms 全双工前端与异步推理后台双系统收敛，拆解评测基准、垂直场景、双向编排、全双工视觉、桌面连接层与具身六大方向。
- [Frontier SFT Recipe](https://gongshukai.github.io/Vis4Und/papers/frontier-sft/)（大模型 / Agentic RL · Blog · Shuyao Xu）— 系统拆解前沿 SFT 任务覆盖（真实查询、逆向生成与可验证设计任务）与轨迹合成（教师蒸馏、拒绝采样与提示蒸馏）完整配方。
- [A Visual Guide to Looped Transformers](https://gongshukai.github.io/Vis4Und/papers/looped-transformers/)（大模型 · Blog · Grootendorst）— 图解 Prelude-Core-Coda 深度循环架构，对比 Inkling 2 Mini 与 GLM-5.4 的跨轮稳定门控及长上下文 KV 缓存压缩。
- [Predicting LoRA Size](https://gongshukai.github.io/Vis4Und/papers/engram-lora-size/)（大模型 · Blog · Engram）— 以香农比特统一度量数据集与适配器，从随机矩阵谱推导单层容量递减律，结合多层超加性标定在 5% 误差内预测最小 LoRA 秩。
- [BREAD](https://gongshukai.github.io/Vis4Und/papers/bread/)（大模型 / Agentic RL · arXiv:2506.17211）— 采样全错时二分检索最短专家前缀作锚点并分支同策略续写，诱导沿推理链回退的内生课程，约 3 倍加速训练。
- [LUFFY](https://gongshukai.github.io/Vis4Und/papers/luffy/)（大模型 / Agentic RL · arXiv:2504.14945）— 在 GRPO 组内混入专家轨迹并以 f(r)=r/(r+γ) 放大低概率关键词元梯度，突破同策略探索上限并避免熵坍缩。

### Generation（0 篇）


### Robotics（42 篇）

- [PyRUA-Coder 1.0](https://gongshukai.github.io/Vis4Und/papers/pyrua-coder/)（Robot Harness & RUA · arXiv:2612.17172）— 以可执行 Python 代码与行级残差注释（RCR）替代冗长 CoT，纯仿真训练 27B 模型在单卡 4090 实现 0.91s/轮零样本操控。
- [OmniRUA](https://gongshukai.github.io/Vis4Und/papers/omnirua/)（Robot Harness & RUA / Full-Duplex · GitHub · OmniRUA）— 单张 RTX 5090 上的混合 DeltaNet+注意力基座，以三大状态不变量统一 36 Hz 监控、8.7 ms 原生双语语音唤醒与零幻觉全双工操作。
- [Neso](https://gongshukai.github.io/Vis4Und/papers/neso/)（Robot Harness & RUA / Simulation · arXiv:2612.02557）— 零示教 Codex+MCP 接口下，借可验证物理进度差分 PGPO（Neso-RL）、树状课程与退火早停千卡时训出 27B 再蒸馏 4B 反超。
- [GR00T 2](https://gongshukai.github.io/Vis4Und/papers/gr00t-2/)（WAM / Robot Harness & RUA / Simulation · Whitepaper · NVIDIA GEAR）— 基于 Cosmos-Predict2.5 的 2B 世界动作模型与 Lightning 轻量化变体，靠视频-动作联合流匹配实现零遥操跨本体 X-Adapt、真机 GRPO 自模仿、MCP 智能体编排与 SONIC 人形全身操控。
- [Fast-RUA](https://gongshukai.github.io/Vis4Und/papers/fast-rua/)（Robot Harness & RUA · arXiv:2612.06021）— 用 3D Python Harness 卸载几何计算，结合关思考短文本 SFT、开思考 VQA 混训与 650h 轻量 RL 实现亚秒级本地控臂。
- [Yuheng](https://gongshukai.github.io/Vis4Und/papers/yuheng/)（Robot Harness & RUA / VLA · arXiv:2611.38542）— 以单条示教关键帧为上下文视觉标尺，结合双线性尺度头与语义对齐数据，单次前向输出校准任务进度分。
- [RoMA](https://gongshukai.github.io/Vis4Und/papers/roma/)（Robot Harness & RUA / Simulation · arXiv:2611.41797）— 编程智能体零示教合成 5,000 个带自动验证的 SAPIEN 环境，靠提示词标定射线算术实现跨仿真器与真机零样本迁移。
- [RoboUniverse-10K](https://gongshukai.github.io/Vis4Und/papers/robouniverse-10k/)（Robot Harness & RUA / Simulation · arXiv:2611.31002）— 从真实视频自动构建 10,807 个 Harbor 隔离物理环境与 Verified-500 基准，以无 IK 纯关节轨迹 SFT 激活具身编程智能体。
- [PEAR](https://gongshukai.github.io/Vis4Und/papers/pear/)（Robot Harness & RUA / Simulation · arXiv:2611.18562）— 零示教零外部视觉工具，用三阶段纯仿真强化学习让 27B 推理模型原生输出末端位姿操控双臂真机，通用基准零退化。
- [nanoAstra](https://gongshukai.github.io/Vis4Und/papers/nanoastra/)（Robot Harness & RUA / VLA · arXiv:2611.29338）— 将 5,310.5h 真机与 UMI 轨迹重组为并发双臂语义动作步，结合 CP-SFT、Wasserstein 数字损失与流式 Prefill 实现零样本操控。
- [SuperMimic](https://gongshukai.github.io/Vis4Und/papers/supermimic/)（WAM / Simulation · arXiv:2610.28480）— 单可微世界模型摊销全库人形刚体动力学，短程想象 BPTT+Critic 单张 H100 3 小时反超 128 卡 SONIC、降本超 1000× 并零样本迁移 G1 真机。
- [PyRUA-Lean](https://gongshukai.github.io/Vis4Und/papers/pyrua-lean/)（Robot Harness & RUA · arXiv:2610.01939）— 将工具调用换成可执行 Python cell，700 个仿真实例成功率 63.1% → 71.7%、输入 token 减 65%，GRPO 4B 规划器 18.8% → 44.1%。
- [EASG](https://gongshukai.github.io/Vis4Und/papers/easg/)（Robot Harness & RUA / VLA · arXiv:2610.12832）— 将 TCP 三维坐标轴与表面深度射线投影至腕部图，配合单行 BNF 与零参数 FSM 语法约束解码打通零样本操控与 0.8B 微调。
- [MotorMind](https://gongshukai.github.io/Vis4Und/papers/motormind/)（Robot Harness & RUA · arXiv:2609.38078）— 冻结通用 VLM 分饰规划、执行、监控、验证与记忆，输出中层动作交确定性控制器；LIBERO-PRO 零样本 66.7%。
- [ME-Dex 1.0](https://gongshukai.github.io/Vis4Und/papers/me-dex/)（WAM / Tactile · arXiv:2609.21449）— 视频、触觉、动作三专家联合去噪的世界动作模型，把触觉作为要预测的未来观测并将夹爪与灵巧手统一到规范手。
- [τ₀-VLA](https://gongshukai.github.io/Vis4Und/papers/tau0-vla/)（VLA / WAM / Robot Harness & RUA · arXiv:2608.16885）— 带执行记忆的高层在不确定时做子任务束搜索，世界模型想象后果、价值模型打分后提交，长程真机 27.5% → 45.0%。
- [RA-VLA](https://gongshukai.github.io/Vis4Und/papers/ra-vla/)（VLA / Robot Harness & RUA · arXiv:2608.25585）— GR00T N1.5 外挂 DTW 监督示范检索器，动作头逐层拼入检索片段并施以 margin 损失，留出套件 0.2085 → 0.3845。
- [OpenETA](https://gongshukai.github.io/Vis4Und/papers/openeta/)（Robot Harness & RUA · arXiv:2608.03924）— 以受控单步闭环协议隔离规划与物理执行，凭腕部 TCP 投影、按需查深度与两阶段 SFT 将 27B 训成零动作头毫米级智能体。
- [Motus2](https://gongshukai.github.io/Vis4Und/papers/motus2/)（WAM / Tactile · arXiv:2608.30237）— 一套权重分饰策略、模拟器、评估器的自进化世界模型；触觉作旁路专家在动作块内每 0.2 s 修正一次动作。
- [RoboTTT](https://gongshukai.github.io/Vis4Und/papers/robottt/)（VLA / Robot Harness & RUA · arXiv:2607.15275）— GR00T N1.7 动作头每层加入测试时训练（TTT）快权重并扩至 8K 步上下文，三个装配任务平均完成分 42 → 79。
- [N₀-VTLA](https://gongshukai.github.io/Vis4Und/papers/n0-vtla/)（VLA / Tactile · arXiv:2607.23782）— 先预测动作块的触觉变化潜变量 z 再条件化 π0.5 动作专家，20 个仿真任务 44.0% → 63.8%，并提出离线 RL 方法 ALTER。
- [N₀-TWAM](https://gongshukai.github.io/Vis4Und/papers/n0-twam/)（WAM / Tactile / Force · arXiv:2607.23783）— 视频、触觉、动作三专家非对称 MoT 世界动作模型：未来触觉与视频联合生成，当前触觉在力空间经交叉注意力读入。
- [HiMe](https://gongshukai.github.io/Vis4Und/papers/hime/)（VLA / Robot Harness & RUA · arXiv:2607.03449）— π0.5 执行、Qwen3-VL-8B 判完成、GPT-4o 在交接点维护图文记忆的三层框架，WidowX 长程任务进度 65% → 90%。
- [UniDoorManip](https://gongshukai.github.io/Vis4Und/papers/unidoormanip/)（Simulation）— 拼出 10,217 个门资产仿真，将开门解耦为抓/拧/拉三阶段并逆序条件训练，仿真 6 类拉门均分 84.5%。
- [T-Rex](https://gongshukai.github.io/Vis4Und/papers/t-rex/)（VLA / Tactile · arXiv:2606.17055）— 去噪轨迹在 τ=0.4 劈开，纯触觉小专家在动作块内高频重跑后 4 步；12 个灵巧手任务均分 65（最强基线 35）。
- [ASPIRE](https://gongshukai.github.io/Vis4Und/papers/aspire/)（Robot Harness & RUA · arXiv:2607.00272）— 编码智能体读逐原语轨迹调试机器人程序并经独立复现沉淀跨任务技能库，LIBERO-Pro 三套件均分达 72%–99.2%。
- [τ₀-WM](https://gongshukai.github.io/Vis4Und/papers/tau0-wm/)（WAM / Robot Harness & RUA · arXiv:2606.01027）— 单 Wan2.2-5B 视频主干同时承担动作生成与候选动作多视角未来想象打分，4 个长程真机任务 0.44 → 0.64。
- [SOMA](https://gongshukai.github.io/Vis4Und/papers/soma/)（VLA / Robot Harness & RUA · arXiv:2605.22283）— 可动头部扫描并用 YOLO-World、DINOv3、VGGT 压缩物体 3D 记忆 token 注入 DiT，视野外真机任务 18% → 28.3%。
- [TIC-VLA](https://gongshukai.github.io/Vis4Und/papers/tic-vla/)（VLA / Robot Harness & RUA · arXiv:2602.02459）— 把慢 VLM 的 KV cache 连同推理延迟 Δt 和期间位移 Δp 喂给 10 Hz 导航专家，DynaNav 成功率达 55.29%。
- [OptimusVLA](https://gongshukai.github.io/Vis4Und/papers/optimusvla/)（VLA / Robot Harness & RUA · arXiv:2602.20200）— 为 π0.5 外挂检索先验与 Mamba 局部记忆直接改造 flow 去噪起点，LIBERO 98.6 且去噪步数 NFE 从 10 降至 3.2。
- [TT-VLA](https://gongshukai.github.io/Vis4Und/papers/tt-vla/)（VLA / Robot Harness & RUA · arXiv:2601.06748）— 以 VLAC 进度差分为奖励、每 8 步无价值函数 PPO 更新 LoRA 并每回合重置，15 个未见任务平均提升 0.8–3.8 点。
- [ActiveVLA](https://gongshukai.github.io/Vis4Und/papers/activevla/)（VLA / Robot Harness & RUA · arXiv:2601.08325）— 相机不动而在重建点云上挑 3 个虚拟视点并 4 倍缩焦放大，BridgeVLA 在 RLBench 上从 88.2% 升至 91.8%。
- [ACoT-VLA](https://gongshukai.github.io/Vis4Und/papers/acot-vla/)（VLA / Robot Harness & RUA · arXiv:2601.11404）— π0.5 先去噪出 15 点粗参考轨迹再抽隐式先验引导动作头，LIBERO 98.5%、LIBERO-Plus 75.7% → 88.0%。
- [SONIC](https://gongshukai.github.io/Vis4Und/papers/sonic/)（Simulation / VLA · arXiv:2511.07820）— 将人形全身动作跟踪沿模型（42M）、数据（700h/1亿帧）与算力（2.1万卡时）三轴规模化，并构建统一潜在词元空间打通运动规划、VR 遥操与 VLA 全身移动操作。
- [DoorMan](https://gongshukai.github.io/Vis4Und/papers/doorman/)（Simulation · arXiv:2512.01061）— 首个纯 RGB 零样本迁移的人形全身开门策略，经光真实随机化 PPO → DAgger → GRPO，G1 真机穿门 83% 且快于遥操。
- [MemoryVLA](https://gongshukai.github.io/Vis4Und/papers/memoryvla/)（VLA / Robot Harness & RUA · arXiv:2508.19236）— 在 VLM 与 DiT 动作头间插入感知-认知记忆库并按相似度合并条目，真机 6 个时序任务平均成功率 57 → 83。
- [Tactile-VLA](https://gongshukai.github.io/Vis4Und/papers/tactile-vla/)（VLA / Tactile / Force · arXiv:2507.09160）— 触觉 token 进 VLM 前缀并输出目标力交位置-力混合控制器，实现「轻一点」「用力」等力度指令零样本泛化。
- [ForceVLA](https://gongshukai.github.io/Vis4Und/papers/forcevla/)（VLA / Force · arXiv:2505.22159）— 为 π0 加入力感知 MoE 在 VLM 后融合 6 维力/力矩，5 个真机接触任务平均成功率从 37.3% 升至 60.5%。
- [Real-is-Sim](https://gongshukai.github.io/Vis4Und/papers/real-is-sim/)（Simulation · arXiv:2504.03597）— 以 60 Hz 同步的 Embodied Gaussians 数字孪生作策略唯一接口，离线评估与真机排序一致且 PushT 达 81.7%。
- [DoorBot](https://gongshukai.github.io/Vis4Und/papers/doorbot/)（Tactile / Force · arXiv:2504.09358）— 状态机 + 6 原语 + 肘关节电机电流触觉闭环（免外置 F/T），20 扇校园未见门 400 次真机试验平均成功率 90%。
- [GR00T N1](https://gongshukai.github.io/Vis4Und/papers/gr00t-n1/)（VLA / Simulation · arXiv:2503.14734）— NVIDIA 开源双系统人形通用 VLA：Eagle-2 VLM（System 2）与流匹配 DiT（System 1）端到端联合训练，靠数据金字塔、隐动作与神经轨迹打通人手视频、仿真与真机。
- [Adaptive Door Control](https://gongshukai.github.io/Vis4Und/papers/adaptive-door-control/)（Force）— 无先验运动学模型下仅凭腕部 6 轴力传感器与曲率参数化柔顺打开未知旋转门、推拉门与抽屉并在线辨识转轴。

### 视觉基础模型与 3D 视觉（0 篇）


### Distributed System & AI Infra（4 篇）

- [RSI-Infra 迁移规律与纯 CPU 模拟](https://gongshukai.github.io/Vis4Und/papers/rba-transfer-law/)（训练与调度 / 推理系统 / Agentic Infra · Blog · ResearchBoost）— 单卡算子优化可跨规模迁移 70%–85% 收益；大模型通信与卸载瓶颈经原版框架纯 CPU 模拟盲测攻克，多卡真机加速 1.30×–2.88×。
- [Multi-LoRA RL Inference at Scale](https://gongshukai.github.io/Vis4Und/papers/multi-lora-rl-inference/)（推理系统 / 训练与调度 / 算子与硬件 · Blog · Base Labs）— 拆解多 LoRA RL 推理全栈瓶颈：访存 Roofline、MoE 外矩阵共享、陈旧 KV 优先驱逐与多卡 ADP+EP 槽位同步。
- [RSI-Infra Bench Preview](https://gongshukai.github.io/Vis4Und/papers/rba-rsi-infra-bench/)（Agentic Infra / 推理系统 / 训练与调度 · Blog · ResearchBoost）— 10h Hopper 真机评测 23 个模型优化 8 个真实训练仓库，从 176 份 Trace 拆解协同设计、想法与执行缺口及评测投机案例。
- [CUDA 护城河正在瓦解：NPU vs GPU 优化对比](https://gongshukai.github.io/Vis4Und/papers/rba-ascend-910c/)（算子与硬件 / Agentic Infra / 训练与调度 · Blog · ResearchBoost）— 在昇腾 910C 与 H200 真机对照 Agent 端到端优化与手写 Ascend C 算子（3DGS / Flash-QSA），验证 MFU/MBU 与 910C Skill 提效。

## 基础知识

### (1) 机器人学

- (i) [旋转与位姿表示](https://gongshukai.github.io/Vis4Und/pages/rotations/) — 旋转矩阵、欧拉角、轴角、四元数、6D 表示和齐次变换的定义、换算与插值。
- (ii) [机器人的运动空间](https://gongshukai.github.io/Vis4Und/pages/action-space/) — 关节空间与末端空间、绝对与增量动作、正运动学、雅可比与逆运动学。
- (iii) [相机模型与标定](https://gongshukai.github.io/Vis4Und/pages/camera/) — 针孔模型、内参畸变、外参坐标系、张正友标定、手眼标定与深度反投影。
- (iv) [π 系列 VLA](https://gongshukai.github.io/Vis4Und/pages/pi-series/) — flow matching 动作专家、FAST 动作 token、π0.5 分层推理与 π*0.6 优势条件化 RL。
- (v) [实时分块执行（RTC）](https://gongshukai.github.io/Vis4Und/pages/rtc/) — 推理延迟下的动作块衔接、冻结前缀软掩码引导与训练期前缀条件化。
- (vi) [仿真 RL 与行为克隆](https://gongshukai.github.io/Vis4Und/pages/sim-rl/) — 并行仿真 RL、域随机化、教师-学生蒸馏及其与行为克隆的差异与结合。

### (2) 视觉基础模型与 3D 视觉

- (i) [3D 表征](https://gongshukai.github.io/Vis4Und/pages/3d-representations/) — 深度图、点云、体素、网格、SDF、NeRF 与 3D 高斯的存储、转换与选型。
- (ii) [SLAM](https://gongshukai.github.io/Vis4Und/pages/slam/) — 机器人边走边定位边建图的核心直觉、图优化公式、系统对照与近年进展。
- (iii) [视觉基础模型](https://gongshukai.github.io/Vis4Und/pages/vision-foundation-models/) — ViT、DINO、CLIP/SigLIP、Grounding DINO、SAM 1–3 与 Depth Anything 原理与组合。
- (iv) [3D 基础模型](https://gongshukai.github.io/Vis4Und/pages/3d-foundation-models/) — 前馈式重建（DUSt3R、VGGT）、单目几何估计与 3D 物体和场景生成。

### (3) Agentic RL

- (i) [LLM 强化学习基础](https://gongshukai.github.io/Vis4Und/pages/llm-rl-basics/) — 从策略梯度到 PPO、GRPO 及变体：奖励如何转化为逐 token 梯度。
- (ii) [Coding Agent 的训练](https://gongshukai.github.io/Vis4Und/pages/coding-agent/) — 多轮工具调用轨迹、可执行测试奖励、SFT 冷启动与多轮强化学习。
- (iii) [Robot-Use Agent 的训练](https://gongshukai.github.io/Vis4Und/pages/robot-use-agent/) — 让推理模型直接操控机器人：PEAR、nanoAstra、EASG 与 RoboUniverse-10K 路线拆解。

### (4) 分布式训练

- (i) [训练的显存与算力账](https://gongshukai.github.io/Vis4Und/pages/gpu-memory-flops/) — GPU 存储层级、Roofline、FLOPs 与 MFU 核算，以及显存占用与重计算。
- (ii) [数值精度与混合精度](https://gongshukai.github.io/Vis4Und/pages/numerics/) — FP32 到 NVFP4 的位布局与范围、混合精度训练、块缩放与随机舍入。
- (iii) [集合通信](https://gongshukai.github.io/Vis4Und/pages/collectives/) — all-reduce、all-gather、reduce-scatter、all-to-all 通信量与 Ring/Tree 代价。
- (iv) [优化器：从 Adam 到 Muon](https://gongshukai.github.io/Vis4Und/pages/optimizers/) — 动量 SGD、AdamW 状态与调度，以及 Muon 的 Newton–Schulz 正交化更新。
- (v) [FlashAttention 系列](https://gongshukai.github.io/Vis4Und/pages/flash-attention/) — 显存读写瓶颈、online softmax 分块与 FlashAttention 1–4 核心改进。
- (vi) [并行策略](https://gongshukai.github.io/Vis4Und/pages/parallelism/) — DP/FSDP、TP/SP、PP、CP、EP 切分方式与多维并行配置估算。
<!-- catalog:end -->

## 构建与校验

```bash
python3 tools/build.py            # 生成首页、板块页、导航与 README，并检查断链
```

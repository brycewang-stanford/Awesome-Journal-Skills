# AAMAS Skills

面向 **AAMAS**（International Conference on Autonomous Agents and Multiagent Systems，自主智能体
与多智能体系统国际会议）论文的 12 个 agent skills。AAMAS 是国际自主智能体与多智能体系统基金会
（IFAAMAS）的旗舰会议。本包聚焦 AAMAS 投稿中对 **交互（interaction）** 研究最重要的环节：AAMAS
与 AI 会议之间的选会路由、OpenReview 投稿准备、8 页正文加不限页数参考文献的主赛道、double-blind
rebuttal、IFAAMAS 开放获取的 camera-ready、多智能体可复现性，以及 AAMAS 独特的赛道菜单
（main、AAAI、JAAMAS、Blue Sky Ideas、Demo、Competitions）。

官方依据核验日期：**2026-12-27**。已直接读取 AAMAS 2027 主赛道 Call for Papers、submission
instructions、作者 Q&A、Findings、审稿人与各赛道页面及 OpenReview group；AAMAS 2026 页面通过网页存档
快照读取。JAAMAS 期刊与 dblp `conf/atal` 索引上次核验为 2026-07-09。精确来源见
[`resources/official-source-map.md`](resources/official-source-map.md)，其中说明了每个页面的读取方式。

## AAMAS 有何不同

AAMAS 不是通用 AI 或机器学习会议：**智能体** 必须是研究对象。它的多数领域关注 **智能体之间的交互**：
博弈论推理、多智能体强化学习、机制设计与拍卖、协商与论辩、协调与团队合作、基于智能体的仿真、社会选择。
2027 年征稿也明确列入 **单智能体** 的学习、规划与调度、知识表示与推理。单智能体论文应如实写明，不要贴上
多智能体标签；只把智能体当作测试平台的通用 ML 方法则应投他处。本包把这种路由（AAMAS 与 AAAI / IJCAI / NeurIPS / ICML 的
取舍）作为一等决策来处理。

三个结构性事实贯穿全包，除注明外均按 2027 周期核验：

- **格式。** 主赛道论文正文至多 **8 页，外加不限页数的参考文献**；PDF 内的附录计入 8 页。2027 年
  **没有 extended abstract**：未入选 Proceedings 的论文自动进入归档的 **Findings of AAMAS 2027**
  考虑范围，除非作者在表单中选择退出。Blue Sky 论文至多 4 页，参考文献页另计。
- **评审。** AAMAS 采用 **double-blind**，在 `ifaamas.org` 命名空间下的 **OpenReview** 上运行，
  并对初步评审设有 **rebuttal** 窗口。每篇投稿须指定一位合格作者担任 **reciprocal reviewer**，或声明
  豁免。论文以 CC-BY 开放获取出版；2026 年录用论文的评审也曾公开。
- **赛道。** 除主赛道外，AAMAS 设有 **AAAI Fast Track**（承接 AAAI 主赛道未录用论文，附 AAAI 评审与回应）、
  **JAAMAS Track**（近期已发表 JAAMAS 期刊论文的口头报告）、**Blue Sky Ideas**、**Demo** 与
  **Competitions** 赛道，各自有独立的截止日期与规则。

## 赛道地图（AAMAS 2027，每周期需重新核验）

| 赛道 | 用途 | 格式信号 | 核验来源 |
| --- | --- | --- | --- |
| Main Technical Track | 原创智能体/多智能体研究 | 8 页 + 参考文献；Proceedings 或 Findings | CFP + submission instructions |
| AAAI Fast Track | 承接人类审稿人评分均不低于 5 的 AAAI 主赛道论文 | 单个 PDF：原稿、评审、AAMAS 格式修订稿（改动高亮）、≤2 页回应、相关性说明 | AAAI Track CFP |
| JAAMAS Track | 展示近期 JAAMAS 期刊论文 | 2026：2 页 extended abstract + 1 页参考文献；截至 2026-12-28 未见 2027 征稿 | JAAMAS Track CFP |
| Blue Sky Ideas | 前瞻性、设定议程的观点 | ≤4 页，参考文献页另计 | Blue Sky CFP |
| Demo Track | 现场/交互式智能体系统 | 固定版式 ≤4 页 + ≤5 分钟视频；非 double-blind | Demo CFP |
| Competitions Track | 基准与智能体竞赛 | 竞赛提案 | Competitions CFP |

## Skills

- `aamas-topic-selection`：判断项目是否 AAMAS 型（智能体是研究对象），还是更适合 AAAI、IJCAI、
  NeurIPS、ICML、EC 或 JAAMAS 等期刊。
- `aamas-submission`：核查 OpenReview 准备、8 页加参考限制、Findings 选项、reciprocal reviewer 义务、
  double-blind 匿名、supplement zip、赛道契合与 desk-reject 触发点。
- `aamas-author-response`：撰写聚焦、匿名的 rebuttal，回应初步评审，不放新结果、不泄露身份，也不
  依赖流程不允许的改稿上传。
- `aamas-camera-ready`：准备 IFAAMAS 开放获取的 camera-ready、去匿名、proceedings 元数据、注册
  与现场报告。
- `aamas-artifact-evaluation`：把多智能体代码、环境、对手/种群集合、随机种子与日志打包成匿名补充
  证据或录用后的公开发布。
- `aamas-reproducibility`：强化交互性主张的证据映射：证明、对手集合、种子、self-play 协议、算力，
  以及对策略性结果的不确定性。
- `aamas-supplementary`：组织证明、扩展的博弈定义、额外多智能体实验，以及在大小上限内的匿名
  artifact zip。
- `aamas-review-process`：理解 OpenReview 评审、rebuttal、area chair 讨论、可能公开的评审，以及博弈论
  /MARL/系统混合的审稿人群体。
- `aamas-writing-style`：修订出交互优先的首页、命名清晰的 solution concept、8 页压缩与
  double-blind 措辞。
- `aamas-related-work`：在 AAMAS、AAAI、IJCAI、NeurIPS、ICML、EC 的多智能体、博弈论与 RL 文献中
  定位，并处理并行与先前版本。
- `aamas-experiments`：审查 self-play、基于种群与博弈论实验、对手选择、均衡/regret 指标、种子、
  ablation 与主张到证据的对应。
- `aamas-workflow`：从选会到摘要、正文、supplement、rebuttal、决定、camera-ready 与报告做项目
  管理，兼顾各赛道截止日期。

## Resources

- [`resources/official-source-map.md`](resources/official-source-map.md)：核验过的事实锚点，含
  URL、访问日期、访问方式说明，以及 2027 官方页面未写明的事项清单。
- [`resources/external_tools.md`](resources/external_tools.md)：官方 IFAAMAS/AAMAS CFP、投稿、
  OpenReview、JAAMAS 与 proceedings 链接。
- [`resources/exemplars/library.md`](resources/exemplars/library.md)：五篇 dblp 核验的 AAMAS
  论文，覆盖 MARL、security games、negotiation 与多智能体学习，并附姊妹会议的排除清单。
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md)：
  一个虚构的 AAMAS 摘要/引言 before-to-after 改写。
- [`resources/code/README.md`](resources/code/README.md)：面向多智能体实验的共享 ML 会议可复现性
  工具适配。

## 使用方式

1. **先路由。** 用 `aamas-topic-selection` 确认智能体主张成立，并分清是多智能体还是单智能体，再用
   `aamas-writing-style` 把它放到首页。
2. **建证据。** 用 `aamas-experiments` 与 `aamas-reproducibility` 配合共享代码工具，让 self-play
   与博弈论结果站得住。
3. **干净投稿。** 对照当年 CFP 用 `aamas-submission` 与 `aamas-supplementary`，然后在 rebuttal
   窗口用 `aamas-review-process` 与 `aamas-author-response`。
4. **收尾。** 用 `aamas-camera-ready` 出 IFAAMAS 开放获取版本，用 `aamas-workflow` 盯住每个赛道
   截止日期。

## 核验事实锚点（核验于 2026-12-27）

以下为 AAMAS 2027 与 2026 周期的锚点，不是永久规则。每一条都在
[`resources/official-source-map.md`](resources/official-source-map.md) 中标注来源；涉及 deadline
前请重新核验。

- AAMAS 2027 为 **第 26 届**，**2027 年 5 月 3-7 日** 在 **越南河内** JW Marriott Hotel 举办。主赛道
  （AoE）：摘要 **2026 年 10 月 1 日**，论文 **2026 年 10 月 8 日**，rebuttal
  **2026 年 11 月 20-24 日**，通知 **2026 年 12 月 21 日**，camera-ready **2027 年 1 月 25 日**。
- AAMAS 2027 赛道截止：Blue Sky 论文 **2026 年 11 月 12 日**，AAAI Fast Track
  **2026 年 12 月 11 日**，Demonstrations **2026 年 12 月 27 日**。
- AAMAS 2026 为 **第 25 届**，于 **2026 年 5 月 25-29 日** 在 **塞浦路斯帕福斯**（Coral Beach
  Hotel & Resort）举办，由 IFAAMAS 组织。
- AAMAS 2026 主赛道时间线：摘要 **2025 年 10 月 1 日**，论文 **2025 年 10 月 8 日**，rebuttal
  **2025 年 11 月 21-25 日**，camera-ready **2026 年 2 月 18 日**（均为 AoE）。
- AAMAS 2026 赛道截止不同：**AAAI Track 为 2025 年 11 月 17 日**；**JAAMAS Track 为 2026 年 1 月 6 日**。
- 主赛道论文：两个周期均为 **正文至多 8 页加不限页数参考文献**；Blue Sky 至多 4 页，参考文献页另计。
  2026 年的 2 页 extended abstract 是录用结果而非投稿类型；2027 年由 Findings 取代。
- 评审为 **double-blind**，在 **OpenReview**（`ifaamas.org/AAMAS/2027/Conference`）上进行。
- 补充材料：单个 zip，**不超过 25 MB**（两个周期相同）。

## 何时 AAMAS 不是合适的归宿

`aamas-topic-selection` skill 编码的最常见改投：

- 只把智能体环境当作基准测试的 **通用 ML 方法** → NeurIPS 或 ICML。
- 与智能体没有特别关系的广义 **AI 推理、规划或知识表示** → AAAI 或 IJCAI。
- 以经济学为要点的 **市场设计、拍卖理论或均衡计算** → EC（Economics and Computation）。
- 需要 **期刊长度存档处理** 的工作 → JAAMAS 期刊（或其 AAMAS 报告赛道）。

用 frozen-agent 测试：若把其他智能体换成静态环境后结果仍然成立，则主张是单智能体的。AAMAS 2027 接收单智能体的
学习、规划与推理论文，因此可以在对应领域按单智能体论文投稿，也可以改投其他会议。

## 维护说明

- 涉及 deadline 的建议前，必须重新打开当年官方来源；AAMAS 每年轮换主办方，往届主办页面可能下线
  （用网页存档快照、IFAAMAS 与 OpenReview 交叉核对）。
- 截至 2026-12-27，AAMAS 2027 主赛道投稿已截止，且未找到 AAMAS 2028 征稿；2027 规则是最新公布的规则，
  不是 2028 规则。
- 页数限制、Findings 选项、rebuttal 机制、supplement 大小上限、赛道截止日期、proceedings
  模板、注册与报告义务都可能逐年变化。

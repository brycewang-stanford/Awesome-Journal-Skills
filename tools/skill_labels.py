"""What each skill of a full pack does, in a few words, for the website.

The skills' own descriptions tell an agent when to load them ("Use when ..."). A visitor wants
to know what is in the pack. The label is looked up by the skill's name without the pack's
prefix: ``qje-tables-figures`` is ``tables-figures``. A new kind of skill needs a line here.
"""

from __future__ import annotations

LABELS: dict[str, tuple[str, str]] = {}
for _line in """
abstract | 写摘要 | Write the abstract
abstract-english | 写英文摘要 | Write the English abstract
abstract-keywords | 摘要与关键词 | Abstract and keywords
accessibility-and-translation | 让非专业读者看懂 | Make it readable outside the field
ai-disclosure | AI 使用声明 | Disclose the use of AI
algorithm | 算法设计与分析 | Algorithm design and analysis
algorithm-computation | 算法与计算实验 | Algorithms and computational experiments
anonymity | 匿名检查 | Check anonymity
argument-and-intervention | 论点与学术介入 | Argument and intervention
argument-development | 展开论证 | Develop the argument
argument-structure | 论证结构 | Structure the argument
argument-synthesis | 综合论证 | Synthesize the argument
argumentation | 论证方式 | Argumentation
artifact-evaluation | 准备代码与数据评审 | Prepare the artifact for evaluation
author-response | 回复审稿意见 | Answer the reviewers
balance-and-objectivity | 立场平衡与客观 | Balance and objectivity
behavioral-om | 行为运营研究设计 | Behavioral operations studies
bibliometrics | 文献计量方法 | Bibliometric methods
boundary-conditions | 理论的边界条件 | Boundary conditions
camera-ready | 准备终稿 | Prepare the camera-ready version
china-context | 说清中国情境 | Explain the Chinese context
citation | 引用格式 | Citation format
citation-and-style | 引用与体例 | Citations and house style
classification-system | 分类号选择 | Choose classification codes
comprehensiveness-and-balance | 综述是否全面平衡 | Coverage and balance of the review
concept-building | 概念建构 | Build the concept
conceptual-analysis-and-method | 概念分析与方法 | Conceptual analysis and method
conceptual-exhibits | 概念图表 | Conceptual figures and tables
conceptual-framework | 概念框架 | Conceptual framework
conservation-relevance-and-implications | 保护意义与启示 | Relevance for conservation
contribution-framing | 提炼贡献 | Frame the contribution
corpus | 语料建设与使用 | Build and use a corpus
cover-letter | 写投稿信 | Write the cover letter
critical-intervention | 批评性介入 | Critical intervention
data | 数据说明 | Describe the data
data-analysis | 数据分析 | Analyze the data
data-and-model-evaluation | 数据与模型评估 | Evaluate data and models
data-and-reproducibility | 数据与可复现性 | Data and reproducibility
data-and-transparency | 数据与透明度 | Data and transparency
data-provenance | 数据来源核对 | Trace the data sources
data-sample | 样本与数据 | Sample and data
data-sources | 数据来源 | Data sources
derivation-and-properties | 推导与统计性质 | Derivations and properties
did-identification | 双重差分识别 | Difference-in-differences identification
discussion-contribution | 讨论与贡献 | Discussion and contribution
display | 图表呈现 | Figures and tables
econometric-methods | 计量方法 | Econometric methods
editor-strategy | 编辑初筛与沟通 | Get past the editor
empirical-design | 实证设计 | Empirical design
empirical-illustration | 实证举例 | Empirical illustration
empirical-validation | 实证验证 | Empirical validation
ethics | 研究伦理 | Research ethics
ethics-registration | 伦理审批与注册 | Ethics approval and registration
evidence | 证据是否充分 | Test the evidence
evidence-and-objects | 证据与作品 | Evidence and objects
evidence-and-sources | 证据与史料 | Evidence and sources
evidence-standards | 证据标准 | Evidence standards
evidence-without-equations | 不用公式讲清证据 | Present evidence without equations
exhibits-for-general-readers | 面向一般读者的图表 | Exhibits for general readers
experiment | 实验设计 | Design the experiment
experimental-design | 实验设计 | Design the experiments
experiments | 设计实验 | Design the experiments
figures | 图件制作 | Figures
figures-and-tables | 图表规范 | Figures and tables
figures-tables | 图表规范 | Figures and tables
fit | 判断是否适合本刊 | Check the fit
fit-positioning | 判断是否适合并定位 | Check the fit and position the paper
footnotes-and-cite-check | 脚注与引文核对 | Footnotes and cite-checking
forecast-validation | 预测检验 | Validate forecasts
forecasting | 预测方法 | Forecasting
framing | 确定叙事角度 | Frame the paper
heterogeneity | 异质性分析 | Heterogeneity analysis
highlights | 写研究亮点 | Write the highlights
historiography-positioning | 史学史定位 | Place it in the historiography
hypothesis-development | 提出假设 | Develop the hypotheses
identification | 检查识别策略 | Stress-test the identification
identification-strategy | 检查识别策略 | Stress-test the identification
images-and-permissions | 图像与版权许可 | Images and permissions
impact-and-implications | 影响与启示 | Impact and implications
implications | 研究启示 | Implications
inclusion-and-coding | 文献纳入与编码 | Inclusion criteria and coding
inference | 统计推断 | Statistical inference
institutional-background | 制度背景 | Institutional background
institutional-standards | 准则与制度背景 | Standards and regulatory background
intelligence-service | 情报服务研究 | Intelligence services
internet-appendix | 在线附录 | Internet appendix
interpretation-and-method | 解释与方法 | Interpretation and method
introduction | 写引言 | Write the introduction
io-cge | 投入产出与 CGE 模型 | Input-output and CGE models
knowledge-organization | 知识组织 | Knowledge organization
length-management | 控制篇幅 | Manage the length
literature-dialogue | 与文献对话 | Engage the literature
literature-positioning | 文献定位 | Position it in the literature
literature-review | 文献综述 | Literature review
literature-search-strategy | 文献检索策略 | Literature search strategy
literature-synthesis | 综合文献 | Synthesize the literature
managerial-insights | 管理启示 | Managerial insights
measurement | 测量 | Measurement
mechanism | 机制分析 | Mechanism analysis
mechanism-heterogeneity | 机制与异质性 | Mechanisms and heterogeneity
mechanism-social-process | 机制与社会过程 | Mechanisms and social processes
meta-analysis-methods | 元分析方法 | Meta-analysis methods
method-contribution | 方法贡献 | Methodological contribution
methods | 检查研究方法 | Check the methods
model-building | 建立模型 | Build the model
model-formulation | 模型表述 | Formulate the model
moderators-and-bias | 调节变量与发表偏倚 | Moderators and publication bias
modern-did | 新型双重差分估计 | Modern difference-in-differences
narrative-arc | 叙事主线 | Narrative arc
notation-style | 符号与体例 | Notation and style
numerical-experiments | 数值实验 | Numerical experiments
objections-and-replies | 异议与回应 | Objections and replies
open-science-and-transparency | 开放科学与透明度 | Open science and transparency
openaccess | 开放获取 | Open access
organizing-framework | 组织框架 | Organizing framework
peer-review-revision | 同行评审与修改 | Peer review and revision
placement-strategy | 投稿策略 | Placement strategy
policy-implication | 政策含义 | Policy implications
policy-relevance-and-implications | 政策相关性与启示 | Policy relevance and implications
preemption-check | 查是否已有人写过 | Check for preemption
problem-formulation | 提出问题 | Formulate the problem
problematic | 问题意识 | The research problem
proofs | 证明 | Proofs
proposal-and-commissioning | 选题提案与约稿 | Proposal and commissioning
proposal-and-symposium | 提案与专题组稿 | Proposals and symposia
proposal-framing | 撰写提案 | Frame the proposal
qualitative | 质性研究 | Qualitative research
qualitative-case | 质性与案例研究 | Qualitative and case studies
quantitative | 定量研究 | Quantitative research
rebuttal | 回复审稿意见 | Answer the referees
referee-strategy | 预判审稿人 | Anticipate the referees
references | 参考文献 | References
related-work | 相关工作 | Related work
replication | 复现材料 | Replication
replication-and-data-policy | 复现材料与数据政策 | Replication and data policy
replication-and-verification | 复现与核验 | Replication and verification
replication-package | 准备复现包 | Build the replication package
reporting | 结果报告 | Report the results
reporting-and-data-policy | 报告规范与数据政策 | Reporting and data policy
reporting-and-reproducibility | 报告规范与可复现性 | Reporting and reproducibility
reporting-standards | 报告规范 | Reporting standards
reproducibility | 可复现性 | Reproducibility
reproducibility-and-data-policy | 可复现性与数据政策 | Reproducibility and data policy
research-design | 研究设计 | Research design
research-in-context | 写“研究背景”专栏 | Write the Research in Context panel
results-framing | 呈现结果 | Frame the results
retrieval | 信息检索 | Information retrieval
review-process | 了解审稿流程 | Understand the review process
review-synthesis | 设计综述文章 | Plan a review article
reviewer-lens | 用审稿人的眼光自查 | Read it as a reviewer
revision | 修改稿件 | Revise the paper
revision-and-editing | 修改与编辑 | Revise and edit
revision-and-rebuttal | 修改与回复审稿 | Revise and answer the referees
revision-and-response | 修改与回复审稿 | Revise and answer the referees
robustness | 稳健性检验 | Robustness checks
robustness-reproducibility | 稳健性与可复现性 | Robustness and reproducibility
scholarly-positioning | 学术定位 | Scholarly positioning
scope-fit | 判断是否在收稿范围内 | Check the scope
sensitivity | 敏感性分析 | Sensitivity analysis
significance | 写研究意义声明 | Write the significance statement
simulation | 仿真研究 | Simulation
simulation-audit | 仿真核查 | Audit the simulations
simulation-studies | 模拟研究 | Simulation studies
software-and-reproducibility | 软件与可复现性 | Software and reproducibility
solution-algorithm | 求解算法 | Solution algorithm
sources-and-archives | 史料与档案 | Sources and archives
sources-and-bluebook | 资料来源与 Bluebook 引注 | Sources and Bluebook citation
sources-and-evidence | 史料与证据 | Sources and evidence
star-methods | 撰写 STAR Methods | Write the STAR Methods
statistics | 统计方法与报告 | Statistics
structure-and-exposition | 结构与行文 | Structure and exposition
structured-abstract | 写结构式摘要 | Write the structured abstract
student-editor-review | 学生编辑审稿 | Student-editor review
study-design | 研究设计 | Study design
style | 写作体例 | House style
submission | 投稿前检查 | Final check before submission
summary | 写摘要 | Write the summary
supplementary | 补充材料 | Supplementary material
survey | 问卷调查 | Surveys
survey-design-and-measurement | 问卷设计与测量 | Survey design and measurement
survey-sem | 问卷与结构方程模型 | Surveys and structural equation models
system-modeling | 系统建模 | System modeling
systems-framing-and-modeling | 系统视角与建模 | Systems framing and modeling
tables-figures | 图表规范 | Tables and figures
textual-evidence-and-close-reading | 文本证据与细读 | Textual evidence and close reading
theory-analysis | 理论分析 | Theoretical analysis
theory-and-conceptual-framework | 理论与概念框架 | Theory and conceptual framework
theory-and-framework | 理论与框架 | Theory and framework
theory-and-hypotheses | 理论与假设 | Theory and hypotheses
theory-and-method | 理论与方法 | Theory and method
theory-audit | 理论推导核查 | Audit the theory
theory-building | 构建理论 | Build the theory
theory-construction | 构建理论 | Construct the theory
theory-contribution | 理论贡献 | Theoretical contribution
theory-development | 发展理论 | Develop the theory
theory-dialogue | 理论对话 | Engage the theory
theory-gap | 找到理论缺口 | Find the theoretical gap
theory-hypotheses | 理论与假设 | Theory and hypotheses
theory-integration | 整合理论 | Integrate the theory
theory-model | 理论模型 | Theoretical model
thesis-and-argument | 论点与论证 | Thesis and argument
thesis-and-contribution | 论点与贡献 | Thesis and contribution
topic-international | 国际问题选题 | Choose an international topic
topic-problematic | 选题与问题意识 | Topic and research problem
topic-selection | 判断选题 | Judge the topic
track | 选择投稿类别 | Choose the track
transmission-channel | 传导渠道 | Transmission channels
transparency-and-data | 透明度与数据 | Transparency and data
transparency-and-data-policy | 透明度与数据政策 | Transparency and data policy
transparency-and-reproducibility | 透明度与可复现性 | Transparency and reproducibility
user-studies | 用户研究 | User studies
validation | 验证 | Validation
visual-analysis | 图像分析 | Visual analysis
workflow | 判断下一步该用哪个 skill | Decide which skill to use next
writing | 写作 | Writing
writing-style | 写作风格 | Writing style
writing-style-and-citation | 写作风格与引用 | Writing style and citations
writing-tables-figures | 写作与图表 | Writing, tables and figures
""".strip().splitlines():
    _name, _zh, _en = (part.strip() for part in _line.split("|"))
    LABELS[_name] = (_zh, _en)

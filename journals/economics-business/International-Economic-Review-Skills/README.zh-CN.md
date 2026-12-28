# International Economic Review Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="International Economic Review Skills 封面"></p>

[English](README.md) | 简体中文

这里的 12 个技能（agent skills）用来准备投给 **International Economic Review（IER）** 的稿子。IER 1960 年创刊，由宾夕法尼亚大学经济系和大阪大学社会经济研究所（ISER）共同拥有，与 Wiley 合作出版。刊名里的 International 指的是这两家合办，不是说题目必须跨国。它是综合性期刊，理论、计量方法、结构宏观和应用微观都发，偏重理论和结构模型；结论要对、要能推广，题目轰动与否在其次。

**官方依据核验日期：2026-06，2026-12-27 复核**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 IER 单独准备

| 方面 | 具体情况 |
|------|----------|
| 选题 | 把具体的数据、国家和制度拿掉，还剩下一个别的领域也用得上的结论。只有一个小圈子关心的结果，投专业期刊更合适 |
| 理论文章 | 说清楚哪条假设在起作用，放松它会怎样；存在性和唯一性要证明，不能一句“标准条件下”带过；比较静态最好有解析符号 |
| 结构与数量宏观 | 每个参数由数据的哪个特征识别；没有拿来拟合的矩，模型是否也对得上；反事实里参数为什么不随政策变。常被批评的一条是“名为估计，实为校准” |
| 计量方法 | 和现有估计量正面比较，既有渐近性质，也有有限样本表现 |
| 应用微观 | 识别要过硬，处理时点错开的 DID 不能只用双向固定效应；还要讲出一般的机制，不能只回答一地一策的问题 |
| 常见的退稿 | 识别干净但只有局部意义；用新记号重推已知结论；主要数字全靠一个没有交代的校准弹性；把“政策上很重要”当成主要理由 |
| 审稿方式 | 单盲，审稿人知道作者是谁（据 Wiley 的 Author Compliance Tool） |
| 费用 | 投稿费 US$150，经日本办事处交则为 ¥15,000，投稿后支付，到账之前不送审。开放获取另算，自愿选择，USD 3,750 / GBP 2,450 / EUR 3,160 |
| 篇幅与格式 | 整篇最多 50 页，双倍行距；摘要最多 100 词；附录放在参考文献前面，致谢写在脚注 1。在 Editorial Express 上传 PDF |
| 数据与代码 | 采用 AER 的数据可得性政策。首次投稿就要勾选同意，录用后把数据和程序存进公开存储库才能发表；数据不能公开的，投稿时向主编说明，等到录用再说就晚了。实验论文投稿时附上完整的实验说明 |

上表的审稿、篇幅、数据和费用出自期刊和 Wiley 的官方页面，从“选题”到“常见的退稿”这几行主要是本包的归纳。下面与邻近期刊的比较，也是本包的判断：

| 期刊 | IER 的不同 |
|------|------------|
| QJE、JPE、REStud 等综合性顶刊 | 顶刊还要求题目本身足够重要；IER 更看重结论严谨、能推广，不要求轰动 |
| Econometrica、Quantitative Economics | 两本都是计量经济学会的期刊，方法优先；文章的全部价值就是一个定理或估计量时，更适合那边。投 IER 要让人看到更广的用处 |
| The Economic Journal、European Economic Review | IER 更偏理论和结构模型，对形式推导要求更严 |
| 国际贸易、计量等专业期刊 | IER 要求结论走得出本领域，至少有两类读者会关心 |

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/International-Economic-Review-Skills
/plugin install ier-skills
```

手动使用：先打开 [`skills/ier-workflow/SKILL.md`](skills/ier-workflow/SKILL.md)。

## 默认工作流

```text
ier-workflow → ier-topic-selection → ier-literature-positioning → ier-theory-model → ier-identification → ier-robustness → ier-tables-figures → ier-writing-style → ier-replication-package → ier-referee-strategy → ier-submission → ier-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`ier-workflow`](skills/ier-workflow/SKILL.md) | 判断稿子现在卡在哪一步，告诉你接下来用哪个技能 |
| 2 | [`ier-topic-selection`](skills/ier-topic-selection/SKILL.md) | 检验结论离开具体数据和国家后还成不成立，确定按理论、结构、方法还是应用来写 |
| 3 | [`ier-literature-positioning`](skills/ier-literature-positioning/SKILL.md) | 写明前沿文献做不到什么、你做到了什么，并与顶刊、Econometrica 和专业期刊分开 |
| 4 | [`ier-identification`](skills/ier-identification/SKILL.md) | 说清楚数据的哪个特征识别了哪个参数，或检查 DID、工具变量、断点回归是否站得住 |
| 5 | [`ier-theory-model`](skills/ier-theory-model/SKILL.md) | 找出真正起作用的假设，逐条放松试验，把存在性、唯一性和比较静态做扎实 |
| 6 | [`ier-robustness`](skills/ier-robustness/SKILL.md) | 按“什么会推翻结论”安排检验，主要数字随参数变化时给出范围 |
| 7 | [`ier-tables-figures`](skills/ier-tables-figures/SKILL.md) | 让每张图表只回答一个问题；结构参数表要同时列出识别它的矩和标准误 |
| 8 | [`ier-writing-style`](skills/ier-writing-style/SKILL.md) | 改引言和 100 词摘要，前两页就给出结论及其成立条件，别的领域的读者也能看懂 |
| 9 | [`ier-replication-package`](skills/ier-replication-package/SKILL.md) | 按 AER 数据政策准备数据、代码和说明文件，并写好自成一体的证明附录 |
| 10 | [`ier-referee-strategy`](skills/ier-referee-strategy/SKILL.md) | 投稿前找出最可能让文章被拒的那条意见，先在正文里答掉 |
| 11 | [`ier-submission`](skills/ier-submission/SKILL.md) | 投稿前检查：50 页上限、100 词摘要、US$150 投稿费、受限数据申报、Editorial Express |
| 12 | [`ier-rebuttal`](skills/ier-rebuttal/SKILL.md) | 把审稿意见按“对不对”和“能不能推广”分轻重，拟定修改方案和回复信 |

## 资源

- [`resources/README.md`](resources/README.md)：资源目录，说明各文件的用途
- [`resources/official-source-map.md`](resources/official-source-map.md)：查过的官方页面、核验日期、确认的规则，以及仍未确认的事项
- [`resources/external_tools.md`](resources/external_tools.md)：准备稿件时用得上的工具和方法提示
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md)：一段引言改写前后的对照（例子是虚构的）
- [`resources/exemplars/library.md`](resources/exemplars/library.md)：五篇已核对题录的 IER 论文，按主题排列，引用前请自己读原文
- [`resources/code/`](resources/code/)：双重差分、工具变量、断点回归、DML 等 Stata 和 Python 代码模板，适合应用微观稿件；理论和结构模型一般用不上

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。

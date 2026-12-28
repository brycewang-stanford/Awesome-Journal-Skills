# 资源导航

| 先要判断什么 | 查阅 |
| --- | --- |
| 哪些是本刊的正式要求？ | [官方依据与预检字段](official-source-map.md)：稿约、模板、版权文本及其适用阶段 |
| 刊内有哪些可比较的研究任务？ | [四期的九条公开题录](exemplars/library.md)：附针对新稿的反查问题 |
| 未判文档会不会改变检索结论？ | [两条查询的完整演算](worked-examples/retrieval.md) · [本地代码与输入规范](code/README.md) |
| 投稿文件怎么逐项核查？ | [合成投稿包检查](worked-examples/submission.md)：术语、图件、作者与文献 |

## 分析工具的边界

This pack does not vendor a generic econometrics code kit. Its concrete task is a paired retrieval comparison with partially judged documents. The [dependency-free implementation and tests](code/README.md) calculate exact attainable bounds under the stated assumptions. They do not fit a causal model or estimate uncertainty from sampling.

如需另做用户实验的配对推断、分层抽样或其他统计分析，先核实数据授权、研究设计与独立单位，再参考[共享执行约定](shared/empirical-methods/execution-with-mcp.md)。小工具可直接在本机运行，不需要外接服务。对限制传播的数据库、个人日志和未公开稿件，使用授权环境及最少必要字段，示范时优先使用合成材料。

# Paired precision bounds | 两套检索结果的精确率差值范围

Run from this pack's root, with Python 3.9+ and no third-party packages:

```bash
python3 resources/code/precision_bounds.py resources/code/paired.json
python3 resources/code/test_precision_bounds.py
```

[paired.json](paired.json) is fictional. No network call is made and no file is written by the tool. Pass only authorized, pseudonymous identifiers. The program prints document IDs for possible adjudication, so do not publish its output without checking those identifiers.

- `k`: positive integer, common cutoff for both runs. Every query must supply at least that many ranked IDs per run; the top k must contain distinct nonempty strings. Extra positions are ignored.
- `queries`: nonempty list. Each entry has a unique string `query_id`, ordered `baseline` and `candidate` ID arrays, and a `qrels` object of binary integer judgments keyed by document ID. Omit unjudged documents from `qrels` rather than filling them with zeros.
- `delta`: smallest and largest possible **candidate minus baseline** precision at k. `macro_delta` weights each query equally. These bounds are not a sampling interval, a ranking-sensitive metric or an estimate of recall. They assume fixed observed judgments and one consistent binary label per query-document pair. They do not detect train/test leakage or ascertain the quality of a relevance judgment.

**判断依据。** 只出现在新系统前 k 名的已判相关数，减去只出现在旧系统前 k 名的已判相关数，得到净增加量 D。若各自独有的未判数为 U新、U旧，则最小差值为 (D − U旧)/k，最大差值为 (D + U新)/k。两边共有的未判项在同一查询下标签相同，精确率差值中抵消。未判项仍会影响各自的绝对精确率。

[合成示例](../worked-examples/retrieval.md)中两条查询的平均差值为 **[−0.25, 0]**。优先补判 `judge_for_delta` 中的项，能缩小差值的不确定性；`unjudged_shared` 中的项只影响各自的绝对值。这份清单不包含池外未召回记录，不能据此断言检索完整。

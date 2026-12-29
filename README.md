# HSRank

**Measure retrieval.** Check the order and coverage of retrieved IDs.

```python
import hsrank

scores = hsrank.score(['travel', 'leave'], ['leave'], k=2)
```

Hit rate, precision, recall and reciprocal rank. No generated answer or model key required.

[PyPI](https://pypi.org/project/hsrank/) · [Source](https://github.com/harshasuraweera/hsrank) · [Builds](https://github.com/harshasuraweera/hsrank/actions/workflows/ci.yml)

Python 3.11+, standard library only.

```sh
python -m pip install hsrank
```

```python
from hsrank import score

result = score(["travel", "policy"], relevant=["policy"], k=2)
print(result.recall, result.mrr)  # 1.0 0.5
```

## Choosing a cutoff

Run `python examples/compare.py` from a checkout. On three fictional queries the second position recovers one missed source. The extra slots also include irrelevant results.

| Cutoff | Hit rate | Precision | Recall | MRR |
| --- | ---: | ---: | ---: | ---: |
| 1 | 33.3% | 33.3% | 33.3% | 0.333 |
| 2 | 66.7% | 33.3% | 66.7% | 0.500 |

```python
from hsrank import evaluate

retrieved = {"leave": ["travel", "policy"], "pay": ["payroll"]}
relevant = {"leave": ["policy"], "pay": ["payroll"]}
print(evaluate(retrieved, relevant, k=2))
```

## Reading the scores

Each query has equal weight. At cutoff k, count each relevant ID once. Duplicates occupy a slot and short lists leave empty slots.

| Metric | Per-query calculation |
| --- | --- |
| Hit rate | 1 if any relevant ID was found, otherwise 0 |
| Precision | Unique relevant IDs found divided by k |
| Recall | Unique relevant IDs found divided by all relevant IDs |
| MRR | Reciprocal rank of the first relevant ID, or 0 for a miss |

Supply at least one relevant ID per query. Queries missing from results score zero. Results without labels raise an error. Evaluate questions without a known source separately as abstention tests. Use stable IDs at the same granularity on both sides. For multiple chunks from the same document, use chunk IDs if the target is a passage.

For generated answers, see [HSEval](https://github.com/harshasuraweera/hseval). HSRank evaluates retrieval only.

## Run locally

```sh
git clone https://github.com/harshasuraweera/hsrank.git
cd hsrank
python -m pip install '.[test]'
python examples/compare.py
python -m pytest -q
```

## Releases

Update the version in `pyproject.toml` and merge it into `main`. Push a matching tag from that commit, for example `git tag v0.1.1 && git push origin v0.1.1`. The CI workflow runs the tests, builds and checks the wheel and source distribution, then publishes both to PyPI using Trusted Publishing. Branch pushes and pull requests run checks only.

## Which package do I need?

| Task | Package | Use it to |
| --- | --- | --- |
| Split documents | [`hschunk`](https://pypi.org/project/hschunk/) | Turn a file into text chunks for indexing |
| Ask a document | [`hsrag`](https://pypi.org/project/hsrag/) | Get an answer, quote and retrieved chunks |
| Draft test cases | [`hsgolden`](https://pypi.org/project/hsgolden/) | Prepare questions and reference answers for review |
| Measure retrieval | [`hsrank`](https://pypi.org/project/hsrank/) | Check the order and coverage of retrieved IDs |
| Check an answer | [`hseval`](https://pypi.org/project/hseval/) | Verify a response inside your Python code |
| Run a test suite | [`hsllmtest`](https://pypi.org/project/hsllmtest/) | Connect a system, run cases and inspect failures |

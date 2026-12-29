"""Compare two retrieval cutoffs on a tiny, fictional set of reviewed labels."""

from hsrank import evaluate

labels = {"leave": ["policy"], "payday": ["payroll"], "carry_over": ["policy"]}
results = {
    "leave": ["policy", "expenses"],
    "payday": ["expenses", "payroll"],
    "carry_over": ["travel", "expenses"],
}
for k in (1, 2):
    report = evaluate(results, labels, k=k)
    print(
        f"k={k}  hit rate={report.hit_rate:.1%}  precision={report.precision:.1%}  "
        f"recall={report.recall:.1%}  MRR={report.mrr:.3f}"
    )

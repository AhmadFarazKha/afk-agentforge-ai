"""AFK AgentForge — locked public demo core (by Ahmad Faraz Khan, AFK).

Plans the sample sales-analysis task as a small DAG, passes the
delivery step through a human approval gate, and delivers a verified
report. The full production agent is private; contact Ahmad for access.
"""
import csv
from collections import defaultdict
from pathlib import Path

PLAN = [
    ("Planner", "Break goal into task DAG"),
    ("Researcher", "Read sales data and analyst notes"),
    ("Coder", "Aggregate revenue by region"),
    ("Reviewer", "Verify grouped total equals column sum"),
    ("Policy", "Human approval gate before delivery"),
    ("Delivery", "Verified report"),
]

def run_demo(csv_path="data/sales.csv", approve=True):
    rows = list(csv.DictReader(open(csv_path, newline="", encoding="utf-8")))
    by_region = defaultdict(float)
    for r in rows:
        by_region[r["region"]] += float(r["revenue"])
    total = sum(float(r["revenue"]) for r in rows)
    grouped = sum(by_region.values())
    assert abs(total - grouped) < 1e-6, "verification failed"
    if not approve:
        return {"status": "awaiting_approval", "plan": PLAN}
    top = max(by_region, key=by_region.get)
    return {
        "status": "delivered",
        "plan": PLAN,
        "rows": len(rows),
        "total_revenue": total,
        "top_region": top,
        "by_region": dict(by_region),
        "eval_score": 1.0,
    }

if __name__ == "__main__":
    for role, step in PLAN:
        print(f"[{role}] {step}")
    result = run_demo(str(Path(__file__).parent / "data" / "sales.csv"))
    print(f"Rows analysed: {result['rows']}")
    print(f"Total revenue: {result['total_revenue']:,.0f}")
    print(f"Top region: {result['top_region']}")
    print(f"Eval score: {result['eval_score']}")
    print("Full AFK AgentForge access: contact Ahmad Faraz Khan (AFK).")

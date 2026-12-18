import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from demo import run_demo

DATA = str(Path(__file__).parent.parent / "data" / "sales.csv")

def test_demo_delivers_verified_report():
    r = run_demo(DATA)
    assert r["status"] == "delivered"
    assert r["rows"] == 16
    assert r["total_revenue"] == 2134000
    assert r["top_region"] == "Punjab"
    assert r["eval_score"] == 1.0

def test_approval_gate_blocks_delivery():
    r = run_demo(DATA, approve=False)
    assert r["status"] == "awaiting_approval"

"""Regenerate the paper's tables and figures from results/tables into results/paper_assets/."""
import subprocess, sys, pathlib
r = pathlib.Path(__file__).parent; out = r / "results" / "paper_assets"; out.mkdir(parents=True, exist_ok=True)
for s in ("make_paper_tables.py", "make_paper_figures.py"):
    subprocess.check_call([sys.executable, str(r / "scripts" / s), "--out", str(out)])

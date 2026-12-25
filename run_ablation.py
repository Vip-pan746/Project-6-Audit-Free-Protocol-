"""Full headless re-run of the pipeline (FAST profile; PAIRS_PROFILE=FULL for the full profile), then compare with results/tables."""
import subprocess, sys, pathlib
r = pathlib.Path(__file__).parent
subprocess.check_call(["sh", str(r / "scripts" / "run_pipeline.sh")])
subprocess.check_call([sys.executable, str(r / "scripts" / "compare_rerun.py"), str(r / "rerun" / "tables")])

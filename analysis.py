"""Check every number quoted in the paper against results/tables (exit 0 = all pass)."""
import runpy, pathlib
runpy.run_path(str(pathlib.Path(__file__).parent / "scripts" / "verify_numbers.py"), run_name="__main__")

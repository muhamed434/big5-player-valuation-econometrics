"""Run the full pipeline: notebooks 01 -> 02 -> 03 (results go to reports/)."""
import subprocess
import sys
from pathlib import Path

NB_DIR = Path(__file__).resolve().parent / "notebooks"
NOTEBOOKS = ["01_data_cleaning.ipynb", "02_models.ipynb", "03_benchmarks_figures.ipynb"]

for nb in NOTEBOOKS:
    print(f"=== Running {nb} ===", flush=True)
    subprocess.run(
        [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace",
         "--ExecutePreprocessor.timeout=1200", nb],
        cwd=NB_DIR, check=True,
    )
print("Done. Tables: reports/tables/, figures: reports/figures/")

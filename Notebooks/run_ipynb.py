"""Sequential notebook runner for the reproducible computational pipeline.

Executes all eight project notebooks in dependency order (`NOTEBOOK_ORDER`)
using `nbconvert`'s `ExecutePreprocessor`, sets the working directory to
`Notebooks/` so relative paths (`../data`, `../figures`) resolve consistently,
and writes the executed outputs back into each notebook file. Exits with status
code 0 if every notebook completes without error, and 1 otherwise.
"""

import asyncio
from datetime import datetime
import os
import sys
import traceback

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

NOTEBOOK_ORDER = [
    "procesamiento_inicial.ipynb",
    "ner.ipynb",
    "tf-idf.ipynb",
    "topic-modeling-1.ipynb",
    "topic-modeling-2.ipynb",
    "topic-modeling-3.ipynb",
    "topic-modeling-4.ipynb",
    "time-analysis.ipynb",
]

NOTEBOOK_DIR = os.path.dirname(os.path.abspath(__file__))

TIMEOUT = 900


def run_notebook(path):
    """Execute a single notebook in place and return any raised exception."""
    print(f"\n=== Running notebook: {path} ===")
    with open(path, encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)
    ep = ExecutePreprocessor(timeout=TIMEOUT, kernel_name="python3")
    try:
        ep.preprocess(nb, {"metadata": {"path": os.path.dirname(path) or "."}})
        print(f"[OK] Successfully executed: {path}")
        with open(path, "w", encoding="utf-8") as f:
            nbformat.write(nb, f)
        return None
    except Exception as exc:
        print(f"\n[ERROR] Execution failed in: {path}")
        print("-" * 80)
        traceback.print_exc()
        print("-" * 80)
        return exc


def main():
    """Run all configured notebooks sequentially and exit 0 on full success."""
    errors = []
    start_time = datetime.now()
    print(f"Started execution at {start_time:%Y-%m-%d %H:%M:%S}\n")

    for nb_name in NOTEBOOK_ORDER:
        nb_path = os.path.join(NOTEBOOK_DIR, nb_name)
        if not os.path.exists(nb_path):
            print(f"[WARN] Notebook not found: {nb_path}")
            errors.append((nb_name, FileNotFoundError("Notebook not found")))
            continue
        error = run_notebook(nb_path)
        if error:
            errors.append((nb_name, error))
            print(f"[ERROR] Stopping execution due to error in: {nb_name}")
            break

    end_time = datetime.now()
    print(f"\nFinished execution at {end_time:%Y-%m-%d %H:%M:%S}")
    print(f"Total duration: {end_time - start_time}")

    if errors:
        print("\nSummary of errors:")
        for nb_name, err in errors:
            print(f" - {nb_name}: {type(err).__name__}: {err}")
        sys.exit(1)

    print("\n[OK] All notebooks executed successfully.")


if __name__ == "__main__":
    main()

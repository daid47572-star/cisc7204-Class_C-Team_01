"""Execute the submitted notebooks in order while preserving their Markdown."""
import argparse
import os
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--use-saved-models", action="store_true")
    args = parser.parse_args()
    if args.use_saved_models:
        os.environ["CISC7204_USE_SAVED_MODELS"] = "1"
    else:
        os.environ.pop("CISC7204_USE_SAVED_MODELS", None)

    for path in sorted((ROOT / "notebooks").glob("0*.ipynb")):
        notebook = nbformat.read(path, as_version=4)
        NotebookClient(
            notebook, timeout=1800, kernel_name="python3",
            resources={"metadata": {"path": str(ROOT)}},
        ).execute()
        nbformat.validate(notebook)
        nbformat.write(notebook, path)
        print(f"Executed {path.name}", flush=True)


if __name__ == "__main__":
    main()

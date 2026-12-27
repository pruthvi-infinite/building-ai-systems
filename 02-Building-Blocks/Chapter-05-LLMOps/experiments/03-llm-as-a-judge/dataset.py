from pathlib import Path
import runpy

script = (
    Path(__file__).resolve().parents[1]
    / "02-prompt-injection-evaluation"
    / "dataset.py"
)
runpy.run_path(str(script), run_name="__main__")

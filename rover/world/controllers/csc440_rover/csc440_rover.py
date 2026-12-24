"""Bridge Webots' required project layout to the editable course controller."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[3] / "controller" / "rover.py"), run_name="__main__")

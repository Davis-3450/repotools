import subprocess
from pathlib import Path

from app.constants import tool


def tools_exists(path: Path, tool: tool) -> bool:
    try:
        subprocess.run([tool.value], check=True, capture_output=True)
        return True
    except subprocess.CalledProcessError:
        return False

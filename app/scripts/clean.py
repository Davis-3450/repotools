import shutil
from pathlib import Path


class Cleaner:
    def __init__(self, targets: list[Path]):
        self.targets: list[Path] = targets

    def clean(self):
        for target in self.targets:
            if not target.exists():
                continue

            if target.is_dir():
                shutil.rmtree(target)

            if target.is_file():
                target.unlink()

from pathlib import Path

from app.constants import Language, Tool, target
from app.utils.checks import tools_exists
from app.utils.exceptions import LanguageNotFound


class Environment:
    def __init__(self, path: Path):
        self.path = path

        self.uv = tools_exists(Tool.UV)
        self.cargo = tools_exists(Tool.CARGO)
        self.bun = tools_exists(Tool.BUN)
        self.git = tools_exists(Tool.GIT)

    @property
    def language(self) -> Language:
        for item in self.path.iterdir():
            match item.name:
                case target.PYPROJECT.value:
                    return Language.PYTHON
                case target.REQUIREMENTS:
                    return Language.PYTHON
                case target.PACKAGE:
                    return Language.NODE
                case target.RUST:
                    return Language.RUST

        raise LanguageNotFound(f"Language not found for {self.path}")

    @property
    def is_repo(self) -> bool:
        return (self.path / ".git").exists()

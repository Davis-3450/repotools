from pathlib import Path

from pathspec import PathSpec
from pathspec.patterns import GitWildMatchPattern


class Match:
    def __init__(self, gitignore: str):
        self.spec = PathSpec.from_lines(
            GitWildMatchPattern,
            gitignore.splitlines(),
        )  # type: ignore

    def match(self, path: Path) -> bool:
        if self.spec is None:
            return False
        return self.spec.match_file(str(path.as_posix()))

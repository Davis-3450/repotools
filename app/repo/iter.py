from pathlib import Path

from pathspec import PathSpec
from pathspec.patterns import GitWildMatchPattern


def iter_repo(path: Path, gitignore: str | None = None, exclude_dirs: bool = True):
    spec: PathSpec | None = None

    if gitignore:
        spec = PathSpec.from_lines(GitWildMatchPattern, gitignore.splitlines())  # type: ignore

    for file in path.glob("*"):
        if exclude_dirs and file.is_dir():
            continue

        if spec and spec.match_file(str(file.as_posix())):
            continue

        yield file


def ignore_list(path: Path, gitignore: str):
    if not gitignore:
        return

    spec = PathSpec.from_lines(GitWildMatchPattern, gitignore.splitlines())  # type: ignore

    for file in path.glob("*"):
        if spec.match_file(str(file.as_posix())):
            yield file

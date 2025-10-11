from pathlib import Path

from pathspec import PathSpec
from pathspec.patterns import GitWildMatchPattern


def iter_repo(
    path: Path, gitignore: str | None = None, blacklist: list[Path] | None = None
):
    """Iterate over the repository files, excluding gitignore and blacklist.

    Args:
        path (Path): repo root
        gitignore (str | None, optional): Git ignore patterns. Defaults to None.
        blacklist (list[Path] | None, optional): Paths to exclude from iteration. Defaults to None.
    Yields:
        Path: The next file or directory in the iteration.
    """
    spec: PathSpec | None = None

    if blacklist is None:
        blacklist = []

    if gitignore:
        spec = PathSpec.from_lines(GitWildMatchPattern, gitignore.splitlines())  # type: ignore

    def _walk(root: Path, child_path: Path):
        for child in child_path.iterdir():
            rel = child.relative_to(root)

            if child in blacklist:
                continue

            if spec and spec.match_file(str(rel.as_posix())):
                continue

            if child.is_dir():
                yield from _walk(root=root, child_path=child)

            yield child

    yield from _walk(root=path, child_path=path)
    if not gitignore:
        return

    spec = PathSpec.from_lines(GitWildMatchPattern, gitignore.splitlines())  # type: ignore

    for file in path.glob("*"):
        if spec.match_file(str(file.as_posix())):
            yield file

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
        spec = PathSpec.from_lines(
            GitWildMatchPattern,
            gitignore.splitlines(),
        )  # type: ignore

    def _walk(root: Path, child_path: Path):
        for child in child_path.iterdir():
            try:
                rel = child.relative_to(root)

                if spec and spec.match_file(str(rel.as_posix())):
                    continue

                if child in blacklist:
                    continue

                if child.is_symlink():
                    continue

                if child.is_dir():
                    yield from _walk(root=root, child_path=child)

                if child.is_file():
                    yield child

            except PermissionError:
                continue

    yield from _walk(root=path, child_path=path)


def ignore_list(path: Path, gitignore: str, whitelist: list[Path] | None = None):
    """Iterate over the ignored files in a repository.

    Args:
        path (Path): repo root
        gitignore (str): .gitignore content
        whitelist (list[Path] | None, optional): Paths to include. Defaults to None.
    Yields:
        Path: The next ignored file or directory in the iteration.
    """

    if not gitignore:
        return

    if whitelist is None:
        whitelist = []

    spec = PathSpec.from_lines(GitWildMatchPattern, gitignore.splitlines())  # type: ignore

    def _walk(root: Path, child_path: Path):
        for child in child_path.iterdir():
            rel = child.relative_to(root)

            if spec.match_file(str(rel.as_posix())) or child in whitelist:
                yield child

            if child.is_dir():
                yield from _walk(root=root, child_path=child)

            yield child

    yield from _walk(root=path, child_path=path)

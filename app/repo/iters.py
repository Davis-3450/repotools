from pathlib import Path

from pathspec import PathSpec
from pathspec.patterns import GitWildMatchPattern


def iter_repo(path: Path, gitignore: str | None = None, exclude_dirs: bool = True):
    spec: PathSpec | None = None

    if gitignore:
        spec = PathSpec.from_lines(GitWildMatchPattern, gitignore.splitlines())  # type: ignore

    for file in path.glob("*"):
        if child_path is None:
        child_path = root
        
    for child in child_path.iterdir():
        rel = child.relative_to(root)

        if spec and spec.match_file(str(rel.as_posix())):
            continue

        if child.is_dir():
            yield from iter_repo(root=root, child_path=child, gitignore=gitignore)
        
        yield child

def ignore_list(path: Path, gitignore: str):
    if not gitignore:
        return

    spec = PathSpec.from_lines(GitWildMatchPattern, gitignore.splitlines())  # type: ignore

    for file in path.glob("*"):
        if spec.match_file(str(file.as_posix())):
            yield file

from pathlib import Path

from requests import Response, get

from app.constants import GitignoreSource, target


class GitIgnore:
    def __init__(self, root: Path):
        self.root = root
        self.gitignore_path = root / target.GITIGNORE
        self.text: str | None = None

    def read(self) -> None:
        if not self.gitignore_path.exists() or not self.gitignore_path.is_file():
            return

        with open(self.gitignore_path, "r", encoding="utf-8") as f:
            self.text = f.read()

    # TODO: This is a placeholder, implement a way to merge two gitignores
    def generate(self, source: GitignoreSource, query: str) -> None:
        self.text = self._fetch(source.value.format(language=query), source)
        self._write(self.gitignore_path)

    def _fetch(self, url: str, source: GitignoreSource) -> str | None:
        r: Response = get(url)

        r.raise_for_status()

        if source == GitignoreSource.GIT:
            return r.json().get("source")

        if source == GitignoreSource.GITIGNORE:
            return r.text

    def _write(self, path: Path) -> None:
        if self.text is None:
            return

        with open(path, "w", encoding="utf-8") as file:
            file.write(self.text)

    def __call__(self) -> str | None:
        return self.text

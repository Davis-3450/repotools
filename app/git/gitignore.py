from pathlib import Path

from requests import Response, get

from app.constants import GitignoreSource, Language, target


class GitIgnore:
    def __init__(self, language: Language, root: Path):
        self.language = language
        self.root = root
        self.gitignore_path = root / target.GITIGNORE
        self.text: str | None = self._set_text()

    def _set_text(self) -> str | None:
        if not self.gitignore_path.exists() or not self.gitignore_path.is_file():
            return None

        with open(self.gitignore_path, "r", encoding="utf-8") as f:
            return f.read()

    def generate(self, source: GitignoreSource, write: bool = False) -> str | None:
        if self.text is None:
            self.text = self._fetch(source.value.format(language=self.language), source)

        if write:
            self._write(self.gitignore_path)
        return self.text

    def _fetch(self, url: str, source: GitignoreSource) -> str | None:
        r: Response = get(url)

        if r.status_code != 200:
            raise Exception(f"Failed to get gitignore for {self.language}")

        if source == GitignoreSource.GIT:
            return r.json().get("source")

        if source == GitignoreSource.GITIGNORE:
            return r.text

    def _write(self, path: Path) -> None:
        if self.text is None:
            raise Exception(f"Failed to get gitignore for {self.language}")

        with open(path, "w", encoding="utf-8") as file:
            file.write(self.text)

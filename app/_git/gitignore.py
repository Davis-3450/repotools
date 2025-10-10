from pathlib import Path

from httpx import Response, get
from httpx import HTTPStatusError, RequestError

from app.constants import GitignoreSource, target
from app.utils.exceptions import GitIgnoreNotFound


class GitIgnore:
    def __init__(self, root: Path):
        self.root = root
        self.gitignore_path = root / target.GITIGNORE
        self.text: str | None = None
        self._read()

    def _read(self):
        if self.exists:
            with open(self.gitignore_path, "r", encoding="utf-8") as f:
                self.text = f.read()

    # TODO: This is a placeholder, implement a way to merge two gitignores
    def generate(
        self, query: str, source: GitignoreSource = GitignoreSource.GITHUB
    ) -> None:
        body = self._fetch(source=source, query=source.value.format(language=query))

        if body is None:
            raise GitIgnoreNotFound("Git ignore was not found")

        self.text = body
        self._write_file(self.gitignore_path, self.text)

    def _fetch(self, query: str, source: GitignoreSource) -> str | None:
        try:
            r: Response = get(url=query)
            r.raise_for_status()
        except RequestError:
            raise
        except HTTPStatusError as e:
            if e.response is not None and e.response.status_code == 404:
                raise GitIgnoreNotFound("Git ignore was not found") from e
            raise

        if source is GitignoreSource.TOPTAL:
            return r.text

        if source is GitignoreSource.GITHUB:
            try:
                body = r.json()
                template  = body.get("source")
                if template is not None:
                    return template
            except ValueError as e:
                raise GitIgnoreNotFound("Git ignore was not found") from e


        raise GitIgnoreNotFound("Git ignore was not found")

    def _write_file(self, path: Path, text: str):
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)

    def delete_file(self) -> None:
        if self.exists:
            self.gitignore_path.unlink(missing_ok=True)
            self.text = None

    def __call__(self) -> str | None:
        return self.text

    @property
    def exists(self):
        """
        Purpose:
        """
        if self.gitignore_path.exists() and self.gitignore_path.is_file():
            return True
        return False

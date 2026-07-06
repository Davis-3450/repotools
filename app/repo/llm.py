from pathlib import Path

from .iters import iter_repo


class LLMString:
    def __init__(
        self,
        gitignore: str | None = None,
    ):
        self.gitignore = gitignore
        self.files: list[Path] = []
        self.locs: int = 0

    def gen_string(self):
        """
        Purpose:
        Generate an LLM friendly string
        """
        string = ""

        locs = 0
        for item in self.files_gen:
            try:
                file_content = item.read_text()
                locs += file_content.count("\n") + (
                    1 if file_content and not file_content.endswith("\n") else 0
                )
                string += f"content: {file_content}\n"
            except UnicodeDecodeError:
                file_content = "<binary file>"
            except PermissionError:
                file_content = "<permission denied>"

        self.locs = locs

        return string, locs

    def set_files(self, files: list[Path]):
        """
        Purpose:
        Set the files to the LLMString

        Args:
            files (list[Path]): The files to set
        """
        self.files = files

    def set_files_to_root(self, root: Path):
        """
        Purpose:
        Set the files to the LLMString from the root path

        Args:
            root (Path): The root path to set the files to
        """
        self.root = root
        self.files_gen = iter_repo(
            path=root,
            gitignore=self.gitignore,
            blacklist=[self.root / ".git", self.root / "uv.lock"],
        )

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

        for item in self.files:
            string += f"\n file: {item} \n"
            string += f"content: {item.read_text()}\n"

            for _ in item.read_text().splitlines():
                self.locs += 1

        return string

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
        f = list(
            iter_repo(
                path=root,
                gitignore=self.gitignore,
                exclude_dirs=True,
            )
        )
        self.set_files(f)

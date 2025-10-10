from pathlib import Path

import git

from app.utils.identify import Language


class Commit:
    def __init__(self, path: Path):
        self.path = path
        self.identify = Language(self.path)

        self.repo = git.Repo(self.path)

    def lazy_commit(self) -> tuple[bool, int]:
        repo = self.repo

        staged = repo.index.diff("HEAD")
        changed = len(staged)

        # changed_files: TODO

        message = "updated: {}".format(", ".join("placeholder"))

        if changed > 0:
            repo.git.commit(m=message)
            return (True, changed)
        return (False, changed)

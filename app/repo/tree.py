from pathlib import Path

PIPE = "│"
ELBOW = "└──"
TEE = "├──"
PIPE_PREFIX = "│   "
SPACE_PREFIX = "    "
SPACE = "──"


def tree(path: Path, prefix=""):
    """
    Purpose:
    """
    out = ""

    entries: list[Path] = sorted(list(path.iterdir()))
    last: int = len(entries) - 1

    for index, item in enumerate(entries):
        connector = TEE
        if index == last:
            connector = ELBOW

        out += f"\n{prefix}{connector}{item.name}"

        if item.is_dir():
            extension = PIPE_PREFIX
            if index == last:
                extension = SPACE_PREFIX
            out += f"{tree(path=item, prefix= prefix + extension)}"

    return out


# end def

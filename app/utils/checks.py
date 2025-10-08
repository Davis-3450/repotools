from shutil import which


def tools_exists(program: str) -> bool:
    try:
        return which(program) is not None
    except FileNotFoundError:
        return False

from enum import Enum


class Language(str, Enum):
    NODE = "Node"
    PYTHON = "Python"
    RUST = "Rust"


class tool(str, Enum):
    UV = "uv"
    CARGO = "cargo"
    BUN = "bun"
    GIT = "git"


class target(str, Enum):
    PYPROJECT = "pyproject.toml"
    REQUIREMENTS = "requirements.txt"
    PACKAGE = "package.json"
    RUST = "Cargo.toml"
    GITIGNORE = ".gitignore"


class GitignoreSource(str, Enum):
    GIT = "https://api.github.com/gitignore/templates/{language}"
    GITIGNORE = "https://www.toptal.com/developers/gitignore/api/{language}"

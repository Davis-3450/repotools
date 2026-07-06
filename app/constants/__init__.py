from enum import Enum


class Language(str, Enum):
    NODE = "Node"
    PYTHON = "Python"
    RUST = "Rust"


class Tool(str, Enum):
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


class CanBeDeleted(str, Enum):
    NODE_MODULES = "node_modules"
    VENV = ".venv"


class GitignoreSource(str, Enum):
    GITHUB = "https://api.github.com/gitignore/templates/{language}"
    TOPTAL = "https://www.toptal.com/developers/gitignore/api/{language}"



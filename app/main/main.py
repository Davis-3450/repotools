from pathlib import Path

import typer

from app._git.commit import Commit
from app._git.gitignore import GitIgnore
from app.constants import GitignoreSource
from app.utils.exceptions import GitIgnoreNotFound
from app.repo.llm import LLMString
import pyperclip
from app.utils.identify import Environment

app = typer.Typer()
env = Environment(Path.cwd())
root = Path.cwd()

# TODO commands
# [] - clean
# -> node: clean node_modules, build, dist, etc. | python: clean __pycache__, build, dist, venv, etc.
# output: storage freed, etc.

# [] - repo copy (llms)
# -> repo: copy repo to clipboard | python: copy repo to clipboard
# output: repo copied to clipboard

# [x] - gitignore generator
# -> gitignore: generate gitignore | python: generate gitignore
# output: gitignore generated

# [] - tree
# -> get repo tree
# output: repo tree (llm friendly)

# [] - generic commit generator (lazy commit)
# -> commit: generate commit | python: generate commit
# command: git commit -m "update readme.md"
# output: commit generated

# [x] - version
# -> version: show version
# output: version


@app.command()
def gitignore(language: str = "auto", input_source: str = "github"):
    """Generate a .gitignore file based on the project language and source.
    Args:
        language (str, optional): The language of the project. Defaults to "auto".
        input_source (str, optional): The source of the gitignore template. Defaults to "github".
    """

    if language == "auto":
        language = env.language.value

    source = GitignoreSource.GITHUB

    match input_source:
        case "toptal":
            source = GitignoreSource.TOPTAL
        case "github":
            source = GitignoreSource.GITHUB

    gitignore = GitIgnore(root)

    if gitignore.exists:
        typer.secho("Gitignore already exists", fg=typer.colors.RED)
        typer.confirm("Do you want to overwrite it?", abort=True)
        typer.secho("Overwriting gitignore...", fg=typer.colors.YELLOW)
        gitignore.delete_file()

    try:
        gitignore.generate(source=source, query=language)
        typer.secho("Gitignore generated", fg=typer.colors.GREEN)
    except GitIgnoreNotFound:
        typer.secho("template was not found", fg=typer.colors.RED)


@app.command()
def version():
    """Show the version of the tool."""
    from app.__version__ import __version__

    typer.echo(f"Repo Tools version: {__version__}")


@app.command()
# def lazy_commit(message: str):
def lazy_commit():
    """Generate a commit message based on the changes in the repo.
    Args:
        message (str): The commit message.
    """
    git = Commit(path=root)
    commit = git.lazy_commit()

    if commit[0]:
        typer.secho("Commit generated", fg=typer.colors.GREEN)
    else:
        typer.secho("No changes to commit", fg=typer.colors.YELLOW)


@app.command()
def copy():
    """Copy the repo to the clipboard."""
    gitignore = GitIgnore(root)
    typer.echo(gitignore.text)
    llm = LLMString(gitignore=gitignore.text)
    llm.set_files_to_root(root)
    string = llm.gen_string()


    pyperclip.copy(string)
    typer.secho("Repo copied to clipboard", fg=typer.colors.GREEN)
    typer.secho(f"Lines of code: {llm.locs}", fg=typer.colors.GREEN)
    typer.secho(f"Files copied: {len(llm.files)}", fg=typer.colors.GREEN)
    typer.echo(string)
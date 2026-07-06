class RepoToolsException(Exception):
    pass


class CommandNotFound(RepoToolsException):
    pass


class CommandError(RepoToolsException):
    pass


class LanguageNotFound(RepoToolsException):
    pass


class GitIgnoreNotFound(RepoToolsException):
    pass

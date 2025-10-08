class RepoToolsException(Exception):
    pass


class CommandNotFound(RepoToolsException):
    pass


class CommandError(RepoToolsException):
    pass

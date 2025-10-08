import pyperclip


class Copy:
    def __init__(self, val: str):
        self.val = val

    def copy(self):
        pyperclip.copy(self.val)

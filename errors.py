class EduLangError(Exception):
    """One error class for all EduLang stages."""

    def __init__(self, kind, line, message):
        self.kind = kind          # "Lexical" / "Syntax" / "Semantic" / "Runtime"
        self.line = line
        self.message = message
        super().__init__(f"{kind} error (line {line}): {message}")
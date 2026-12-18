from errors import EduLangError


class SymbolTable:

    def __init__(self):
        self.scopes = [{}]          # scopes[0] = global scope

    def enter_scope(self):
        self.scopes.append({})

    def exit_scope(self):
        if len(self.scopes) > 1:    # never remove the global scope
            self.scopes.pop()

    def declare(self, name, data_type, line):
        # only the CURRENT scope is checked for duplicates
        if name in self.scopes[-1]:
            raise EduLangError(
                "Semantic", line,
                f"variable '{name}' is already declared in this scope."
            )
        self.scopes[-1][name] = {"type": data_type, "line": line}

    def lookup(self, name):
        # search from inner scope to outer scope
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        return None                 # the checker decides what error to raise

    def visible_names(self):
        # used later for the "Did you mean ...?" suggestion
        names = []
        for scope in self.scopes:
            names.extend(scope.keys())
        return names
from symbol_table import SymbolTable

table = SymbolTable()

# Global scope
table.declare("x", "number", 1)

# Enter inner scope
table.enter_scope()

table.declare("x", "number", 3)
table.declare("y", "number", 4)

print("Inside scope:")
print("x:", table.lookup("x"))
print("y:", table.lookup("y"))

# Exit inner scope
table.exit_scope()

print("\nOutside scope:")
print("x:", table.lookup("x"))
print("y:", table.lookup("y"))
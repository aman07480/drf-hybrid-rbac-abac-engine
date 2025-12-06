# Very important: keep this limited and avoid eval risks.
import ast

ALLOWED_NODES = {
    ast.Expression, ast.BoolOp, ast.BinOp, ast.UnaryOp, ast.Compare,
    ast.Name, ast.Load, ast.Constant, ast.Attribute, ast.And, ast.Or,
    ast.Eq, ast.NotEq, ast.Gt, ast.Lt, ast.GtE, ast.LtE, ast.In, ast.NotIn,
}

def safe_eval(expr: str, context: dict):
    """
    Parse expr -> AST -> validate nodes -> evaluate using eval with restricted globals.
    WARNING: Not 100% secure. For production, prefer a rule engine or DSL parser.
    """
    node = ast.parse(expr, mode='eval')
    for n in ast.walk(node):
        if not isinstance(n, tuple(ALLOWED_NODES)):
            raise ValueError(f"Disallowed expression node: {type(n).__name__}")
    # restrict builtins
    safe_globals = {"__builtins__": {}}
    return eval(compile(node, '<string>', 'eval'), safe_globals, context)

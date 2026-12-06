"""Restricted mathematical expression evaluator; never evaluates Python code."""
import ast
import operator
import sympy as sp

X = sp.Symbol('x')
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Pow: operator.pow}


def parse(expression):
    tree = ast.parse(expression.strip().replace('^', '**'), mode='eval')
    if sum(1 for _ in ast.walk(tree)) > 60:
        raise ValueError('Expression too complex')

    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            if abs(node.value) > 10**12:
                raise ValueError('Number too large')
            return sp.Rational(str(node.value))
        if isinstance(node, ast.Name) and node.id == 'x':
            return X
        if isinstance(node, ast.UnaryOp) and type(node.op) in (ast.UAdd, ast.USub):
            value = visit(node.operand)
            return -value if isinstance(node.op, ast.USub) else value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            a, b = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Pow) and (not b.is_Integer or abs(b) > 8):
                raise ValueError('Exponent must be an integer from -8 to 8')
            if isinstance(node.op, ast.Div) and b == 0:
                raise ValueError('Division by zero')
            result = OPS[type(node.op)](a, b)
            if sp.count_ops(result) > 100 or len(str(result)) > 500:
                raise ValueError('Result too complex')
            return result
        raise ValueError('Only numbers, x, parentheses and arithmetic operators are allowed')
    return visit(tree.body)


def calculate(expression: str) -> str:
    """Calculate arithmetic or solve a simple linear/quadratic equation in x."""
    try:
        if len(expression) > 200:
            raise ValueError('Expression too long')
        if '=' in expression:
            left, right = expression.split('=')
            poly = sp.Poly(parse(left) - parse(right), X)
            if poly.is_zero:
                return 'All values of x satisfy the equation.'
            if poly.degree() > 2:
                raise ValueError('Only linear and quadratic equations are supported')
            return 'Solutions for x: ' + str(sp.solve(poly.as_expr(), X))
        result = parse(expression)
        if result.free_symbols:
            raise ValueError('Provide an equation with = to solve for x')
        return str(result) + (f' (approximately {float(result):.8g})' if not result.is_Integer else '')
    except (ValueError, SyntaxError, TypeError, ArithmeticError, sp.PolynomialError) as exc:
        return f'Calculation error: {exc}'

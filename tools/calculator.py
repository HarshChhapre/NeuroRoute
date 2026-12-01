
import ast
import operator
import re
import math


class CalculatorTool:

    def __init__(self):

        self.operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Mod: operator.mod,
            ast.Pow: operator.pow,
            ast.USub: operator.neg,
            ast.UAdd: operator.pos
        }

    def evaluate(self, node):

        if isinstance(node, ast.Constant):

            if type(node.value) in (int, float):
                return node.value

            raise ValueError("Invalid number")

        if isinstance(node, ast.BinOp):

            op = type(node.op)

            if op not in self.operators:
                raise ValueError("Unsupported operator")

            left = self.evaluate(node.left)
            right = self.evaluate(node.right)

            if op == ast.Pow and abs(right) > 10:
                raise ValueError("Exponent too large")

            result = self.operators[op](left, right)

            if not isinstance(result, (int, float)):
                raise ValueError("Unsupported result")

            if abs(result) > 10**15:
                raise ValueError("Result too large")

            return result

        if isinstance(node, ast.UnaryOp):

            op = type(node.op)

            if op in self.operators:
                return self.operators[op](
                    self.evaluate(node.operand)
                )

        raise ValueError("Invalid mathematical expression")

    def run(self, query):

        try:

            text = query.lower().replace(",", "")

            percentage = re.search(
                r"(\d+(?:\.\d+)?)\s*(?:%|percent)\s+of\s+(\d+(?:\.\d+)?)",
                text
            )

            if percentage:

                percent = float(percentage.group(1))
                number = float(percentage.group(2))

                return {
                    "status": "success",
                    "expression": f"{percent}% of {number}",
                    "result": percent * number / 100
                }

            square_root = re.search(
                r"square root of\s+(\d+(?:\.\d+)?)",
                text
            )

            if square_root:

                number = float(square_root.group(1))

                return {
                    "status": "success",
                    "expression": f"sqrt({number})",
                    "result": math.sqrt(number)
                }

            text = text.replace("multiplied by", "*")
            text = text.replace("divided by", "/")
            text = text.replace("times", "*")
            text = text.replace("plus", "+")
            text = text.replace("minus", "-")
            text = text.replace("^", "**")
            text = text.replace("×", "*")
            text = text.replace("÷", "/")

            matches = re.findall(
                r"[0-9+\-*/().%\s]+",
                text
            )

            expressions = [
                match.strip()
                for match in matches
                if re.search(r"\d", match)
                and re.search(r"[+\-*/%]", match)
            ]

            if not expressions:
                raise ValueError(
                    "No supported expression found"
                )

            expression = max(expressions, key=len)

            expression = expression.strip().rstrip(".")

            if len(expression) > 100:
                raise ValueError("Expression too long")

            tree = ast.parse(expression, mode="eval")

            result = self.evaluate(tree.body)

            return {
                "status": "success",
                "expression": expression,
                "result": result
            }

        except Exception as error:

            return {
                "status": "failed",
                "error": str(error)
            }

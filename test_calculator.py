
from tools.calculator import CalculatorTool


calculator = CalculatorTool()

queries = [
    "Calculate 245 * 378",
    "Calculate 25% of 800",
    "Calculate 144 / 12",
    "Solve (15 + 5) * 3",
    "Calculate square root of 144",
    "Calculate 2 ^ 8",
    "Calculate 10 / 0"
]

for query in queries:

    print("\nQuery:", query)
    print("Result:", calculator.run(query))
    print("-" * 50)
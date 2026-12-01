
import re
import time


class ComplexityEstimator:

    def __init__(self):

        self.reasoning_keywords = [
            "analyze", "compare", "evaluate",
            "explain why", "justify", "derive",
            "reason", "advantages", "disadvantages"
        ]

        self.complex_keywords = [
            "design", "architecture", "optimize",
            "distributed", "implement", "debug",
            "fault-tolerant", "step by step",
            "trade-offs", "algorithm"
        ]

        self.retrieval_keywords = [
            "according to", "document", "pdf",
            "uploaded file", "reference",
            "knowledge base", "report"
        ]

        self.risk_keywords = [
            "medical", "diagnosis", "medicine",
            "legal", "investment", "financial",
            "dosage", "treatment", "surgery"
        ]

        self.math_keywords = [
            "calculate", "compute", "solve",
            "equation", "percentage", "multiply",
            "divide", "square root"
        ]

    @staticmethod
    def find_matches(text, keywords):
        return [
            word for word in keywords
            if re.search(
                r"\b" + re.escape(word) + r"\b",
                text
            )
        ]

    def estimate(self, query):

        start_time = time.perf_counter()

        text = query.lower().strip()
        word_count = len(text.split())

        score = 0
        reasons = []

        # 1. Analyze input length
        if word_count > 50:
            score += 20
            reasons.append("Long input")
        elif word_count > 20:
            score += 10
            reasons.append("Moderate input length")

        # 2. Detect reasoning requirements
        reasoning_matches = self.find_matches(
            text, self.reasoning_keywords
        )

        if reasoning_matches:
            score += min(len(reasoning_matches) * 25, 50)
            reasons.append("Reasoning required")

        # 3. Detect complex tasks
        complex_matches = self.find_matches(
            text, self.complex_keywords
        )

        if complex_matches:
            score += min(len(complex_matches) * 30, 60)
            reasons.append("Complex task detected")

        # 4. Detect retrieval requirements
        needs_retrieval = bool(
            self.find_matches(
                text, self.retrieval_keywords
            )
        )

        if needs_retrieval:
            score += 15
            reasons.append("Possible document retrieval")

        # 5. Detect mathematical operations
        needs_calculator = bool(
            self.find_matches(text, self.math_keywords)
            or re.search(r"\d+\s*[+\-*/^]\s*\d+", text)
        )

        if needs_calculator:
            score += 10
            reasons.append("Mathematical task detected")

        # 6. Detect high-risk requests
        high_risk = bool(
            self.find_matches(text, self.risk_keywords)
        )

        if high_risk:
            score += 30
            reasons.append("High-risk topic detected")

        # Keep score between 0 and 100
        score = min(score, 100)

        # 7. Assign complexity level
        if score < 25:
            complexity = "easy"
            token_budget = 512

        elif score < 55:
            complexity = "moderate"
            token_budget = 1024

        else:
            complexity = "complex"
            token_budget = 2048

        needs_verification = (
            high_risk or complexity == "complex"
        )

        if not reasons:
            reasons.append("Simple direct query")

        latency_ms = (
            time.perf_counter() - start_time
        ) * 1000

        return {
            "complexity": complexity,
            "score": score,
            "word_count": word_count,
            "needs_retrieval": needs_retrieval,
            "needs_calculator": needs_calculator,
            "high_risk": high_risk,
            "needs_verification": needs_verification,
            "token_budget": token_budget,
            "reasons": reasons,
            "estimation_latency_ms": round(latency_ms, 3)
        }

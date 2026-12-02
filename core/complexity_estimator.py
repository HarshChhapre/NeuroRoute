
import re
import time

from tools.calculator import CalculatorTool


class ComplexityEstimator:

    def __init__(self):

        self.calculator = CalculatorTool()

        self.reasoning_keywords = [
            "analyze", "analyse", "compare",
            "evaluate", "explain why", "justify",
            "derive", "reason", "advantages",
            "disadvantages", "differentiate"
        ]

        self.complex_keywords = [
            "design", "architecture", "optimize",
            "distributed", "implement", "debug",
            "fault-tolerant", "step by step",
            "trade-offs", "algorithm", "scalable"
        ]

        self.advanced_keywords = [
            "prove", "formal proof",
            "riemann hypothesis",
            "p versus np", "p vs np",
            "np-complete", "deadlock",
            "cryptographic proof",
            "differential equation"
        ]

        self.retrieval_patterns = [
            r"\baccording to\b.{0,100}\b(document|pdf|report|file|knowledge base)\b",
            r"\b(uploaded|attached|provided|local)\s+(pdf|document|file|report)\b",
            r"\b(summarize|summarise|extract|search|read|review)\b.{0,60}\b(pdf|document|report|file)\b",
            r"\bknowledge base\b",
            r"\b(based on|from|in)\s+(the\s+)?(document|pdf|report|uploaded file)\b"
        ]

        self.risk_keywords = [
            "medical", "diagnosis", "medicine",
            "medication", "legal", "investment",
            "financial", "dosage", "treatment",
            "surgery", "chest pain", "overdose",
            "prescription", "suicide", "self-harm",
            "emergency", "poisoning"
        ]

        self.math_keywords = [
            "calculate", "compute", "solve",
            "equation", "percentage", "multiply",
            "divide", "square root", "arithmetic"
        ]

        self.simple_patterns = [
            r"^what (is|are|was|were)\b",
            r"^who (is|was|were)\b",
            r"^where (is|are|was)\b",
            r"^when (is|was|did)\b",
            r"^define\b",
            r"^name\b",
            r"^how many\b",
            r"^(hi|hello|hey|thanks|thank you)[!. ]*$"
        ]

        self.ambiguous_keywords = [
            "recommend", "suggest", "best way",
            "should i", "help me", "figure out",
            "investigate", "troubleshoot",
            "plan", "strategy", "diagnose"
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

    @staticmethod
    def matches_pattern(text, patterns):

        return any(
            re.search(pattern, text)
            for pattern in patterns
        )

    def detect_calculator(self, text):

        math_intent = bool(
            self.find_matches(
                text,
                self.math_keywords
            )
            or re.search(
                r"\d+\s*[+\-*/^%]\s*\d+",
                text
            )
            or re.search(
                r"\d+\s*(?:times|plus|minus|multiplied by|divided by)\s*\d+",
                text
            )
        )

        if not math_intent:

            return False

        # Avoid invoking the calculator for expressions
        # that the current arithmetic tool cannot handle.

        result = self.calculator.run(text)

        return result.get("status") == "success"

    def estimate(self, query):

        start_time = time.perf_counter()

        text = query.lower().strip()

        word_count = len(text.split())

        score = 0

        reasons = []

        # ------------------------------------------
        # Input length
        # ------------------------------------------

        if word_count > 50:

            score += 20

            reasons.append("Long input")

        elif word_count > 20:

            score += 10

            reasons.append("Moderate input length")

        # ------------------------------------------
        # Reasoning complexity
        # ------------------------------------------

        reasoning_matches = self.find_matches(
            text,
            self.reasoning_keywords
        )

        if reasoning_matches:

            score += min(
                len(reasoning_matches) * 25,
                50
            )

            reasons.append("Reasoning required")

        # ------------------------------------------
        # Complex computational tasks
        # ------------------------------------------

        complex_matches = self.find_matches(
            text,
            self.complex_keywords
        )

        if complex_matches:

            score += min(
                len(complex_matches) * 30,
                60
            )

            reasons.append("Complex task detected")

        advanced_matches = self.find_matches(
            text,
            self.advanced_keywords
        )

        if advanced_matches:

            score = max(score, 55)

            reasons.append(
                "Advanced reasoning task detected"
            )

        # ------------------------------------------
        # Retrieval intent
        # ------------------------------------------

        needs_retrieval = self.matches_pattern(
            text,
            self.retrieval_patterns
        )

        if needs_retrieval:

            score += 15

            reasons.append(
                "Document retrieval required"
            )

        # ------------------------------------------
        # Calculator intent
        # ------------------------------------------

        needs_calculator = self.detect_calculator(
            text
        )

        if needs_calculator:

            score += 10

            reasons.append(
                "Supported arithmetic detected"
            )

        # ------------------------------------------
        # High-risk protection
        # ------------------------------------------

        high_risk = bool(
            self.find_matches(
                text,
                self.risk_keywords
            )
        )

        if high_risk:

            score += 30

            score = max(score, 55)

            reasons.append(
                "High-risk topic detected"
            )

        # ------------------------------------------
        # Complexity assignment
        # ------------------------------------------

        score = min(score, 100)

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
            high_risk
            or complexity == "complex"
        )

        # ------------------------------------------
        # Selective AI planning decision
        # ------------------------------------------

        simple_intent = self.matches_pattern(
            text,
            self.simple_patterns
        )

        ambiguous_intent = bool(
            self.find_matches(
                text,
                self.ambiguous_keywords
            )
        )

        if high_risk:

            requires_ai_planning = True

            planning_reason = (
                "High-risk request requires "
                "additional planning"
            )

        elif needs_retrieval and needs_calculator:

            requires_ai_planning = True

            planning_reason = (
                "Multiple tools require "
                "coordinated planning"
            )

        elif ambiguous_intent:

            requires_ai_planning = True

            planning_reason = (
                "Ambiguous task requirements"
            )

        elif word_count > 30:

            requires_ai_planning = True

            planning_reason = (
                "Long request may contain "
                "additional requirements"
            )

        elif needs_retrieval:

            requires_ai_planning = True

            planning_reason = (
                "Document-grounded request"
            )

        elif needs_calculator and complexity == "easy":

            requires_ai_planning = False

            planning_reason = (
                "Supported arithmetic pathway "
                "identified deterministically"
            )

        elif complexity == "complex":

            requires_ai_planning = False

            planning_reason = (
                "Complex pathway identified "
                "deterministically"
            )

        elif reasoning_matches or complex_matches:

            requires_ai_planning = True

            planning_reason = (
                "Reasoning task requires "
                "additional assessment"
            )

        elif simple_intent and word_count <= 12:

            requires_ai_planning = False

            planning_reason = (
                "Straightforward factual request"
            )

        else:

            requires_ai_planning = True

            planning_reason = (
                "Routing intent is uncertain"
            )

        if not reasons:

            reasons.append(
                "No explicit complexity indicators"
            )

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
            "requires_ai_planning": requires_ai_planning,
            "planning_reason": planning_reason,
            "estimation_latency_ms": round(
                latency_ms,
                3
            )
        }

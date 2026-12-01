
from config import (
    LIGHT_MODEL,
    MEDIUM_MODEL,
    HEAVY_MODEL,
    MAX_ESCALATIONS
)

from core.escalation_manager import EscalationManager


manager = EscalationManager()


def evaluation(confidence, accepted):

    return {
        "status": "success",
        "confidence": confidence,
        "accepted": accepted,
        "feedback": "Test evaluation",
        "scores": {}
    }


test_cases = [

    {
        "name": "High confidence - stop",
        "model": LIGHT_MODEL,
        "evaluation": evaluation(0.95, True),
        "count": 0,
        "expected_escalation": False,
        "expected_model": None,
        "expected_reason": "confidence_satisfied"
    },

    {
        "name": "Light to Medium",
        "model": LIGHT_MODEL,
        "evaluation": evaluation(0.45, False),
        "count": 0,
        "expected_escalation": True,
        "expected_model": MEDIUM_MODEL,
        "expected_reason": "insufficient_confidence"
    },

    {
        "name": "Medium to Heavy",
        "model": MEDIUM_MODEL,
        "evaluation": evaluation(0.60, False),
        "count": 1,
        "expected_escalation": True,
        "expected_model": HEAVY_MODEL,
        "expected_reason": "insufficient_confidence"
    },

    {
        "name": "Strongest model reached",
        "model": HEAVY_MODEL,
        "evaluation": evaluation(0.55, False),
        "count": 0,
        "expected_escalation": False,
        "expected_model": None,
        "expected_reason": "strongest_model_reached"
    },

    {
        "name": "Maximum escalation limit",
        "model": MEDIUM_MODEL,
        "evaluation": evaluation(0.40, False),
        "count": MAX_ESCALATIONS,
        "expected_escalation": False,
        "expected_model": None,
        "expected_reason": "maximum_escalations_reached"
    },

    {
        "name": "Evaluator failure",
        "model": LIGHT_MODEL,
        "evaluation": {
            "status": "failed",
            "confidence": None,
            "accepted": False,
            "feedback": "Invalid JSON response"
        },
        "count": 0,
        "expected_escalation": False,
        "expected_model": None,
        "expected_reason": "evaluation_unavailable"
    },

    {
        "name": "Empty generated answer",
        "model": LIGHT_MODEL,
        "evaluation": {
            "status": "failed",
            "confidence": None,
            "accepted": False,
            "feedback": "Empty answer"
        },
        "count": 0,
        "expected_escalation": True,
        "expected_model": MEDIUM_MODEL,
        "expected_reason": "insufficient_confidence"
    }

]


passed = 0


for test in test_cases:

    print("\n" + "=" * 60)
    print("Test:", test["name"])

    result = manager.decide(
        current_model=test["model"],
        evaluation=test["evaluation"],
        escalation_count=test["count"]
    )

    for key, value in result.items():
        print(f"{key}: {value}")

    assert (
        result["should_escalate"]
        == test["expected_escalation"]
    ), "Incorrect escalation decision"

    assert (
        result["next_model"]
        == test["expected_model"]
    ), "Incorrect model selection"

    assert (
        result["reason"]
        == test["expected_reason"]
    ), "Incorrect termination reason"

    passed += 1

    print("TEST PASSED")


print("\n" + "=" * 60)

print(
    f"ALL TESTS PASSED: {passed}/{len(test_cases)}"
)

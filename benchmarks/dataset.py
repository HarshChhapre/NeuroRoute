BENCHMARK_DATASET = [
    {
        "id": "E01",
        "category": "easy",
        "query": "What is the capital of India?",
        "expected": ["New Delhi"],
        "evaluation": "keywords",
    },
    {
        "id": "E02",
        "category": "easy",
        "query": "What is the chemical formula of water?",
        "expected": ["H2O"],
        "evaluation": "keywords",
    },
    {
        "id": "E03",
        "category": "easy",
        "query": "How many days are there in a leap year?",
        "expected": ["366"],
        "evaluation": "keywords",
    },
    {
        "id": "E04",
        "category": "easy",
        "query": "Which planet is known as the Red Planet?",
        "expected": ["Mars"],
        "evaluation": "keywords",
    },
    {
        "id": "E05",
        "category": "easy",
        "query": "What is the largest ocean on Earth?",
        "expected": ["Pacific"],
        "evaluation": "keywords",
    },
    {
        "id": "M01",
        "category": "moderate",
        "query": "Calculate 245 * 378.",
        "expected": ["92610"],
        "evaluation": "numeric",
    },
    {
        "id": "M02",
        "category": "moderate",
        "query": "Calculate 25% of 800.",
        "expected": ["200"],
        "evaluation": "numeric",
    },
    {
        "id": "M03",
        "category": "moderate",
        "query": (
            "Compare supervised and unsupervised learning "
            "with one example of each."
        ),
        "expected": [
            "labeled data",
            "unlabeled data",
            "examples of both approaches",
        ],
        "evaluation": "rubric",
    },
    {
        "id": "M04",
        "category": "moderate",
        "query": (
            "Explain the difference between a process "
            "and a thread in an operating system."
        ),
        "expected": [
            "separate process memory",
            "threads share process resources",
            "execution overhead",
        ],
        "evaluation": "rubric",
    },
    {
        "id": "M05",
        "category": "moderate",
        "query": (
            "According to the document, explain NeuroRoute "
            "model tiers and calculate 25% of 800."
        ),
        "expected": [
            "light model",
            "medium model",
            "heavy model",
            "200",
        ],
        "evaluation": "rubric",
    },
    {
        "id": "C01",
        "category": "complex",
        "query": (
            "Design and optimize a distributed banking "
            "architecture. Explain security, consistency, "
            "fault tolerance and scalability trade-offs."
        ),
        "expected": [
            "transaction consistency",
            "security controls",
            "fault tolerance",
            "scalability",
            "architecture trade-offs",
        ],
        "evaluation": "rubric",
    },
    {
        "id": "C02",
        "category": "complex",
        "query": (
            "Design and optimize a fault-tolerant distributed "
            "AI inference architecture with dynamic model "
            "selection, budget control and confidence evaluation."
        ),
        "expected": [
            "dynamic routing",
            "budget enforcement",
            "confidence evaluation",
            "fallback mechanisms",
            "fault tolerance",
        ],
        "evaluation": "rubric",
    },
    {
        "id": "C03",
        "category": "complex",
        "query": (
            "Analyze and design a scalable real-time "
            "fraud detection system. Explain its architecture, "
            "data pipeline, model monitoring and trade-offs."
        ),
        "expected": [
            "stream processing",
            "feature extraction",
            "fraud detection model",
            "monitoring",
            "latency and accuracy trade-offs",
        ],
        "evaluation": "rubric",
    },
    {
        "id": "C04",
        "category": "complex",
        "query": (
            "Design and optimize a retrieval augmented "
            "generation system. Explain indexing, retrieval, "
            "reranking, hallucination prevention and evaluation."
        ),
        "expected": [
            "document indexing",
            "retrieval",
            "reranking",
            "grounded generation",
            "evaluation metrics",
        ],
        "evaluation": "rubric",
    },
    {
        "id": "C05",
        "category": "complex",
        "query": (
            "Design and implement an architecture for adaptive "
            "multimodal AI inference supporting text, images "
            "and audio. Evaluate computational trade-offs."
        ),
        "expected": [
            "modality detection",
            "vision processing",
            "audio transcription",
            "adaptive routing",
            "computational trade-offs",
        ],
        "evaluation": "rubric",
    },
]


def get_dataset(mode="quick"):
    if mode == "full":
        return BENCHMARK_DATASET.copy()

    selected_ids = {
        "E01", "E02",
        "M01", "M05",
        "C01", "C02",
    }

    return [
        item for item in BENCHMARK_DATASET
        if item["id"] in selected_ids
    ]
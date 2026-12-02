
import networkx as nx

from core.multimodal_engine import MultimodalEngine


engine = MultimodalEngine()

tests = [
    {
        "name": "Image reasoning",
        "query": (
            "Read the image and solve "
            "the mathematical question shown."
        ),
        "file": "samples/sample_image.png"
    },
    {
        "name": "Image cache reuse",
        "query": (
            "Read the image and solve "
            "the mathematical question shown."
        ),
        "file": "samples/sample_image.png"
    },
    {
        "name": "Audio reasoning",
        "query": (
            "Summarize the audio and solve "
            "the spoken mathematical question."
        ),
        "file": "samples/sample_audio.wav"
    },
    {
        "name": "Audio cache reuse",
        "query": (
            "Summarize the audio and solve "
            "the spoken mathematical question."
        ),
        "file": "samples/sample_audio.wav"
    }
]


for test in tests:

    print("\n" + "=" * 60)

    print(test["name"])

    print("=" * 60)

    try:

        result = engine.process(
            query=test["query"],
            file_path=test["file"]
        )

        execution = result["execution"]

        media = result["multimodal"]

        assert nx.is_directed_acyclic_graph(
            result["graph"]
        )

        print("Modality:", media["modality"])

        print("Media model:", media["model"])

        print(
            "Extracted evidence:",
            media["extracted_evidence"]
        )

        print("Status:", execution["status"])

        print("Confidence:", execution["confidence"])

        print("Accepted:", execution["accepted"])

        print("Total tokens:", execution["total_tokens"])

        print("Media tokens:", media["media_tokens"])

        print(
            "New media calls:",
            media["new_media_calls"]
        )

        print(
            "Audio duration:",
            media["audio_duration_seconds"]
        )

        print(
            "Total latency:",
            result["total_latency_ms"],
            "ms"
        )

        print("Cache:", result["cache"])

        print("Budget:", execution["budget"])

        print("History:", result["history_status"])

        print("\n--- COMPUTATIONAL GRAPH ---")

        for source, target in result["graph"].edges():

            print(f"{source} -> {target}")

        print("\n--- FINAL ANSWER ---")

        print(execution["answer"])

        if execution["status"] == "completed":

            assert "200" in execution["answer"]

            print("ANSWER CHECK PASSED")

        else:

            print(
                "Execution not accepted:",
                execution.get("error")
            )

        if result["cache"]["hit"]:

            assert execution["total_tokens"] == 0

            assert media["new_media_calls"] == 0

            print("MULTIMODAL CACHE CHECK PASSED")

    except Exception as error:

        print("TEST ERROR:", str(error))


print("\nMULTIMODAL INTEGRATION TEST FINISHED")

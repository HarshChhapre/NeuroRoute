
import json

from tools.modality_detector import ModalityDetector
from providers.multimodal_provider import (
    MultimodalProvider
)
from tools.vision import VisionTool
from tools.audio import AudioTool


detector = ModalityDetector()

provider = MultimodalProvider()

vision = VisionTool(provider)

audio = AudioTool(provider)


print("\n--- TEXT MODALITY ---")

print(detector.detect())


print("\n--- IMAGE MODALITY ---")

image_info = detector.detect(
    "samples/sample_image.png"
)

print(image_info)


print("\n--- VISION INFERENCE ---")

image_result = vision.run(
    file_path=image_info["file_path"],
    query="Read the visible text in this image."
)

print(json.dumps(
    image_result,
    indent=4,
    default=str
))

assert image_result["status"] == "success"

assert image_result["answer"].strip()

print("VISION TEST PASSED")


print("\n--- AUDIO MODALITY ---")

audio_info = detector.detect(
    "samples/sample_audio.wav"
)

print(audio_info)


print("\n--- AUDIO TRANSCRIPTION ---")

audio_result = audio.run(
    audio_info["file_path"]
)

print(json.dumps(
    audio_result,
    indent=4,
    default=str
))

assert audio_result["status"] == "success"

assert audio_result["answer"].strip()

print("AUDIO TEST PASSED")

print("\nALL MULTIMODAL SMOKE TESTS PASSED")

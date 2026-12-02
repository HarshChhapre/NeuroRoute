
from pathlib import Path

from config import (
    SUPPORTED_IMAGE_FORMATS,
    SUPPORTED_AUDIO_FORMATS,
    MAX_IMAGE_SIZE_MB,
    MAX_AUDIO_SIZE_MB
)


class ModalityDetector:

    def detect(self, file_path=None):

        if file_path is None:

            return {
                "modality": "text",
                "file_path": None,
                "size_bytes": 0
            }

        path = Path(file_path).expanduser().resolve()

        if not path.is_file():

            raise FileNotFoundError(
                f"File not found: {path}"
            )

        extension = path.suffix.lower()

        size_bytes = path.stat().st_size

        size_mb = size_bytes / (1024 * 1024)

        if size_bytes == 0:

            raise ValueError("Input file is empty")

        if extension in SUPPORTED_IMAGE_FORMATS:

            modality = "image"

            if size_mb > MAX_IMAGE_SIZE_MB:

                raise ValueError(
                    "Image exceeds maximum file size"
                )

        elif extension in SUPPORTED_AUDIO_FORMATS:

            modality = "audio"

            if size_mb > MAX_AUDIO_SIZE_MB:

                raise ValueError(
                    "Audio exceeds maximum file size"
                )

        else:

            raise ValueError(
                f"Unsupported format: {extension}"
            )

        return {
            "modality": modality,
            "file_path": str(path),
            "file_name": path.name,
            "extension": extension,
            "size_bytes": size_bytes,
            "size_mb": round(size_mb, 3)
        }

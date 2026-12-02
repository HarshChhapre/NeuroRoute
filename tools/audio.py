from providers.multimodal_provider import (
    MultimodalProvider
)


class AudioTool:

    def __init__(self, provider=None):

        self.provider = (
            provider or MultimodalProvider()
        )

    def run(self, file_path):

        return self.provider.transcribe_audio(
            file_path=file_path
        )
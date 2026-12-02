from providers.multimodal_provider import (
    MultimodalProvider
)


class VisionTool:

    def __init__(self, provider=None):

        self.provider = (
            provider or MultimodalProvider()
        )

    def run(self, file_path, query):

        return self.provider.analyze_image(
            file_path=file_path,
            query=query
        )
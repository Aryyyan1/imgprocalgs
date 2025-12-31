"""
GenAI-based image processing algorithms
These classes demonstrate how Generative AI based features can be integrated into the existing image processing framework.
"""

from imgprocalgs.algorithms.base import BaseImageAlgorithm
from PIL import ImageEnhance


class GenAIImageEnhancer(BaseImageAlgorithm):
    def __init__(self, image_path: str, prompt: str | None = None):
        super().__init__(image_path)
        self.prompt = prompt

    def process(self, dest_path: str):
        width, height = self.get_size()

        self.output_image = self.image.image.copy()

        enhancer = ImageEnhance.Brightness(self.output_image)
        self.output_image = enhancer.enhance(1.2)

        enhancer = ImageEnhance.Contrast(self.output_image)
        self.output_image = enhancer.enhance(1.3)

        self.save(dest_path)


from PIL import ImageFilter, ImageEnhance

class GhibliStyleGenerator(BaseImageAlgorithm):
    def __init__(self, image_path: str, prompt: str | None = None):
        super().__init__(image_path)
        self.prompt = prompt

    def process(self, dest_path: str):
        # Start from the original image
        self.output_image = self.image.image.copy()

        # Soft blur for a hand-drawn look
        self.output_image = self.output_image.filter(
            ImageFilter.SMOOTH_MORE
        )

        # Boost color saturation slightly
        enhancer = ImageEnhance.Color(self.output_image)
        self.output_image = enhancer.enhance(1.4)

        # Slight brightness adjustment
        enhancer = ImageEnhance.Brightness(self.output_image)
        self.output_image = enhancer.enhance(1.1)

        self.save(dest_path)

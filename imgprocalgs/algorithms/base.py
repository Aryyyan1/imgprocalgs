"""
Base classes for image processing algorithms
->BaseImageAlgorithm: handles image loading, output creation, and saving
-> PixelWiseAlgorithm: template for pixel by pixel image transformations.
This design removes duplication and makes the system easily extensible
(like for GenAI-based algorithms).
"""


from abc import ABC, abstractmethod
from imgprocalgs.algorithms.utilities import Image
from PIL import Image as PillowImage

class BaseImageAlgorithm(ABC):
    def __init__(self, image_path: str):
        self.image = Image(image_path)
        self.output_image = None

    @abstractmethod
    def process(self, dest_path: str):
        pass

    def get_size(self):
        return self.image.get_size()

    def create_output_image(self, width: int, height: int):
        self.output_image = PillowImage.new("RGB", (width, height), "#000000")
        return self.output_image

    def save(self, dest_path: str):
        if self.output_image is None:
            raise ValueError("Output image has not been created.")
        self.output_image.save(dest_path)



class PixelWiseAlgorithm(BaseImageAlgorithm):
    def process(self, dest_path: str):
        width, height = self.get_size()
        output = self.create_output_image(width, height)
        output_pixels = output.load()

        for x in range(width):
            for y in range(height):
                output_pixels[x, y] = self.transform_pixel(
                    *self.image.pixels[x, y]
                )

        self.save(dest_path)

    @abstractmethod
    def transform_pixel(self, r, g, b):
        pass

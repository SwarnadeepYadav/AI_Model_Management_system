from exceptions.model_exceptions import InvalidModelDataError
from models.base_model import BaseModel

class ImageModel(BaseModel):

    def __init__(self, model_name):
        super().__init__(model_name, "Image")

    def train(self, data):
        # Accept a single path as string, convert it to a list
        if isinstance(data, str):
            data = [data.strip()] if data.strip() else []

        if not isinstance(data, list) or not data:
            raise InvalidModelDataError("Image model requires valid image data!")

        for image_path in data:
            if not image_path.lower().endswith((".jpg", ".jpeg", ".png")):
                raise InvalidModelDataError(
                    "Image model requires .jpg, .jpeg or .png file!"
                )

        self.complete_training(", ".join(data))
from exceptions.model_exceptions import InvalidModelDataError
from models.base_model import BaseModel

class TextModel(BaseModel):

    def __init__(self, model_name):
        super().__init__(model_name, "Text")

    def train(self, data):
        if not isinstance(data, str) or not data.strip():
            raise InvalidModelDataError("Text model requires valid text data!")

        self.complete_training(data)
import json
from pathlib import Path
from ui import show_box, show_created, show_error, show_loaded, show_saved

from exceptions.model_exceptions import (
    ModelAlreadyExistsError,
    ModelNotFoundError
)
from models.image_model import ImageModel
from models.text_model import TextModel
from ui import show_created, show_error, show_loaded, show_saved

class ModelManager:
    """Stores and manages all model objects."""

    def __init__(self):
        self.models = {}

    def add_model(self, model):
        if model.model_id in self.models:
            raise ModelAlreadyExistsError("Model already exists!")

        self.models[model.model_id] = model
        show_created(model)

    def get_model(self, model_id):
        if model_id not in self.models:
            raise ModelNotFoundError("Model not found!")

        return self.models[model_id]

    def show_all_models(self):
        if not self.models:
            show_error("No models available!")
            return

        for model in self.models.values():
            model.show_details()

    def train_model(self, model_id, data):
        model = self.get_model(model_id)
        model.train(data)
        
    def delete_model(self, model_id):
        model = self.get_model(model_id)
        del self.models[model_id]
        show_box("DELETED", f"Model '{model.model_name}' deleted!", "red")

    def save_models(self, file_path):
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        model_data = [model.to_dict() for model in self.models.values()]

        with path.open("w", encoding="utf-8") as file:
            json.dump(model_data, file, indent=4)

        show_saved(len(self.models))

    def load_models(self, file_path):
        path = Path(file_path)

        if not path.exists() or not path.read_text(encoding="utf-8").strip():
            return

        with path.open("r", encoding="utf-8") as file:
            model_data = json.load(file)

        model_classes = {
            "Text": TextModel,
            "Image": ImageModel
        }

        loaded_models = {}

        for item in model_data:
            model_type = item["model_type"]

            if model_type not in model_classes:
                raise ValueError("Unknown model type!")

            model = model_classes[model_type](item["model_name"])
            model.model_id = item["model_id"]
            model.status = item["status"]
            model.training_data = item.get("training_data")
            model.training_history = item.get("training_history", [])

            if model.model_id in loaded_models:
                raise ModelAlreadyExistsError("Duplicate model ID!")

            loaded_models[model.model_id] = model

        self.models = loaded_models
        show_loaded(len(self.models))
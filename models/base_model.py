import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from ui import show_box, show_training

class BaseModel(ABC):
    """Common structure for all model types."""

    def __init__(self, model_name, model_type):
        if not isinstance(model_name, str) or not model_name.strip():
            raise ValueError("Model name cannot be empty!")

        self.model_id = str(uuid.uuid4())[:8]
        self.model_name = model_name
        self.model_type = model_type
        self.status = "Not Trained"
        self.training_data = None
        self.training_history = []

    @abstractmethod
    def train(self, data):
        """Every child model must implement its own training."""
        pass

    def complete_training(self, data_text):
        """Save training result and show progress. Shared by all models."""
        self.training_data = data_text
        self.training_history.append({
            "data": data_text,
            "trained_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        self.status = "Trained"

        show_training(self.model_name, data_text, self.model_type)

    def show_details(self):
        lines = [
            f"Model ID   : {self.model_id}",
            f"Model Name : {self.model_name}",
            f"Model Type : {self.model_type}",
            f"Status     : {self.status}",
            f"Trained On : {self.training_data}",
            "Training History:",
        ]

        if not self.training_history:
            lines.append("  No training yet")

        for i, item in enumerate(self.training_history, start=1):
            lines.append(f"  {i}. [{item['trained_at']}] {item['data']}")

        show_box("MODEL DETAILS", "\n".join(lines))

    def to_dict(self):
        return {
            "model_id": self.model_id,
            "model_name": self.model_name,
            "model_type": self.model_type,
            "status": self.status,
            "training_data": self.training_data,
            "training_history": self.training_history
        }
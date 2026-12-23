from pathlib import Path

from exceptions.model_exceptions import ModelError
from manager.model_manager import ModelManager
from models.image_model import ImageModel
from models.text_model import TextModel
from ui import ask, get_choice, show_error, show_exit, show_menu

DATA_FILE = Path(__file__).parent / "data" / "models.json"

def main():
    manager = ModelManager()

    try:
        manager.load_models(DATA_FILE)
    except (OSError, ValueError, KeyError, ModelError) as error:
        show_error(f"Could not load saved models: {error}")

    while True:
        show_menu()
        choice = get_choice()

        try:
            if choice == "1":
                name = ask("Enter model name")
                manager.add_model(TextModel(name))

            elif choice == "2":
                name = ask("Enter model name")
                manager.add_model(ImageModel(name))

            elif choice == "3":
                manager.show_all_models()

            elif choice == "4":
                model_id = ask("Enter Model ID")
                model = manager.get_model(model_id)

                if isinstance(model, TextModel):
                    data = ask("Enter text data")

                elif isinstance(model, ImageModel):
                    raw_data = ask("Enter image paths separated by commas")
                    data = [item.strip() for item in raw_data.split(",") if item.strip()]

                manager.train_model(model_id, data)

            elif choice == "5":
                manager.save_models(DATA_FILE)

            elif choice == "6":
                model_id = ask("Enter Model ID to delete")
                manager.delete_model(model_id)

            elif choice == "7":
                manager.save_models(DATA_FILE)
                show_exit()
                break

            else:
                show_error("Invalid choice! Try again.")

        except (ValueError, ModelError) as error:
            show_error(str(error))

if __name__ == "__main__":
    main()
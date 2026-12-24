# AI Model Management System

A modular, Object-Oriented Python CLI application for creating, training, managing, and persisting AI model metadata (`Text` and `Image` models) with a rich, color-coded terminal interface.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Rich](https://img.shields.io/badge/UI-Rich%20CLI-magenta)
![OOP](https://img.shields.io/badge/Architecture-OOP%20%26%20Modular-green)

---

## Features

- **Create Models:** Instantiate `TextModel` and `ImageModel` objects with auto-generated 8-character UUIDs.
- **Polymorphic Training & Validation:**
  - **Text Models:** Validates non-empty string training data.
  - **Image Models:** Accepts single or comma-separated image paths and validates `.jpg`, `.jpeg`, and `.png` formats.
- **Training History Tracking:** Records every training run with timestamps (`YYYY-MM-DD HH:MM:SS`) and updates model status (`Not Trained` → `Trained`).
- **Persistent Storage (JSON):** Automatically loads saved models on startup and saves models to `data/models.json` on demand or exit.
- **Interactive Terminal UI:** Styled panels, prompts, error boxes, and animated progress bars powered by `rich`.
- **Custom Exception Handling:** Dedicated exception hierarchy (`ModelError`, `ModelNotFoundError`, `InvalidModelDataError`, `ModelAlreadyExistsError`).

---

## Technologies & Concepts Used

- **Language:** Python 3.10+
- **Libraries:**
  - `rich` — Terminal panels, colored prompts, and progress bars
  - Standard Library: `abc`, `uuid`, `json`, `datetime`, `pathlib`, `time`
- **OOP Principles:**
  - **Abstraction:** `BaseModel(ABC)` with `@abstractmethod train()`
  - **Inheritance & Polymorphism:** `TextModel` and `ImageModel` overriding `train()`
  - **Encapsulation & Separation of Concerns:** Separate layers for models, manager, exceptions, UI, and persistence

---

## Project Structure

```text
AI_Model_Management_System/
├── data/
│   └── models.json              # Persisted models and training history
├── exceptions/
│   ├── __init__.py
│   └── model_exceptions.py      # Custom exception classes
├── manager/
│   ├── __init__.py
│   └── model_manager.py         # CRUD operations & JSON persistence
├── models/
│   ├── __init__.py
│   ├── base_model.py            # Abstract BaseModel class
│   ├── text_model.py            # TextModel implementation
│   └── image_model.py           # ImageModel implementation
├── main.py                      # Application entry point & menu loop
├── ui.py                        # Rich terminal UI components
├── requirements.txt             # Project dependencies
└── .gitignore                   # Ignored cache/build files
```

---

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/SwarnadeepYadav/AI_Model_Management_system.git
cd AI_Model_Management_system
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python main.py
```

---

## Menu Options

1. **Create Text Model** — Register a new text-based AI model.
2. **Create Image Model** — Register a new image-based AI model.
3. **Show All Models** — Display all registered models, statuses, and training histories.
4. **Train Model** — Train a model by its ID with input validation and progress animation.
5. **Save Models** — Save all models to `data/models.json`.
6. **Delete Model** — Remove a model by its ID.
7. **Exit** — Automatically save models and exit safely.

---

## Author

**Swarnadeep Yadav**

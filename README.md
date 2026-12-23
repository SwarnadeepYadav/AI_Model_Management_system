# AI Model Management System

A command line project to create, train, view, delete and save AI models.
Built while learning Object Oriented Programming in Python.

## Features

- Create Text and Image models
- Train a model with validation
- View all models with training history
- Delete a model by ID
- Models are saved to a JSON file and loaded on startup
- Colored terminal UI using Rich

## Concepts Used

- Abstract class and inheritance
- Polymorphism, each model has its own train() method
- Custom exceptions
- JSON file handling
- Modular project structure

## Project Structure

- data/models.json : saved models
- exceptions/model_exceptions.py : custom errors
- manager/model_manager.py : stores and manages models
- models/base_model.py : common structure for all models
- models/text_model.py : text model
- models/image_model.py : image model
- ui.py : all terminal display code
- main.py : menu and program flow

## Menu Options

1. Create Text Model
2. Create Image Model
3. Show All Models
4. Train Model
5. Save Models
6. Delete Model
7. Exit

## How to Run

Step 1, install the dependency:

    pip install -r requirements.txt

Step 2, run the project:

    python main.py

## Author

Swarnadeep yadav

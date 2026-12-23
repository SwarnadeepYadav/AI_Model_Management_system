import time

from rich import print
from rich.panel import Panel
from rich.progress import Progress
from rich.prompt import Prompt
from rich.text import Text

# ---------- Core box function, used by all others ----------

def show_box(title, text, color="white"):
    print(Panel(Text(text), title=title, expand=False, border_style=color))

# ---------- Model related ----------

def show_created(model):
    text = f"""Model ID   : {model.model_id}
Model Name : {model.model_name}
Model Type : {model.model_type}
Status     : {model.status}"""
    show_box("MODEL CREATED", text, "green")

def show_training(model_name, data, model_type):
    print(f"\nTraining {model_type} Model: {model_name}")
    print(f"Training data: {data}")

    with Progress() as progress:
        task = progress.add_task(f"Processing {model_type.lower()} data...", total=100)
        while not progress.finished:
            progress.update(task, advance=5)
            time.sleep(0.05)

    print(f"[bold green]{model_type} model training completed![/bold green]")

# ---------- Status messages ----------

def show_saved(count):
    show_box("SAVED", f"{count} model(s) saved successfully!", "green")

def show_loaded(count):
    show_box("LOADED", f"{count} model(s) loaded successfully!", "cyan")

def show_error(message):
    show_box("ERROR", message, "red")

def show_exit():
    show_box("GOODBYE", "Thank you for using AI Model Management System!", "cyan")

# ---------- Menu ----------

def show_menu():
    text = """1. Create Text Model
2. Create Image Model
3. Show All Models
4. Train Model
5. Save Models
6. Delete Model
7. Exit"""
    show_box("AI MODEL MANAGEMENT SYSTEM", text, "magenta")

def get_choice():
    return Prompt.ask("[bold cyan]Enter your choice[/bold cyan]").strip()

def ask(question):
    return Prompt.ask(f"[bold cyan]{question}[/bold cyan]")
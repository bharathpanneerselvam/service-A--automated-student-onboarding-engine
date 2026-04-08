import time
import os
import shutil
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from app.validator import validate_file
from app.sender import send_data

class Handler(FileSystemEventHandler):

    def on_created(self, event):
        if event.src_path.endswith(".csv"):
            print("New file detected:", event.src_path)
            process(event.src_path)


def process(path):
    time.sleep(1)
    valid_data = validate_file(path)

    if valid_data:
        for batch in validate_file(path):
            send_data(batch)
        move(path, "data/processed")
    else:
        move(path, "data/rejected")


def move(src, dest):
    os.makedirs(dest, exist_ok=True)

    filename = os.path.basename(src)   
    destination = os.path.join(dest, filename)

    shutil.move(src, destination)

    print(f"Moved {filename} → {dest}")


def watch_folder(folder):
    observer = Observer()
    observer.schedule(Handler(), folder, recursive=False)
    observer.start()

    print("Watching:", folder)

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
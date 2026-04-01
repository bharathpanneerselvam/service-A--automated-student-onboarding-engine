from app.generator import generate_csv
from app.watcher import watch_folder
from app.watcher import process   # import this

if __name__ == "__main__":
    path = "data/input/students.csv"

    generate_csv(path, 50)

    process(path)

    watch_folder("data/input")
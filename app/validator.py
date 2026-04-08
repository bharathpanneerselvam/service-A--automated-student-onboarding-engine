import csv
from app.model import Student

def validate_file(path, chunk_size=10):
    with open(path) as f:
        reader = csv.DictReader(f)

        batch = []
        for row in reader:
            try:
                student = Student(**row)
                batch.append(student.dict())

                if len(batch) == chunk_size:
                    yield batch
                    batch = []

            except:
                continue

        if batch:
            yield batch
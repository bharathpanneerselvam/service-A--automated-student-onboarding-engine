import csv
from app.model import Student

def validate_file(path):
    valid = []
    rejected = []

    with open(path) as f:
        reader = csv.DictReader(f)

        for row in reader:
            try:
                student = Student(**row)
                valid.append(student.dict())
            except Exception as e:
                rejected.append(row)

    print(f"Valid: {len(valid)}, Rejected: {len(rejected)}")
    return valid
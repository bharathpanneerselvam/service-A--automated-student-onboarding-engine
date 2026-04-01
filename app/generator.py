import csv
from faker import Faker
import random

fake = Faker()

def generate_csv(path, count):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)

        writer.writerow(["student_id","first_name","last_name","email","gpa"])

        start=1
        end=count+start
        for i in range(start, end):
            writer.writerow([
                f"STU{i}",
                fake.first_name(),
                fake.last_name(),
                fake.email(),
                round(random.uniform(2,4),2)
            ])

    print("Generated:", path)
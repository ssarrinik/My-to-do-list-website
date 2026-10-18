import random
from faker import Faker
from main import app, db, Task


def seed_database(num_records=100):
    fake = Faker()

    # We use the app context just like when we ran db.create_all()
    with app.app_context():
        for _ in range(num_records):
            # Generate fake data for each column matching your table structure
            new_task = Task(
                title=fake.sentence(nb_words=4),
                description=fake.paragraph(nb_sentences=2),
                due_date=fake.date_time_between(start_date='now', end_date='+30d'),
                # The image shows 0 for completed, which maps to False in SQLAlchemy
                completed=random.choice([True, False]),
                # The image shows "low" as a string, so we pick from text options
                priority=random.choice(["low", "medium", "high"])
            )

            # Add each task to the database session
            db.session.add(new_task)

        # Commit all the new tasks to the database at once
        db.session.commit()
        print(f"Successfully added {num_records} fake tasks to the database!")

if __name__ == "__main__":
    seed_database()


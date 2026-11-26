import random
from faker import Faker
from main import app, db, Task


def seed_database(num_records=100, user_id=2):
    fake = Faker()

    with app.app_context():
        for _ in range(num_records):
            new_task = Task(
                title=fake.sentence(nb_words=4)[:100],
                description=fake.text(max_nb_chars=100),
                due_date=fake.date_time_between(start_date="now", end_date="+30d"),
                completed=random.choice([True, False]),
                priority=random.randint(1, 3),  # 1=low, 2=medium, 3=high
                time=fake.date_time_between(start_date="-30d", end_date="now"),
                user_id=user_id,
            )
            db.session.add(new_task)

        db.session.commit()
        print(f"Successfully added {num_records} fake tasks for user_id={user_id}!")


if __name__ == "__main__":
    seed_database(num_records=100, user_id=2)
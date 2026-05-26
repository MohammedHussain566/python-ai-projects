from faker import Faker
import pandas as pd

# Initialize Faker
fake = Faker()


def generate_user():
    """
    Generates a single fake user profile.
    """
    return {
        "Name": fake.name(),
        "Age": fake.random_int(min=18, max=60),
        "Occupation": fake.job(),
        "Hobby": fake.word().capitalize()
    }


def generate_users(count=10):
    """
    Generates multiple user profiles.
    """
    users = []

    for _ in range(count):
        users.append(generate_user())

    return users


def save_to_csv(users, filename="users.csv"):
    """
    Saves user data to CSV file.
    """
    df = pd.DataFrame(users)
    df.to_csv(filename, index=False)

    print(f"\n✅ Data successfully saved to {filename}")


def main():
    print("\n===== DUMMY DATA GENERATOR =====\n")

    users = generate_users(10)

    print("Generated Users:\n")

    for user in users:
        print(user)

    save_to_csv(users)


if __name__ == "__main__":
    main()
import pandas as pd


def clean_data(input_file, output_file):
    """
    Cleans messy CSV data.
    """

    # Read CSV file
    df = pd.read_csv(input_file)

    print("\n===== ORIGINAL DATA =====\n")
    print(df)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing Age values with average age
    average_age = df["Age"].mean()
    df["Age"] = df["Age"].fillna(round(average_age))

    # Convert emails to lowercase
    df["Email"] = df["Email"].str.lower()

    print("\n===== CLEANED DATA =====\n")
    print(df)

    # Save cleaned data
    df.to_csv(output_file, index=False)

    print(f"\n✅ Cleaned data saved to {output_file}")


def main():
    clean_data("messy_data.csv", "cleaned_data.csv")


if __name__ == "__main__":
    main()
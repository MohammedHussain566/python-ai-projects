import re


def redact_pii(text):
    """
    Redacts emails, phone numbers, and names from text.
    """

    # Redact emails
    text = re.sub(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        '[REDACTED EMAIL]',
        text
    )

    # Redact phone numbers
    text = re.sub(
        r'\b\d{10}\b',
        '[REDACTED PHONE]',
        text
    )

    # Redact names (basic examples)
    names = [
        "Mohammed Hussain",
        "Raj Kumar"
    ]

    for name in names:
        text = re.sub(re.escape(name), '[REDACTED NAME]', text)

    return text


def read_file(filename):
    """
    Reads text from a file.
    """
    with open(filename, 'r') as file:
        return file.read()


def main():
    print("\n===== PII REDACTOR =====\n")

    try:
        original_text = read_file("simple.txt")

        print("----- ORIGINAL TEXT -----\n")
        print(original_text)

        redacted_text = redact_pii(original_text)

        print("\n----- REDACTED TEXT -----\n")
        print(redacted_text)

    except FileNotFoundError:
        print("Error: simple.txt file not found.")


if __name__ == "__main__":
    main()
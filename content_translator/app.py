from deep_translator import GoogleTranslator


def translate_text(text):
    """
    Translates English text to Spanish.
    """

    translated = GoogleTranslator(
        source='english',
        target='spanish'
    ).translate(text)

    return translated


def main():

    print("\n===== CONTENT TRANSLATOR =====\n")

    text = input("Enter English text: ")

    translated_text = translate_text(text)

    print("\n===== TRANSLATED TEXT =====\n")
    print(translated_text)


if __name__ == "__main__":
    main()
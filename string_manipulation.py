
# Student Name: Ayden Suarez
# Course: CMP 131
# Week: 12
# Lab: 1
# Assignment: String Manipulation
# Date: December 9, 2026

def main():
    print("=" * 45)
    print("       STRING MANIPULATION PROGRAM")
    print("=" * 45)

    while True:
        original_string = input("\nEnter a sentence or phrase: ")
        if original_string.strip() == "":
            print("Error: You must enter a valid sentence or phrase.")
        else:
            break
    stripped_string = original_string.strip()

    print("\nSTRING CLEANUP")
    print("-" * 30)
    print(f'Original string: "{original_string}"')
    print(f'Stripped string: "{stripped_string}"')

    print("\nSTRING INFORMATION")
    print("-" * 30)
    print(f"First character: {stripped_string[0]}")
    print(f"Last character: {stripped_string[-1]}")
    print(f"Number of characters: {len(stripped_string)}")
    print("\nSTRING SLICES")
    print("-" * 30)
    print(f"First five characters: {stripped_string[:5]}")
    print(f"Last five characters: {stripped_string[-5:]}")
    print(f"Characters from index 2 through 6: {stripped_string[2:7]}")
  
    print("\nLETTER CASE")
    print("-" * 30)
    print(f"Uppercase: {stripped_string.upper()}")
    print(f"Lowercase: {stripped_string.lower()}")

    print("\nSTRING REPLACEMENT")
    print("-" * 30)

    text_to_replace = input("Enter the text you want to replace: ")
    replacement_text = input("Enter the new replacement text: ")

    modified_string = stripped_string.replace(text_to_replace, replacement_text )

    print(f"\nOriginal string: {stripped_string}")
    print(f"Modified string: {modified_string}")

    if text_to_replace not in stripped_string:
        print("No matching text was found. The string remains unchanged.")
    words = stripped_string.split()
    print("\nWORDS")
    print("-" * 30)
    print(f"Word list: {words}")
    print(f"Number of words: {len(words)}")

    print("\nINDIVIDUAL WORDS")
    print("-" * 30)

    for index, word in enumerate(words, start=1):
        print(f"Word {index}: {word}")

    print("\n" + "=" * 45)
    print("String manipulation completed successfully!")
    print("=" * 45)

# Call main() to begin the program
if name == "main":
    main()

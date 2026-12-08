file_name = input("Enter the name of the file to read: ")
try:
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()

    num_lines = len(content.splitlines())
    num_characters = len(content)
    num_words = len(content.split())

    print(f"Number of lines: {num_lines}")
    print(f"Number of characters: {num_characters}")
    print(f"Number of words: {num_words}")

except FileNotFoundError:
    print(f"Error: The file '{file_name}' was not found.")
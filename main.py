import re

# reading the text file
def read_text_file(file_path):
    with open(file_path, 'r') as file:
        return file.read()

# main section
def main():
    text_file = read_text_file("poem.txt")
    #reqex to see split the original text block into an array
    text_array = [word for word in re.split(r'[\s;,!\-\.]+', text_file) if word]
    print(text_file)
    print(text_array)


if __name__ == "__main__":
    main()

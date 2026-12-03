
# reading the text file
def read_text_file(file_path):
    with open(file_path, 'r') as file:
        return file.read()

# main section
def main():
    text_file = read_text_file("poem.txt")
    print(text_file)


if __name__ == "__main__":
    main()

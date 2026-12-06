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

    # while loop to loop through the inputs of the user and goes until the user finished the poem
    index = 0
    max_index = 0
    current_index = 0

    while index < len(text_array):
        expected_word = text_array[index]
        user_input = input(f"Word {index + 1}/{len(text_array)}: ")

        if user_input.lower() == expected_word.lower():
            print("Correct, next word")
            index += 1
            current_index += 1

            #if the current index is greater then the max, we update the max
            if current_index > max_index:
                max_index = current_index

        elif user_input.lower() == "exit":
            print("You did good, here is where you understood")
            for i in range(max_index):
                print(text_array[i], end=" ")

            print()
            return

        else:
            print(f"Incorrect, starting over\nWord was: <{expected_word}>")
            index = 0
            current_index = 0

    print("You got the whole poem")


if __name__ == "__main__":
    main()

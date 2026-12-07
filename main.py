import re

# reading the text file
def read_text_file(file_path):
    with open(file_path, 'r') as file:
        return file.read()

def edit_distance(word_one, word_two):
    word_one = word_one.lower()
    word_two = word_two.lower()

    rows = len(word_one) + 1
    columns = len(word_two) + 1

    distances = [[0 for _ in range(columns)] for _ in range(rows)]

    for i in range(rows):
        distances[i][0] = i

    for j in range(columns):
        distances[0][j] = j

    for i in range(1, rows):
        for j in range(1, columns):
            if word_one[i - 1] == word_two[j - 1]:
                cost = 0
            else:
                cost = 1

            distances[i][j] = min(
                distances[i - 1][j] + 1,
                distances[i][j - 1] + 1,
                distances[i - 1][j - 1] + cost
            )

    return distances[-1][-1]


def close_enough(user_word, expected_word):
    distance = edit_distance(user_word, expected_word)

    if len(expected_word) <= 4:
        return distance <= 1

    return distance <= 2

def practice_point(check : bool, word: str, text_array: list):
    if check:
        stoping_point = word

        start_index = text_array.index(stoping_point) + 1
        poem = text_array[start_index:]
        return poem
    return text_array

# main section
def main():
    text_file = read_text_file("poem.txt")

    #reqex to see split the original text block into an array
    text_array = [word for word in re.split(r'[\s;,!\-\.]+', text_file) if word]

    #this is what I already memorized; anything before this word gets excluded from the practice
    poem = practice_point(False, "behind", text_array)

    # while loop to loop through the inputs of the user and goes until the user finished the poem
    index = 0
    max_index = 0
    current_index = 0

    while index < len(poem):
        expected_word = poem[index]
        user_input = input(f"Word {index + 1}/{len(poem)}: ")

        if close_enough(user_input, expected_word):
            if user_input.lower() == expected_word.lower():
                print("Correct, next word")
            else:
                print(f"Close enough, next word. Expected: <{expected_word}>")

            index += 1
            current_index += 1

            # if the current index is greater than the max, we update the max
            if current_index > max_index:
                max_index = current_index

        elif user_input.lower() == "exit":
            print("You did good, here is where you understood")
            for i in range(max_index):
                print(poem[i], end=" ")
            return

        else:
            print(f"Incorrect word, word is: <{poem[index]}>")
            index = 0
            current_index = 0

    print("You got the whole poem")


if __name__ == "__main__":
    main()

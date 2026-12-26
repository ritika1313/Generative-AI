# Taking any string from the user to performing all the operation
word = input("Enter your choice any word: ")

# making the function to make the first letter capital
def capital_word():
    return word.capitalize()

# making the function to make the input reverse
def reverse_word():
    return word[::-1]

# making the function to calculating the len of the input
def calculate_word():
    return len(word)
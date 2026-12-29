
import numpy as np

# 1. LOWER - Converts all letters into lowercase
name = np.array(["Binod", "SaroJ", "BijAya", "MansiH", "CharLie"])

print("Lowercase:", np.char.lower(name))

# 2. UPPER - Converts all letters into uppercase
print("Uppercase:", np.char.upper(name))

# 3. LOWER using index
print("Lowercase with index:", np.char.lower(name[4]))

# 4. UPPER using index
print("Uppercase with index:", np.char.upper(name[4]))


# 5. CAPITALIZE - Makes the first letter uppercase
# and the remaining letters lowercase
capitalize_first_letter = np.array(["hello", "world"])

print("First letter capitalized:",np.char.capitalize(capitalize_first_letter))


# 6. ADD - Combines two strings element by element
first_name = np.array(["Binod", "Saroj", "Manish", "Bijaya"])
middle_name = np.array(["Kumar", "Kumar", "Kumar", "Kumar"])
last_name = np.array(["Shrestha", "Shrestha", "Shrestha", "Shrestha"])

add_first_middle = np.char.add(first_name, " ")
add_space = np.char.add(add_first_middle, middle_name)

print("First and middle name:", add_space)

combined_fm_last = np.char.add(add_space, " ")
final_output = np.char.add(combined_fm_last, last_name)

print("Full names:", final_output)


# 7. MULTIPLY - Repeats strings multiple times
words = np.array(["Binod", "Kumar", "Shrestha"])

words_multiply = np.char.multiply(words, 5)

print("Multiply:", words_multiply)


# 8. MULTIPLY using index
words_index = np.array(["Binod", "Kumar", "Shrestha"])

words_multiply_index = np.char.multiply(words_index[1], 5)

print("Multiply with index:", words_multiply_index)


# 9. CENTER - Places strings in the centre of a specified width
word_center = np.array(["Binod", "Kumar", "Shrestha"])

center_space = np.char.center(word_center, 11, fillchar="-")

print("Center:", center_space)


# 10. SPLIT - Splits strings into separate words
words_split = np.array([
    "Binod Kumar Shrestha",
    "Saroj Kumar Shrestha"
])

words_split_start = np.char.split(words_split)

print("Split:", words_split_start)


# 11. STRIP - Removes spaces from the beginning and end
space_strip = np.array([
    "  binod  ",
    "   shrestha   "
])

print("Strip:", np.char.strip(space_strip))


# 12. REPLACE - Replaces one string with another
words_replace = np.array([
    "I am demotivated",
    "I am always demotivated"
])

print("Replace:",np.char.replace(words_replace, "demotivated", "motivated"))


# 13. FIND - Finds the starting index of a substring
find_letter = np.array([
    "shresthabinod334@gmail.com",
    "binodshrestha.ca@gmail.com",
    "binodshrestha3340@gmail.com"
])

find_letter_start = np.char.find(find_letter, "shres")

print("Find:", find_letter_start)

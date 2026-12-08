
def count_characters(s):
    frequency = {}

    for char in s:
        frequency[char] = frequency.get(char, 0) + 1

    return frequency


text = input("Enter a string: ")
result = count_characters(text)

for char, count in result.items():
    print(char, ":", count)

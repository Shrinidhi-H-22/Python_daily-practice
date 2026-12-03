
def find_duplicates(numbers):
    seen = set()
    duplicates = []

    for number in numbers:
        if number in seen:
            if number not in duplicates:
                duplicates.append(number)
        else:
            seen.add(number)

    return duplicates


numbers = input("Enter numbers separated by commas: ")

number_list = [int(num.strip()) for num in numbers.split(",")]

result = find_duplicates(number_list)

if result:
    print("Duplicate elements:", result)
else:
    print("No duplicate elements found.")

my_list = ["apple", 5, "banana", 5, 2, "apple", 2, 2, "orange", 5]

frequency = {}

for item in my_list:
    if item in frequency:
        frequency[item] = frequency[item] + 1
    else:
        frequency[item] = 1

print(frequency)
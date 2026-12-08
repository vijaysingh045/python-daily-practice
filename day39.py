numbers = [10, 20, 30, 10, 20, 10, 40, 30]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] = frequency[num] + 1
    else:
        frequency[num] = 1

max_count = 0
max_num = 0

for num in frequency:
    if frequency[num] > max_count:
        max_count = frequency[num]
        max_num = num

print("Most frequent number:", max_num)
print("Frequency:", max_count)
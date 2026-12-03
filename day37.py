numbers = [10, 25, 45, 80, 60, 80, 35]

largest = float('-inf')
second_largest = float('-inf')
for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num

    elif num > second_largest and num != largest:
        second_largest = num
print("Largest number:", largest)
print("Second largest number:", second_largest)
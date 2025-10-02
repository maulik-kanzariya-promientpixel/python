numbers = [1, 2, 3, 2, 1]

i = 0
while i < len(numbers):
    j = i + 1
    while j < len(numbers):
        if numbers[i] == numbers[j]:
            numbers.pop(j) 
        else:
            j += 1
    i += 1

print(numbers)
numbers = [1,2,3,4,2,4]

duplicates = [num for num in numbers if numbers.count(num) > 1 ]

print(duplicates)


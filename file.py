#Find the second-largest number without using sort() or max()

numbers = [25, 12, 45, 30, 18, 50, 42] 
largest = numbers[0]
second_largest = numbers[0]
for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num
print("Second largest number:", second_largest)



#Remove duplicate values without using set(), while preserving the original order. 

numbers = [10, 20, 10, 30, 20, 40, 30, 50]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)
print(unique)


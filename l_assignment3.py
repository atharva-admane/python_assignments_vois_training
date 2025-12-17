nums = [10, 45, 23, 67, 89, 67]
largest = second_largest = float('-inf')
for n in nums:
    if n > largest:
        second_largest = largest
        largest = n
    elif n>second_largest and n != largest:
        second_largest = n
print(second_largest)
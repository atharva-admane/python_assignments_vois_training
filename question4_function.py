def average(numbers):
    total=0
    for n in numbers:
        total+=n
    return total/len(numbers)
result=average([1,2,3,4,5,6,7,8,9])
print("average:",result)
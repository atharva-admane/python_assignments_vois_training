def even_numbers(n):
    even_list=[]
    for value in n:
        if value%2==0:
            even_list.append(value)
    return even_list
nums=[1,2,3,4,5,6,7,8,9,10]
output=even_numbers(nums)
print("even numbers:",output)

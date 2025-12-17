nums=[1,2,3,2,4,1,5]
unique_list=[]

for n in nums:
    if n not in unique_list:
        unique_list.append(n)
print(unique_list)
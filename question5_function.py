def common_ele(list1,list2):
    common=[]

    for i in list1:
        if i in list2 and i not in common:
            common.append(i)
    return common
list1=[1,2,3,4,5,6,7,8,9]
list2=[6,7,8,9,10,11,12]

result=common_ele(list1,list2)
print("common elements:",result)
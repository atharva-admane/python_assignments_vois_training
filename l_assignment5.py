import copy
original=[[1,2],[3,4],[5,6],[7,8]]
shallow=copy.deepcopy(original)
deep=copy.deepcopy(original)
original[0][0]=99

print(original)
print(shallow)
print(deep)
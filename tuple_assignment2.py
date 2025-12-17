list_tuple=[("a",1),("b",2),("c",3)]
dictionary={}
for item in list_tuple:
    dictionary[item[0]]=item[1]

print(dictionary)
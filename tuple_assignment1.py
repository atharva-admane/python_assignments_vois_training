t=(10, 20, 33, 7, 34)
maximum=t[0]
minimum=t[0]

for num in t:
    if num>maximum:
        maximum=num
    if num<minimum:
        minimum=num
print(maximum)
print(minimum)
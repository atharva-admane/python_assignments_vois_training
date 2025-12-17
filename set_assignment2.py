A={10,20,30,40,50}
B={40,50,60,70,80}

common=A&B
A=A-common
B=B-common
print("Set A after removing common elements:",A)
print("Set B after removing common elements:",B)
#question 1
file=open("students.txt","w")
file.write("1, atharv,CS\n")
file.write("2, yash,ECE\n")
file.write("3, jay,IT\n")
file.close()
print("students record")

#question2
file=open("students.txt","r")
content=file.read()
print(content)
file.close()

#question3
file = open("students.txt","a")
file.write("4, xyz,CS\n")
file.close()
print("new record added")

#question4
file = open("students.txt","r")
count=0
for line in file:
    count+=1
file.close()
print("no of records:",count)

#question5
search_name=input("enter name: ")
file=open("students.txt","r")
found=False

for line in file:
    if search_name.lower()in line.lower():
        print("student name found: ")
        print(line)
        found=True
        break
file.close()
if not found:
    print("student name not found")
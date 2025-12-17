s=input("Enter a string: ")
vowels=0
consonants=0
digits=0
specials=0

for ch in s:
    if ch.lower() in "aeiou":
        vowels+=1
    elif ch.isalpha():
        consonants+=1
    elif ch.isdigit():
        digits+=1
    else:
        specials+=1

print("vowels:",vowels)
print("consonants:",consonants)
print("digits:",digits)
print("special characters: ",specials)
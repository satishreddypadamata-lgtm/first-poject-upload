ch = input("Enter a character: ")

if len(ch) != 1:
    print("Enter only one character")

elif ch.isupper():
    print("Uppercase Letter")

elif ch.islower():
    print("Lowercase Letter")

elif ch.isdigit():
    print("Digit")

else:
    print("Special Character")
    
secret =int(input("enter a secret number:"))
while True:
    num = int(input("Guess the number: "))
    if num == secret:
        print("Correct! You won.")
        break
    else:
        print("Wrong guess! Try again.")
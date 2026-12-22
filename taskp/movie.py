print("----- MOVIE TICKET BOOKING -----")
print("\nAvailable Movies:")
print("1. Pushpa 2")
print("2. Devara")
print("3. Salaar")
movie = int(input("Select Movie (1-3): "))
if movie == 1:
    movie_name = "Pushpa 2"
elif movie == 2:
    movie_name = "Devara"
elif movie == 3:
    movie_name = "Salaar"
else:
    movie_name = "No movie"
if movie_name == "No movie":
    print("Invalid Movie Selection")
else:
    tickets = int(input("Enter ticket quantity: "))
    print("\nSeat Categories:")
    print("1. Normal - Rs. 150")
    print("2. Premium - Rs. 200")
    print("3. VIP - Rs. 300")
    seat = int(input("Select seat category (1-3): "))
    if seat == 1:
        price = 150
        category = "Normal"
    elif seat == 2:
        price = 200
        category = "Premium"
    elif seat == 3:
        price = 300
        category = "VIP"
    else:
        price = 0
        category = ""
    if tickets <= 0 or price == 0:
        print("Invalid Ticket Quantity or Seat Category")
    else:
        total = tickets * price
        print("\n----- BOOKING DETAILS -----")
        print("Movie Name:", movie_name)
        print("Seat Category:", category)
        print("Number of Tickets:", tickets)
        print("Price per Ticket: Rs.", price)
        print("Total Amount: Rs.", total)
        print("Booking Successful!")

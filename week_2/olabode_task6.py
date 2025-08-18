#
empty = set()

print("Please enter your 5 favorite fruits:")
f1 = input("first fruit:")
f2 =input("input second fruit")
f3 = input("input third fruit:")
f4 = input('input fouth fruit')
f5 = input("fifth fruit:")
allf =( f1,f2,f3,f4,f5)
empty = set(allf)
print(empty)
# Unique Name Collector

print("Enter the names of people attending the seminar.")
print("Type 'done' when you finish.\n")

# Using a set to store unique names
attendees = set()

while True:
    name = input("Enter name (or 'done' to finish): ").strip()
    if name.lower() == 'done':
        break
    if name == '':
        print("Empty input! Please enter a valid name.")
        continue
    if name in attendees:
        print(f"{name} is already in the list.")
    else:
        attendees.add(name)
        print(f"{name} added.")

# Display names sorted alphabetically
print("\nAttendees (alphabetical order):")
for name in sorted(attendees):
    print(name)

#3
# Initialize the set with seat numbers 1 to 50
seats = set(range(1, 51))

# Function to simulate booking a seat
def book_seat(seat_number):
    if seat_number in seats:
        seats.remove(seat_number)
        print(f"Seat {seat_number} booked successfully.")
        print(f"Remaining seats: {seats}")
    else:
        print(f"Seat {seat_number} is already booked or invalid.")

# Main loop to handle bookings
while seats:
    try:
        seat_to_book = int(input("Enter the seat number to book (or type 'quit' to exit): "))
        book_seat(seat_to_book)
    except ValueError:
        print("Invalid input. Please enter a number or 'quit'.")

print("All seats are booked!")
#4
# Unique Voters Registration System

print("Enter voter names to register. Type 'done' to finish.\n")

voters = set()

while True:
    name = input("Enter voter name (or 'done' to finish): ").strip()
    
    if name.lower() == 'done':
        break
    
    if name == '':
        print("Empty input! Please enter a valid name.")
        continue
    
    if name in voters:
        print(f"Warning: '{name}' is already registered!")
    else:
        voters.add(name)
        print(f"'{name}' registered successfully.")

print(f"\nTotal unique voters registered: {len(voters)}")

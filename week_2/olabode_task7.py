#task 1
name = input("Enter student's name: ")
age = int(input("Enter student's age: "))
gender = input("Enter student's gender: ")
courses = input("Enter courses (separated by commas): ").split(',')
courses = [course.strip() for course in courses]
student_data = {}
student_data['Name'] = name
student_data['Age'] = age
student_data['Gender'] = gender
student_data['Courses'] = courses

# Displaying bio-data neatly using escape sequences
print("\n\t--- Student Bio Data ---")
print(f"\tName    : {student_data['Name']}")
print(f"\tAge     : {student_data['Age']}")
print(f"\tGender  : {student_data['Gender']}")
print("\tCourses :")

# Printing each course on a new line with tab
for i, course in enumerate(student_data['Courses'], start=1):
    print(f"\t  {i}. {course}")
#task 2
# # Super Market Price List

# Predefined list of items
items = ["Milk", "Bread", "Eggs", "Cheese", "Butter"]

# Empty dictionary to store item:price pairs
price_list = {}

# Collecting prices from the user
print("Enter the prices for the following items:")

for item in items:
    while True:
        price = input(f"Price of {item}: ")
        if price.replace('.', '', 1).isdigit():
            price_list[item] = float(price)  # Convert to float
            break
        else:
            print("Invalid input. Please enter a numeric value.")

# Displaying all items and their prices
print("\n\t--- Super Market Price List ---")
for item, price in price_list.items():
    print(f"\t{item}: ${price:.2f}")

# Displaying available items using .keys()
print("\nAvailable items to update:", ', '.join(price_list.keys()))

# Asking user to update a price
item_to_update = input("Enter the name of the item to update price: ").strip()

# Input validation
if item_to_update in price_list.keys():
    while True:
        new_price = input(f"Enter the new price for {item_to_update}: ")
        if new_price.replace('.', '', 1).isdigit():
            price_list.update({item_to_update: float(new_price)})
            print(f"{item_to_update} price updated successfully.\n")
            break
        else:
            print("Invalid input. Please enter a numeric value.")
else:
    print("Item not found in the price list.")

# Display updated price list
print("\n\t--- Updated Price List ---")
for item, price in price_list.items():
    print(f"\t{item}: ${price:.2f}")
#3
# Tuple of days
days_of_week = ("Monday", "Wednesday", "Friday")

# Collecting user activities for the 3 specific days
print("Enter an activity for each of the following days:")

activities = []
for day in days_of_week:
    activity = input(f"What is your activity on {day}? ")
    activities.append(activity)

# Pairing days and activities using zip() and dictionary comprehension
schedule = {day: activity for day, activity in zip(days_of_week, activities)}

# Displaying the result
print("\n\t--- Your Weekly Activities ---")
for day, activity in schedule.items():
    print(f"\t{day}: {activity}")
#4
# Ask user to enter names
user_input = input("Enter three names separated by commas: ")

# Split by commas and strip spaces
name_list = [name.strip() for name in user_input.split(",")]

# Convert to a set to remove duplicates
unique_names = set(name_list)

# Create dictionary with name: length using dictionary comprehension
name_lengths = {name: len(name) for name in unique_names}

# Display the result
print("\n\t--- Registered Members ---")
for name, length in name_lengths.items():
    print(f"\t{name} (Length: {length})")
#5
# Ask user to enter names
user_input = input("Enter three names separated by commas: ")

# Split by commas and strip spaces
name_list = [name.strip() for name in user_input.split(",")]

# Convert to a set to remove duplicates
unique_names = set(name_list)

# Create dictionary with name: length using dictionary comprehension
name_lengths = {name: len(name) for name in unique_names}

# Display the result
print("\n\t--- Registered Members ---")
for name, length in name_lengths.items():
    print(f"\t{name} (Length: {length})")
   


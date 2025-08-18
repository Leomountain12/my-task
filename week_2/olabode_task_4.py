#task 1
# question = input("dear use kindly input your favourite quote:")
# tittle = question.title()
# print(f"\"{tittle}\"")
#task2
# empty = []
# item1 = input("Dear client kindly enyter your first item")
# item2 = input("input item 2:")
# item3 = input("enter item 3")
# empty.append(item1)
# empty.append(item2)
# empty.append(item3)
# comas = (",".join(empty))
# print(str(empty))
#task 3
# sentence = input("dear client kindly tell us how you spend your lasst holiday;")
# splt = sentence.split()
# print(splt)
#task4
# empty = []
# client =input("Dear customer kindly input 5 name enter 1 to proceed:")
# one = input('input first name:')
# second = input('input second name:')
# third = input('input third name:')
# fourth = input('input fourth name:')
# fifth = input('input fifth name:')
# empty.append(one)
# empty.append(second)
# empty.append(third)
# empty.append(fourth)
# empty.append(fifth)
# one.lower()
# second.lower()
# third.lower()
# fourth.lower()
# fifth.lower()
# space = (" ".join(empty))

# print(space)
# #task 5
# student_names = []
# student_scores = []
# Ask the user to enter three items for their shopping list
item1 = input("Enter the first item for your shopping list: ")
item2 = input("Enter the second item for your shopping list: ")
item3 = input("Enter the third item for your shopping list: ")

# Store the items in a tuple
shopping_list = (item1, item2, item3)

# Convert the tuple to a list
shopping_list_list = list(shopping_list)

# Ask for two more items to add
item4 = input("Enter a fourth item to add: ")
item5 = input("Enter a fifth item to add: ")

# Add the new items to the list
shopping_list_list.append(item4)
shopping_list_list.append(item5)

# Convert the list back to a tuple
shopping_list = tuple(shopping_list_list)

# Print the updated list using join() with " | "
print("\nUpdated Shopping List:")
print(" | ".join(shopping_list))


#task6
word = input("Dear userskindly input awords")
print(f"words :{len(word)}")
if word.isupper():
    print('the words is all uppercase')
elif word.islower():
    print("the word is all lowercase")
elif word.istitle():
    print("The word is in title case.")       
else:
    print("The word is a mix of cases or does not fit standard casing rules.")
reversed_word = word[::-1]
print(f"Reversed word: {reversed_word}")





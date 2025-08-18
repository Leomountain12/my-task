#tuples
#creating tupple
#1.using parenthese()
# Example 1: tuple with multiple items
fruits = ("apple", "banana", "cherry")
print(fruits)  # ('apple', 'banana', 'cherry')
#2without parenthless
numbers = 1, 2, 3
print(numbers)  # (1, 2, 3)
#3.single-item tuple (must include comas)
single_item = ("apple",)
print(single_item)       # ('apple',)
print(type(single_item)) # <class 'tuple'>
#4.using tuple ()construction
fruits_list = ["apple", "banana", "cherry"]
fruits_tuple = tuple(fruits_list)
print(fruits_tuple)  # ('apple', 'banana', 'cherry')
#characteristics of tupple
# Ordered
colors = ("red", "green", "blue")
print(colors[0])  # red
# Immutable ( uncomment and run. This will cause an error)
# colors[1] = "yellow"  #  TypeError
# # Allow duplicates
numbers = (1, 2, 2, 3)
print(numbers*2)  # (1, 2, 2, 3)
# Mixed data types
mixed = ("apple", 3, True, 5.6)
print(mixed)  # ('apple', 3, True, 5.6)
# Nested tuples
nested = (("a", "b"), (1, 2))
print(nested)  # (('a', 'b'), (1, 2))
#tuple operation
# 1. Indexing

fruits = ("apple", "banana", "cherry")
print(fruits[1])   # banana
print(fruits[-1])  # cherry
# 2. Slicing

print(fruits[0:2])   # ('apple', 'banana')
print(fruits[::-1])  # ('cherry', 'banana', 'apple')
# 3. Concatenation
tuple1 = (1, 2)
tuple2 = (3, 4)
result = tuple1 + tuple2
print(result)  # (1, 2, 3, 4)
# 4. Repetition
nums = (1, 2)
print(nums * 3)  # (1, 2, 1, 2, 1, 2)
# 5. Membership

fruits = ("apple", "banana", "cherry")
print("banana" in fruits)  # True
print("grape" not in fruits)  # True
# 6. Iteration
for fruit in fruits:
    print(fruit)
#1.unpacking tuple
# dont count() and dot index()
numbers = (1, 2, 2, 3, 4)
print(numbers.count(2))  # 2  (counts occurrences of 2)
print(numbers.index(3))  # 3  (position of first occurrence of 3)    
#converting between list and tuple
# Tuple to List
t = (1, 2, 3)
lst = list(t)
lst.append(4)
print(lst)  # [1, 2, 3, 4]
# List back to Tuple
t = tuple(lst)
print(t)  # (1, 2, 3, 4)
nums = (4, 1, 7, 3)

print(len(nums))   # 4
print(max(nums))   # 7
print(min(nums))   # 1
print(sum(nums))   # 15


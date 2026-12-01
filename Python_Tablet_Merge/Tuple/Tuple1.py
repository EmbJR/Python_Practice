# Create a sample Python tuple
fruits = ("apple", "banana", "cherry")

print("Tuple:", fruits)
print("First item:", fruits[0])
print("Last item:", fruits[-1])
print("Tuple slice:", fruits[0:2])

# Unpacking a tuple
first, second, third = fruits
print("Unpacked values:", first, second, third)

# Tuples can contain different data types
person = ("Jaydeep", 25, True)
print("Person tuple:", person)

# Tuples are immutable
try:
    fruits[0] = "orange"
except TypeError as error:
    print(error) 

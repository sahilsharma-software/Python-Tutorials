# Dictionary is mutable
dic = {
    "name": "saksham",
    "age": 21,
    "cgpa": 10
}
print(dic["name"])  # Access value by key
dic["name"] = "sharma"  # Modify value
print(dic["cgpa"])  # Access value
print(dic)  # Print updated dictionary
print(type(dic))  # Check type

# Another dictionary
info = {
    "age": 34,
    "key": "not found",
    "learning": "python"
}
info["age"] = 34  # No change, same value updated
print(info)
print(type(info))

# Create an empty dictionary
null_dic = {}
print("value in null dictionary", null_dic)
null_dic["name"] = "sahil sharma"  # Add new key-value
print(null_dic)
null_dic["age"] = 34  # Add new key-value
null_dic["skillls"] = "good in cpp"  # Add new key-value
print(null_dic)

# Nested dictionary in Python
student = {
    "name": "sahil sharma",
    "score": {"chem": 98, "physics": 87, "hindi": 100}
}
print(student)  # Print nested dictionary
print("=-------------=")
print(student["score"])  # Access nested dictionary
print(student["score"]["physics"])  # Access nested value

# Dictionary methods
print("various dictionary methods")
print("student keys", student.keys())  # Return keys of dictionary
print("info dictionary data", info.keys())  # Return keys of dictionary
print("value return :", student.keys())  # Same as above
print("value return :", info.keys())  # Same as above
print("get both value and key pair:", student.items())  # Return key-value pairs
print("get both key and value pair for info dictionary", info.items())  # Return key-value pairs

# Access specific key using get method
print(info.get("age"))

# Insert specific item to dictionary
info.update({"kid": 12})
print(info)
print(student.keys())  # Keys of student dictionary

# Type casting keys to list
print(list(student.keys()))

# Find length of dictionary
print(len(student))
print(len(info))
print(len(list(student)))  # Same as len(student)

# Print key-value pairs
print(student.items())

# Access and update dictionary values
print("-----------------------------")
print(info.get("age"))  # Using get()
print(info["age"])  # Direct access
info.update({"age": 45})  # Update existing value
print(info)
print("----------------------------")

# Set in Python
print(" **set in python**")
nums = {1, 2, 3, 4, 5, 6}  # Create a set
set2 = {1, 2, 3, 4, 4, 4, 5, 6}  # Duplicates removed automatically
print(nums)
print(set2)

# Set cannot include list or dictionary because they're unhashable
collection = {2, 2, 2, 2, 2, 3, 4, 5, 6}
print(collection)
print(type(collection))

# Check length of set
print(len(collection))

# Empty set and dictionary
collection = {}  # This creates an empty dictionary
print(type(collection))
collections = set()  # Create an empty set

# Set with duplicate values — duplicates are removed
collections = {2, 3, 4, 5, 4, 4, 4, 6, 7}
print(type(collections))

# Set methods
collections.add(1000)  # Add element to set
print(collections)
collections.remove(1000)  # Remove specific element
print(collections)
collections.pop()  # Remove arbitrary element
print(collections)
collections.clear()  # Remove all elements
print(collections)

# Add elements to set
collections.add(232323)
collections.add(1212)
print(collections)
collections.add("sahil sharma")
print(collections)

# Set operations: union and intersection
print("+++++++++++++++++++")
print("+++= both union and intersection in two sets")
set1 = {3, 4, 5, 6, 7, 8}
set2 = {5, 6, 7, 8}
print(set1.union(set2))  # Union of sets
print(set1.intersection(set2))  # Intersection of sets

# Store word meanings in dictionary
diction = {
    "cat ": "a small animal ",
    "table ": ["a piece of furniture", " "]  # Value is a list
}
print(diction)

# Calculate count of unique values in a set
subject = {
    "python", "java", "cpp", " python", "cpp", "javascript"
}
print(len(subject))  # Set removes duplicates, spaces matter

# Program to enter marks of three subjects
marks = {}
x = int(input("enter physics marks:"))
marks.update({"physics": x})

x = int(input("enter chemistry marks "))
marks.update({"chemistry": x})

x = int(input("enter maths marks :"))
marks.update({"maths": x})

print(marks)

# Store 9 and "9.0" as unique values in set (int vs string)
val = {9, "9.0"}
print(val)

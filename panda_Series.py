import pandas as pd  # Import pandas library for data manipulation
import numpy as np   # Import numpy for numerical operations and NaN handling

# Create a simple Series without custom index
ser = pd.Series([10, 23, 56, 98, 66])
print("Original Series:\n", ser)

# Show the data type of elements in the Series
print("Value of ser.dtype:", ser.dtype)

# Print underlying NumPy array of values
print("Values as NumPy array:", ser.values)

# Assign a name to the Series
ser.name = "numbers"
print("\nSeries after assigning name 'numbers':\n", ser)


# Accessing individual values using label-based and integer-based indexing
print("\nAccessing specific elements:")
print("Value at index 0:", ser[0])
print("Value at index 3:", ser[3])
print("Value at position 2 (using iloc):", ser.iloc[2])
print("Value at position 1 (using iloc):", ser.iloc[1])


# Accessing multiple values using position-based indexing
print("\nValues at positions 1, 3, 4:")
print(ser.iloc[[1, 3, 4]])

# Change the name of the Series
ser.name = "calories"
print("\nAfter changing series name:", ser.name)

# Assign new custom indices to the Series
index = ["apples", "mangoes", "bananas", "grapes", "strawBerry"]
ser.index = index
print("New custom index:", ser.index)

# Slicing with custom label-based indexing (inclusive on both ends)
print("\nSlicing from 'bananas' to 'strawBerry':")
print(ser["bananas":"strawBerry"])

# --------------------- Second Series ----------------------

print("\nCreating fruit_protein Series:")
fruit_protein = {
    'avocado': 2.0,
    'guava': 3.9,
    'blackBerries': 1.3,
    'papaya': 1.7
}

# Create a Series from dictionary
s2 = pd.Series(fruit_protein)
print(s2)

# Assign name to Series
s2 = pd.Series(fruit_protein, name="protein")
print("\nFruit protein Series with name:")
print(s2)

# Conditional selection of values > 1
print("\ncontrol statement - proteins > 1:")
print(s2[s2 > 1])

# Boolean condition for values between 0.5 and 2.0
print("\nValues greater than 0.5 and less than 2.0:")
print((s2 > 0.5) & (s2 < 2))

# Update value of 'guava'
s2['guava'] = 9.8
print("\nUpdated 'guava' protein value:")
print(s2)

# --------------------- Null Check Section ----------------------

print("\n--- Null value check using notnull() ---")

# Create a Series with some missing values (NaN)
ser = pd.Series(['a', np.nan, 1, np.nan, 2])

# Explanation of what's happening:
# .notnull() returns a Boolean Series: True where value is NOT NaN
# .sum (without parentheses) returns a method reference, not the result
print("Output of ser.notnull():")
print(ser.notnull())  # Shows True for non-NaN, False for NaN

# ❌ This line is WRONG: .sum is not called
# print("output", ser.notnull().sum)

# ✅ FIXED version - call the sum function with parentheses
print("Correct total count of non-NaN values:", ser.notnull().sum())
fruits =["Apple", "Banana", "Cherry", "Date", "Elderberry"]

# Accessing elements
print(fruits[0])  # Output: Apple       
print(fruits[2])  # Output: Cherry
# Modifying elements
fruits[1] = "Blueberry"
print(fruits)  # Output: ['Apple', 'Blueberry', 'Cherry', 'Date', 'Elderberry']
# Adding elements
fruits.append("Fig")
print(fruits)  # Output: ['Apple', 'Blueberry', 'Cherry', 'Date', 'Elderberry', 'Fig']
# Removing elements
fruits.remove("Cherry")
print(fruits)  # Output: ['Apple', 'Blueberry', 'Date', 'Elderberry', 'Fig']
# ✅ Writing to a file
with open("data.txt", "w") as file:    # "w" = write mode
    file.write("Hello, Rahul!\n")
    file.write("This is Python file handling.")

# ✅ Reading from a file
with open("data.txt", "r") as file:    # "r" = read mode
    content = file.read()
    print(content)

# ✅ Appending to a file
with open("data.txt", "a") as file:    # "a" = append mode
    file.write("\nNew line added!")
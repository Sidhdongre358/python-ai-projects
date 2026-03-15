name=input("What is your name? ")
print("Hello, " + name + "!")

age=input("How old are you? ")
print(f"You are {age} years old.")

if int(age) < 18:
    print("You are a minor.")
else:
    print("You are an adult.")


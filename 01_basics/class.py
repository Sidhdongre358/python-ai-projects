class Person :
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

    def is_adult(self):
        return self.age >= 18
    
    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"
    
    def __len__(self):
        return self.age

person1 = Person("Alice", 30)
person1.greet()
print(person1.is_adult())
print(person1)
print(len(person1))
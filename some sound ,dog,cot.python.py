class Animal:
    def speak(self):
        return "Some sound"
class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
     def speak(self):
        return "Meow!"
animal=[Animal(),Dog(),Cat()]
for a in animal:
    print(a.speak())

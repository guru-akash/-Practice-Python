class animal:
    def eat(self):
        print("eating")

class dog(animal):
    def bark(self):
        print("dog is barking")

# Creating an object of the dog class
dog1 = dog()
dog1.eat()  # This will call the eat method from the animal class
dog1.bark()  # This will call the bark method from the dog class
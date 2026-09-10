class car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def start(self):
        print("car is started")

car1 = car("BMW", "black")
car2 = car("Audi", "white")

print(car1.brand)
print(car1.color)
car1.start()
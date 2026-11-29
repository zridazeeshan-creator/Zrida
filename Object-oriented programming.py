
class Car:
    # Constructor
    def __init__(self, name, color, model):
        self.name = name
        self.color = color
        self.model = model

    # Method inside the class
    def display_info(self):
        print("Car Name:", self.name)
        print("Car Color:", self.color)
        print("Car Model:", self.model)

    def start(self):
        print(self.name, "is starting!")


# Creating an object
car1 = Car("Toyota", "Red", 2024)

# Calling methods
car1.display_info()
car1.start()

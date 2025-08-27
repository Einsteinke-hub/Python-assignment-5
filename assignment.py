# Assignment 1: Designing my Class! 🏗️

# Parent Class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = 100  
    def call(self, number):
        return f"{self.brand} {self.model} is calling {number}..."

    def charge(self):
        self.__battery = 100
        return f"{self.brand} {self.model} is now fully charged!"

    def battery_status(self):
        return f"Battery: {self.__battery}%"

# Child Class (Inheritance + Polymorphism)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  
        self.gpu = gpu

    # Polymorphism: Override call method
    def call(self, number):
        return f"{self.brand} {self.model} (Gaming Edition 🎮) is voice-chatting with {number}!"

    def play_game(self, game):
        return f"Playing {game} smoothly on {self.gpu} GPU!"

# Create Objects
phone1 = Smartphone("Xiaomi", "Redmi Note 11", "256GB")
gaming1 = GamingPhone("Asus", "ROG Phone 7", "512GB", "Adreno 740")

# Using Methods
print(phone1.call("0759136851"))
print(phone1.battery_status())
print(gaming1.call("Einstein"))
print(gaming1.play_game("PUBG Mobile"))




# Activity 2: Polymorphism Challenge! 🎭


# Parent Class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")

# Child Classes
class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky")

class Boat(Vehicle):
    def move(self):
        print("🚢 Sailing on the sea")

class Bike(Vehicle):
    def move(self):
        print("🚴 Pedaling on the track")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat(), Bike()]

for v in vehicles:
    v.move()
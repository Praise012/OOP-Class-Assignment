# Base class: Vehicle
class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


# Subclass: Car
class Car(Vehicle):
    def move(self):
        print(f"{self.name}: Driving on the road 🚗")


# Subclass: Plane
class Plane(Vehicle):
    def move(self):
        print(f"{self.name}: Flying in the sky ✈️")


# Subclass: Bicycle
class Bicycle(Vehicle):
    def move(self):
        print(f"{self.name}: Pedaling along the path 🚲")


# Subclass: Boat
class Boat(Vehicle):
    def move(self):
        print(f"{self.name}: Sailing across the water 🚢")


# Function to demonstrate polymorphism
def travel(vehicle):
    vehicle.move()


# Example usage
def main():
    # Create instances of each vehicle
    my_car = Car("Toyota Corolla")
    my_plane = Plane("Boeing 747")
    my_bike = Bicycle("Giant Escape 3")
    my_boat = Boat("Sea Explorer")

    # Use the same function to invoke move() on different objects
    vehicles = [my_car, my_plane, my_bike, my_boat]
    for v in vehicles:
        travel(v)


if __name__ == "__main__":
    main()
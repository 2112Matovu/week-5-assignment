class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement abstract method")


class Car(Vehicle):
    def move(self):
        return "Driving on the road!"


class Plane(Vehicle):
    def move(self):
        return "Flying in the sky!"


class Boat(Vehicle):
    def move(self):
        return "Sailing on the water!"


class Bicycle(Vehicle):
    def move(self):
        return "Pedaling on the street!"


if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat(), Bicycle()]

    for v in vehicles:
        print(v.move())

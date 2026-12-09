from abc import ABC, abstractmethod

class Car(ABC):
    def __init__(self, model, cost):
        self.model = model
        self.cost = cost
    @abstractmethod
    def get_cost(self):
        pass
    @abstractmethod
    def get_showroom(self):
        pass

class Mahindra(Car):
    def __init__(self, model, cost):
        super().__init__(model, cost)

    def get_cost(self):
        return self.cost

    def get_showroom(self):
        return "Mahindra Showroom"

class Tata(Car):
    def __init__(self, model, cost):
        super().__init__(model, cost)

    def get_cost(self):
        return self.cost

    def get_showroom(self):
        return "Tata Showroom"

if __name__ == "__main__":
    cars = [Mahindra("XUV500", 1500000), Tata("Nexon", 1200000)]
    for car in cars:
        print(car)
        print(f"Model: {car.model}, Cost: {car.get_cost()}, Showroom: {car.get_showroom()}")
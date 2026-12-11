from abc import ABC, abstractmethod

class Car(ABC):
    # create a constructor for Car class that takes model and cost as parameters and initializes them
    def __init__(self, model, cost):
        self.model = model
        self.cost = cost

    # abstract method to get the cost of the car
    @abstractmethod
    def get_cost(self):
        pass

    # abstract method to get the showroom name for the car
    @abstractmethod
    def get_showroom(self):
        pass

class Mahindra(Car):
    # create a constructor for Mahindra class that takes model and cost as parameters and initializes the parent class 
    def __init__(self, model, cost):
        super().__init__(model, cost)

    # create a method get_cost that returns the cost of the car
    def get_cost(self):
        return self.cost

    # create a method get_showroom that returns the showroom name for Mahindra cars
    def get_showroom(self):
        return ["Mumbai", "Pune", "Hyderabad"]

class Tata(Car):
    # create a constructor for Tata class that takes model and cost as parameters and initializes the parent class
    def __init__(self, model, cost):
        super().__init__(model, cost)
        
    # create a method get_cost that returns the cost of the car
    def get_cost(self):
        return self.cost

    # create a method get_showroom that returns the showroom name for Tata cars
    def get_showroom(self):
        return ["Mumbai", "Delhi", "Chennai"]

if __name__ == "__main__":
    cars = [Mahindra("XUV500", 1500000), Tata("Nexon", 1200000)]

    # iterate through the list of cars and print the model, cost, and showroom for each car
    for car in cars:
        print(car)
        print(f"Model: {car.model}, Cost: {car.get_cost()}, Showroom: {car.get_showroom()}")
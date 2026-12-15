class Vehicle:
    def __init__(self, vehicle_number, rent_per_day,rentals_days):
        self.__vehicle_number = vehicle_number  
        self.rent_per_day = rent_per_day
        self.rentals_days=rentals_days

    def get_vehicle_number(self):
        return self.__vehicle_number
    def calculate_rent(self):
        return self.rent_per_day * self.rentals_days

    def display_details(self):
        print("Vehicle number:", self.get_vehicle_number())
        print("Rent per day:", self.rent_per_day)
        print("rental_cost:",self.calculate_rent())

    


class Car(Vehicle):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats,rentals_days):
        super().__init__(vehicle_number, rent_per_day,rentals_days)
        self.number_of_seats = number_of_seats

    def display_details(self):
        super().display_details()
        print("Number of seats:", self.number_of_seats)


class ElectricCar(Car):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats, battery_capacity,rentals_days):
        super().__init__(vehicle_number, rent_per_day, number_of_seats,rentals_days)
        self.battery_capacity = battery_capacity

    def display_details(self):
        super().display_details()
        print("Battery capacity:", self.battery_capacity, "kWh")



my_car = ElectricCar("EV123", 3000, 5, 60,3)

my_car.display_details()



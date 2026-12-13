class Vehicle:
    def __init__(self, vehicle_number, rent_per_day):
        self.__vehicle_number = vehicle_number  
        self.rent_per_day = rent_per_day

    def get_vehicle_number(self):
        return self.__vehicle_number

    def display_details(self):
        print("Vehicle number:", self.get_vehicle_number())
        print("Rent per day:", self.rent_per_day)

    def calculate_rent(self, days):
        return self.rent_per_day * days


class Car(Vehicle):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats):
        super().__init__(vehicle_number, rent_per_day)
        self.number_of_seats = number_of_seats

    def display_details(self):
        super().display_details()
        print("Number of seats:", self.number_of_seats)


class ElectricCar(Car):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats, battery_capacity):
        super().__init__(vehicle_number, rent_per_day, number_of_seats)
        self.battery_capacity = battery_capacity

    def display_details(self):
        super().display_details()
        print("Battery capacity:", self.battery_capacity, "kWh")



my_car = ElectricCar("EV123", 3000, 5, 60)

my_car.display_details()


rental_days = 3
total_cost = my_car.calculate_rent(rental_days)
print("Rental cost for", rental_days, "days:", total_cost)

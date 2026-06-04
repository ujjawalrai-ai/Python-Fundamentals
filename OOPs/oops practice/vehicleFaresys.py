'''here we havee to create a vehicle fare system using inheritance'''
class Vehicle:
    def __init__(self,fare_per_km):
        self.fare_per_km= fare_per_km
    def fare(self,distance):
        
        return self.fare_per_km*distance

class Bus(Vehicle):
    # def fare(self, distance): #here we don't have to add other variable we just have to override the method
    #     base_fare =super().fare(distance) #referring to the class method using super
    #     return base_fare+(0.10*base_fare)

    #here based on capacity adding extra fare
    def __init__(self,fare_per_km,capacity): #initializing constructor for new attributes
        super().__init__(fare_per_km) #referring to the parent class constructor for attribute fare_per_km
        self.capacity=capacity #declaring for new attribute
    def fare(self, distance):
        base_fare =super().fare(distance) #with super() keyword we can access attributes or method of parent class
        if self.capacity>50:
            return base_fare+(0.2*base_fare)
        else:
            return base_fare+(0.1*base_fare)
        
#creating objects
B1 = Bus(12,60)
print(f"Total fare: ",int(B1.fare(32)))
class Vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage

modelX=Vehicle(300,2)
print("Model Maximun speed is",modelX.max_speed)
print("Model Mileage is",modelX.mileage)

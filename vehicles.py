class vehicle:
    def __init__(self,name,maxspeed,mileage):
        self.name=name
        self.maxspeed=maxspeed
        self.mileage=mileage

model=vehicle("NISSAN",250,40)
print("model name: ",model.name)
print("model max speed: ",model.maxspeed)
print("model mileage: ", model.mileage)
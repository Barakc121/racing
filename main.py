from racing import Car,SportsCar,Truck,Motorcycle,Race
print("Welcome to the crazy race")

if __name__ == "__main__":
    cmts=Race()
c=Car("barak",80)
m=Motorcycle("dani")
t=Truck("haim")
s=SportsCar("saidov")

cmts.add_car(c)
cmts.add_car(m)
cmts.add_car(t)
cmts.add_car(s)
cmts.start_race()

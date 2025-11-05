import random
class Car:
    def __init__(self,name, max_speed):
        self.name=name
        self.max_speed=max_speed
        self.position=0
        self.speed=0

    def accelerate(self):
        if self.speed+10 < self.max_speed:
            self.speed += 10

    def brake(self):   
        if self.speed -15 >=0:
            self.speed -= 15

    def move(self):
        self.position += self.speed
    
    def get_info(self):
        return f" car name:{self.name},speed drive:{self.speed},position:{self.position}"
    
class SportsCar(Car):
    def __init__(self, name):
        super().__init__(name, max_speed=100)
        self.turbo_available = True

    def accelerate(self):
        if self.speed+15 < self.max_speed:
            self.speed += 15

    def use_turbo(self):
        if self.turbo_available:
            self.position+=50
            self.turbo_available=False

class Truck(Car):
    def __init__(self, name):
        super().__init__(name, max_speed=60)

    def accelerate(self):
        if self.speed +8 < self.max_speed:
            self.speed+=8

    def brake(self):   
        if self.speed -5 >=0:
            self.speed -= 5

    def ram(self,other_car):
        self.other_car=other_car
        other_car.speed-=20

class Motorcycle(Car):
    def __init__(self, name):
        super().__init__(name, max_speed=1000)

    def accelerate(self):
        if self.speed +12 < self.max_speed:
            self.speed+=12

    def weave(self):
        km=random.randint(0,20)
        self.speed += km

class Race:
    
    def __init__(self,track_length = 100 ):
        self.track_length=track_length
        self.cars=[]
        self.finished=False

   
    def add_car(self,car):
        self.cars.append(car)

   
    def show_positions(self): 
        for car in self.cars:
            print(f"this is  cars:{car.name}-{car.position}")
    
   
    def race_turn(self):
        for car in self.cars:
            accelerates = random.randint(0,3)
            for _ in range(accelerates):
                car.accelerate()
            car.move()

   
    def check_winner(self):
        for car in self.cars:
            if car.position >= self.track_length:
                self.finished = True
                return car
        return None
        
    def start_race(self):
        count=0
        while not self.finished:
            print(" ")

            count +=1
            print("round",count)
            self.race_turn()
            temp=self.check_winner()
            self.show_positions()
            if temp is not None:
                print (f"winner: {temp.name}")
                print("👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️👮‍♂️")

# z=Motorcycle("speedy")
# sns=Race()
# sns.add_car(z)
# sns.show_positions()
# sns.race_turn()
# sns.show_positions()

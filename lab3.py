class Car: 
    def __init__(self, speed, volume):
        self.speed = speed
        self.volume = volume
    def move(self):
        print("Еду на машине")
    def __str__(self):
        return f". Скорость: {self.speed} км/ч. Объем двигателя: {self.volume} л"

class Honda(Car):

    def __init__(self, model, volume):
        self.model = model
        super().__init__(speed = 100, volume = volume)

    def move(self):
        super().move()
        print(f"Еду на Honda {self.model}")

    def __str__(self):
        return f"Honda {self.model}" + super().__str__()

class Volvo(Car):

    def __init__(self, model, volume):
        self.model = model
        super().__init__(speed = 120, volume = volume)

    def move(self):
        super().move()
        print(f"Еду на Volvo {self.model}")

    def __str__(self):
        return f"Volvo {self.model}" + super().__str__()

class BMW(Car):

    def __init__(self, model, volume):
        self.model = model
        super().__init__(speed = 115, volume = volume)

    def move(self):
        super().move()
        print(f"Еду на BMW {self.model}")

    def __str__(self):
        return f"BMW {self.model}" + super().__str__()

honda = Honda(model="Civic", volume=30)
volvo = Volvo(model="XC90", volume=50)
bmw = BMW(model="X6", volume=40)

automobiles = [honda, volvo, bmw]

for autombl in automobiles: 
    print(autombl)

honda.move()
volvo.move()
bmw.move()

max_volume = max(automobiles, key=lambda vol: vol.volume)
print(f"Машина с наибольшим объемом двигателя: {max_volume}") 
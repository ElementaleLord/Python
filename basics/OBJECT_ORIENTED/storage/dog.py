from storage.animal import Animal
class Dog(Animal):
    def __init__(self, name, breed, color, is_alive= True, magical_alinement= "none"):
        self.name = name
        self.breed = breed
        self.color = color
        self.is_alive = is_alive
        self.magical_alinement = magical_alinement 
    
    def bark(self):
        if self.is_alive:
            print(f"{self.name} is barking...")
        else:
            print(f"Silence reigns Supreme.")
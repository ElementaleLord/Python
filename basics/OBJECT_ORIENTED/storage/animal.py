class Animal:
    def __init__(self, name, is_alive, magical_alinement):
        self.name = name
        self.is_alive = is_alive
        self.magical_alinement = magical_alinement
        
    def eat(self):
        if self.is_alive:
            print(f"{self.name} is eating...")
        else:
            print(f"{self.name} can NOT eat anymore.")
        
    def sleep(self):
        if self.is_alive:
            print(f"{self.name} is sleeping...")
        else:
            print(f"{self.name} sleeps eternally.")
class Phone:
    def __init__(self, model, color, year, is_on, battery_level):
        self.model = model
        self.color = color
        self.year = year
        self.is_on = is_on
        self.battery_level =  battery_level
        
    def turn_on(self):
        print("Phone is turning on...")
        self.is_on= True
        
    def turn_off(self):
        print("Phone is turning off...")
        self.is_on= False
        
    def status_check(self):
        if self.is_on:
            print(f"Phone is currently on.")
        else:
            print(f"Phone is currently off.")
        print(f"Phone's battery level is {self.battery_level*100}%")
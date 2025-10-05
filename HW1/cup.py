class Cup:
    def __init__(self, size, quantity):
        self.size = size
        self.quantity = quantity
    
    def fill(self, milliliters):
        if self.quantity + milliliters <= self.size:
            self.quantity += milliliters

    def  status(self):
        free_space = self.size - self.quantity
        if free_space >= 0:
            return free_space
        return
    
cup = Cup(100, 50) 
print(cup.status()) 
cup.fill(40) 
cup.fill(20) 
print(cup.status()) 


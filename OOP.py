# class mould: # TEMPLATE FOR OBJECTs AKA Class mould
#     def __init__(self,a,b): # Constructor, helping to initialize objects
#         print("I am inside init!")
#         self.a = a
#         self.b = b
#     def add(self): # These are methods
#         c = self.a + self.b
#         return c
#     def subtract(self): # These are methods
#         c = self.a - self.b
#         return c   
#     def divide(self): # Methods
#         c = self.a / self.b
#         return c
#     def multiply(self): # Methods
#         c = self.a * self.b
#         return c


# CandleOne = mould(7,9) # INSTANCES OF CLASS mould AKA OBJECTS!!!!!!!
# print(CandleOne.add()) # Invoking add method of CandleOne object
# CandleTwo = mould(9,10) # INSTANCES OF CLASS mould AKA OBJECTS!!!!!!!
# print(CandleTwo.multiply()) # Invoking multiply method of CandleTwo object
char = "Hello this is Rahul."
for i in char:
    print(char.index(i))
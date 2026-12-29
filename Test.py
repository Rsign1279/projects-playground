# # 1. Create a class called circle
# 2. Add a constructor to this class that takes one parameter "r".
# Initialise a variable "radius" for this object using the value "r" supplied to the constructor
# 3. Add 2 methods in this class (a) area Both of these methods don't take any parameter (b) circumference
# 4. The "area" calculates the area of circle and the "circumference" method calculates the circumference of the circle. They use variable "radius" initialised in constructor
# 5. Create an object of this class, let's say circle_ obj initialised using r = 7
# 6. Invoke area and circumference methods using this object that should print the respective Area and
class circle:
    def __init__(self,r):
        self.radius = r

    def area(self):
        print(3.14*(self.radius*self.radius))
    
    def circumference(self):
        print(3.14*(2*self.radius))


circle_obj = circle(7)
circle_obj.area()
circle_obj.circumference()
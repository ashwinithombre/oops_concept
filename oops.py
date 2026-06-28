#initiate a class
class employee:
    #special function/ magic method/dunder method - constructor
    def __init__(self):
        print("started executing attributes/data")
        self.id = 123
        self.salary = 5000000
        self.designation = "SDE"
        print("attribute/data has been initiated")
        
#The Problem: Every single employee object you create will be an exact clone. emp1 and emp2 will both have the ID 123, a salary of 5,000,000, and the designation "SDE".

#When to use it: Only use this when every single object must start with the exact same default value (like a video game where every player starts with health = 100 or score = 0).
        
    def travel(self, destination):
        print("this travel function was called manually")
        print(f"Employee is traveling to {destination}")
        
#create a obj/instance of the class
sam = employee()
#calling the attribute of a class 
print(sam.id)
print(sam.salary)
print(sam.designation)

# calling a method 
sam.travel("kerala")


print(type(sam))       


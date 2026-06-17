#initiate a class
class employee:
    #special function/ magic method/dunder method - constructor
    def __init__(self):
        print("started executing attributes/data")
        self.id = 123
        self.salary = 5000000
        self.designation = "SDE"
        print("attribute/data has been initiated")
        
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


class Robot:
    def __init__(self,name,Age,Company):#attributes
        self.name=name
        self.Age=Age
        self.Company=Company #instance variables
    def intro(self):
        print(f"My name is {self.name}, i am {self.Age}yrs Old, I am made by {self.Company}")

robot1=Robot("MoneyMind",14,"DeborahandCo")
robot1.intro()  
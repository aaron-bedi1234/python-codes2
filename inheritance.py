class FamilyMember:
    def __init__(self,eye_colour,height):
        self.eye_colour=eye_colour
        self.height=height
    def showtraits(self):
        print("eye colour:  ",self.eye_colour)
        print("height it cm:  ",self.height)
class kid(FamilyMember):
    def __init__(self,name,age,eye_colour,height):
        self.name=name
        self.age=age
        super().__init__(eye_colour,height)
    def showtraits(self):
        print("name",self.name)
        print("age",self.age)
        super().showtraits()
    def favouritehobby(self,hobby):
        print(self.name,"loves",hobby)
child=kid("maya",10,"brown",140)
child.showtraits()
child.favouritehobby("painting")
print("is kid a subclass or family member",issubclass(FamilyMember,kid))

child2=kid("aaron",10,"black",170)
child2.showtraits()
child2.favouritehobby("AFL")
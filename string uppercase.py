class IOstring():
    def __init__(self):
        self.s1=""
    def get_string(self):
        self.s1=input("enter a string")
    def print_string(self):
        print("result is",self.s1.upper())
str1=IOstring()
str1.get_string()
str1.print_string()
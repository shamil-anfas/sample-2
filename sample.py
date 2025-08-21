# class Student:
#     x=25
#     def open(self):
#         return 'value is ',self.x
# obj=Student()
# print(obj.open())

#Constructor
class Student:
    x='hi'
    def __init__(self):
        print(self.x,'students')
obj=Student()

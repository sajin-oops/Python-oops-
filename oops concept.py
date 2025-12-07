class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def bark(self):
        print(f"{self.name} is barking! woof woof!")
    def info(self):
        print(f"Name: {self.name}, Age: {self.age}")

dog1 = Dog("Sky",2)
dog2 = Dog("White",1)

dog1.bark()
dog2.bark()

dog1.info()
dog2.info()

'''
O/P

Sky is barking! woof woof!
White is barking! woof woof!
Name: Sky, Age: 2
Name: White, Age: 1
'''
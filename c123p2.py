from abc import ABC
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
        print("i can walk and run")
class dog(animal):
    def move(self):
        print('i can bark')
class snail(animal):
    def move(self):
        print('i can crawl')
a= human()
a.move()
b= dog()
b.move()
c= snail()
c.move()
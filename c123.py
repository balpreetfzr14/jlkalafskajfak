from abc import ABC
class one(ABC):
    def interest(self):
        pass
class two(one):
    def interest(self):
        return "6%"

class three(one):
    def interest(self):
        return "7%"
ob = two()
print(ob.interest())
bo = three()
print(bo.interest())
        
    
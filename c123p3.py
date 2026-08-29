class india():
    def capital(self):
        print('capital is new dehli')
    def language(self):
        print("hindi is most commonly spoken")
class USA():
    def capital(self):
        print('capital is washington dc')
    def language(self):
        print("english is apoken")
one = india()
two = USA()
for c in (one,two):
    c.capital()
    c.language()
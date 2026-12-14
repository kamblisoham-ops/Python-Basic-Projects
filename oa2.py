class Animals:
    pass
class Pets(Animals):
    pass
class Dog(Pets):
    @staticmethod
    def baark():
        print("Dog Barks Heavily!")
        

o = Dog()
o.baark()

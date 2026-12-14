class Two_D:
    def __init__(self , i , j):
        self.i = i
        self.j = j 

class Three_D(Two_D):
    def __init__(self  , i , j , k):
        super().__init__(i , j)
        self.k = k 

b = Three_D(20 , 30 , 50)
print(b.i , b.j , b.k)

from random import randint

class train:
   def __init__(self ,trainNo , fro ,to):
      self.trainNo = trainNo
      self.fro =fro 
      self.to = to

   
   def book(self):
      print(f"Ticket Is Booked From{self.fro} To  {self.to}")


   def getStatus(self):
      print(f"Ticket Fare Of train Number {self.trainNo} is running on time!!")


   def fare(self):
      print(f"Your train {self.trainNo} Ticket Fare is  {randint(222 ,5555)}")


t =train(125 , "Gujarat" ,"Mumbai")  
t.book()
t.getStatus()
t.fare() 
   
      
   
      

    
      
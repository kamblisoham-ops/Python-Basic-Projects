#Entered Number is Prime Or not
number = int(input("Enter Number :"))
if number<=2:
    print("Enter Number Again:")
else:
    i=2
    for i in range(i , number):
        if(number %i)==0:
            print("Number is Not prime")
            break
    else:
        print("Number is Prime")

            
            



    

    

        
        
        
    

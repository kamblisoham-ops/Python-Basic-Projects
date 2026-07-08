import string

passw = input("Enter Password :")
lent = len(passw)
has_upper =any(char.isupper()for char in passw)
has_digit =any(chu.isdigit() for chu in passw)
has_symbol =any(char in string.punctuation for char in passw)
if lent < 8 and has_upper==True or has_digit==True or has_symbol==True :
    print ("Weak Password!")
elif lent >= 8 and has_upper==True or has_digit==True or has_symbol==True :
    print ("Medium Password!")
elif lent >= 12 and has_upper==True or has_digit==True or has_symbol==True :
    print ("Strong Password!")
else:
    print("Weakest Password!!")

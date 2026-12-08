#greeting all the people whose name starts with s
l=["harry" , "soham" , "sachin" , "rahul"]
for i in l:
    if i.startswith("s"):
        print(f"{i} Good morning!")
    else:
        print(f"{i} Night!")
    
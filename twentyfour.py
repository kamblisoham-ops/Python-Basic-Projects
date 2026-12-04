# spam = ["make a lot of money" , "buy now " , "Subscribe this" , "click this"]


text  = "SOHAM AAHE HAAAA make a lot of money"

# if("make a lot of money" or "buy now "or "Subscribe this" or "click this" in text):
#     print("Its a spam ")
# else:
#     print("Good to go !")


if "make a lot of money" in text or "buy now " in text or "Subscribe this" in text or "click this" in text:
    print("Its a spam ")
else:
    print("Good to go !")
friends = {}
friend1 = input("Enter Your Name :")
fav_lang_1 = input("Enter Favourite programming language :")
friend2 = input("Enter Your Name :")
fav_lang_2 = input("Enter Favourite programming language :")
friend3 = input("Enter Your Name :")
fav_lang_3 = input("Enter Favourite programming language :")
friend4 = input("Enter Your Name :")
fav_lang_4 = input("Enter Favourite programming language :")

friends.update({friend1: fav_lang_1})
friends.update({friend2: fav_lang_2})
friends.update({friend3: fav_lang_3})
friends.update({friend4: fav_lang_4})

print (friends)
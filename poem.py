f =open("poems.txt")
content =f.read()
if("twinkle" in content):
    print("teh word twinkle is present in the content")

f.close()
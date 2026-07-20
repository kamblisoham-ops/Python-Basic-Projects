print("Enter Marks Of 5 Subjects Out  Of 100 :")
sub1 = float(input("Enter Marks For Subject  1:"))
sub2 = float(input("Enter Marks For Subject  2:"))
sub3 = float(input("Enter Marks For Subject  3:"))
sub4 = float(input("Enter Marks For Subject  4:"))
sub5 = float(input("Enter Marks For Subject  5:"))
total_marks =(sub1 + sub3 + sub2 + sub4 + sub5)
avg = (sub1 + sub3 + sub2 + sub4 + sub5)/5
print(f"Average Of 5 Subjects Is :{avg}")
per = (total_marks/500)*100
print(f"The Achieved Percentage :{per}")
if per >=35:
    print("You Passed ")
else:
    print("You Failed")
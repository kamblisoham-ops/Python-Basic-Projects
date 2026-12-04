sub1_marks = int(input("Enter marks Out Of 100:"))
sub2_marks = int(input("Enter marks Out Of 100:"))
sub3_marks = int(input("Enter marks Out Of 100:"))
add = sub1_marks+sub2_marks+sub3_marks
perc = (add/300)*100

if(sub1_marks>=28 and sub2_marks>=28 and sub3_marks>=28 and perc>=35):
    print("Pass!")
else:
    print("fail!")    

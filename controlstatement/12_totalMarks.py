sub1 = float(input("Enter marks in Math:"))
sub2 = float(input("Enter marks in Science:"))
sub3 = float(input("Enter marks in English:"))

total = sub1 + sub2 + sub3
percent = (total/300)*100

if(percent > 80):
    print(f"{percent}%, distinction")
elif(percent  >=60 and percent < 80):
    print(f"{percent}%, First Division")
elif(percent  >=50 and percent < 60):
    print(f"{percent}%, Second Division")
elif(percent  >=40 and percent < 50):
    print(f"{percent}%, Third Division")
else:
    print("Failed")
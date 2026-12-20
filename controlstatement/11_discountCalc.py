amount = int(input("Enter amount:"))
disc = 0
if(amount<1000):
    disc = 0.02
elif(amount>=1000 and amount<5000):
    disc = 0.05
elif(amount>=5000 and amount<10000):
    disc = 0.10
elif(amount>=10000):
    disc = 0.20

disc_amt = disc * amount
final = amount - disc_amt

print(f"Discount is {disc*100}%")
print(final)
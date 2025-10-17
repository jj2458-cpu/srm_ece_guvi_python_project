x=int(input("Enter the number of units consumed"))
if x<=100:
    bill=x*5
    print("total electricity bill",bill)
elif x<=200:
    bill=(100*5)+(x-100)*7
    print("total electricity bill",bill)
else:
    bill=(100*5)+(100*7)+(x-200)*100
    print("total electricity bill",bill)
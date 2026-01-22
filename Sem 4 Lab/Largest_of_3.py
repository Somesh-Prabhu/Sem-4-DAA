n1 = int(input("Enter the 1st number:"))
n2 = int(input("Enter the 2nd number:"))
n3 = int(input("Enter the 3rd number:"))
if n1 > n2 and n1 > n3:
    print(f"{n1} is largest")
elif n2> n1 and n2 > n3:
    print(f"{n2} is largest")
else:
    print(f"{n3} is the largest")   

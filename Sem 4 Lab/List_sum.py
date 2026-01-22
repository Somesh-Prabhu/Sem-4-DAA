n = int(input("Enter the number of element:"))

list =[]
total = 0
for i in range (n):
    element = int(input("Enter the element:"))
    list.append(element)
    total += element;
print("Sum of elements in list:", total)



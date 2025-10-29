x = [1,2,3,45,6,7]
y=[1,2,4,6]
z=[1,'a',3.5,True]

x.append(100)
x.sort()

print(x)


test_list = [12,2,3,4,5]
smallest_val = test_list[0]

for i in test_list:
    if i<smallest_val:
        smallest_val = i
print("Smallest value is:",smallest_val)

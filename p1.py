# Check If the value of string remains the same after inversion

a=121
if str(a) == str(a)[::-1]:
	print(a, "palandrom")
else:
	print(a, "not palndrom")


# Generate a  List containing Positive numbers, Negative Numbers BTW -25 & +25
positive = []
negative = []
zero = []

a1 = list(range(-25,26))

for i in a1:
    if i>0:
        positive.append(i)
    elif i<0:
        negative.append(i)
    else:
        zero.append(i)

print("Positive:", positive)
print("Negative:", negative)
print("Zero:", zero)

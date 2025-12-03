# Cross Product Calculator

print("CROSS PRODUCT")

dim = int(input("2D or 3D? (2/3): "))

# Get vectors
print("Vector A:")
a = [float(input("A["+str(i+1)+"] = ")) for i in range(dim)]
print("Vector B:")
b = [float(input("B["+str(i+1)+"] = ")) for i in range(dim)]

# Calculate cross product
if dim == 3:
    # 3D: (a2b3-a3b2, a3b1-a1b3, a1b2-a2b1)
    x = a[1]*b[2] - a[2]*b[1]
    y = a[2]*b[0] - a[0]*b[2]
    z = a[0]*b[1] - a[1]*b[0]
    print("A × B = (" + str(x) + ", " + str(y) + ", " + str(z) + ")")
else:
    # 2D: a1*b2 - a2*b1
    result = a[0]*b[1] - a[1]*b[0]
    print("A X B = " + str(result))

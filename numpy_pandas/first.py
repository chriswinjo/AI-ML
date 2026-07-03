import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)
print(type(arr))
print(arr * 2)
print()
    
a=np.arange(25).reshape(5,5)
print(a)
print()

b=np.arange(27).reshape(3,3,3)
print(b)

print()
print(a[:,:1])

print(b.shape)


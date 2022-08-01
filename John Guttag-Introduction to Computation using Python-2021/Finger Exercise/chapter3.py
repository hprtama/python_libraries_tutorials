# # Finger exercise page 72 PDF
# # Test if an int > 2 is prime. If not, print largest divisor
# x = int(input('Enter an integer greater than 2: '))
# largest_divisor = None
# for guess in range(2, x):
#     if x%guess == 0:
#         largest_divisor = guess
        
# if largest_divisor != None:
#     print('Largest divisor of', x, 'is', largest_divisor)
# else:
#     print(x, 'is a prime number')

# Finger exercise page 72 PDF
root = 0
x = int(input("number: "))
while root == 0:
    for pwr in range(2, 6):
        root += 1
        print(root, pwr)
        if root ** pwr == x:
            break
print("root and power of %s is : " % x, root, pwr)
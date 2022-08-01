# Finger Exercise page 48 PDF
x = int(input('x = '))
y = int(input('y = '))
z = int(input('z = '))

oddlist = []

if x % 2 == 0:
    oddlist.append(x)
if y % 2 == 0:
    oddlist.append(y)
if z % 2 == 0:
    oddlist.append(z)

if len(oddlist) != 0:
    print(sorted(oddlist))
else:
    oddlist.extend([x,y,z])
    print(min(oddlist))

"""I misunderstood the instruction, even when there are more than
one odd numbers, the code should only print the smallest"""

# # Finger exercise page 58 PDF
# num_x = int(input('How many times should I print the letter X? '))
# to_print = ''
# #concatenate X to to_print num_x times
# while num_x > 0:
#     to_print += 'x'
#     num_x -= 1
# print(to_print)

# # Finger exercise page 58 PDF
# integers = None
# odd_num = []

# integers = [input('Input 10 integers ')]
# if len(integers) != 10:
#     integers = [int(input('Please input 10 integers '))]

# while num in integers % 2 == 0:
#         odd_num.append(num)

# for i in integers:
#     if integers % 2 == 0:


# Finger exercise page 62 PDF
# end_range = 1000
# list_number = []
# for i in range(2, end_range):
#     if i % 2 == 0:
#         continue
#     print(i)


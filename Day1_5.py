# Day 2:30 of learning Python
firstname = "sneha"
lastname = 'suresh'
fullname = firstname + lastname
country = 'America'
city = 'kozhikode'
age = 22
year = 2026
is_married = False
is_true = True
is_light_on = True
dog , cat = "jacky" , 'meow'
type(firstname)
len(firstname)
len(firstname) == len(lastname)
num_one = 5
num_two = 4
add = num_one + num_two
sub = num_one - num_two
mul = num_one * num_two
div = num_one / num_two
remainder = num_one % num_two
expo = num_one ** num_two
floor = num_one // num_two
rad = 30
area = 2 * 3.14 * rad 
circum = 3.14 * rad ** 2
radius = int(input())
area = 2 * 3.14 * radius 
circum = 3.14 * radius ** 2

#Day 3:30 of learning Python
age = 22
height = 154.5
comp = 1 + 2j
base = float(input("Enter base:"))
height = float(input("Enter height:"))
area = 0.5 * base * height
print('Area of triangle is :',area)
a = float(input("Enter side a:"))
b = float(input("Enter side b:"))
c = float(input("Enter side c:"))
perimeter = a + b + c
print('Perimeter of triangle is :',perimeter)
length = int(input("Enter length:"))
breadth = int(input("Enter breadth:"))
area = length * breadth
print('Area of rectangle is :',area)
rad = int(input("Radius of circle:"))
area = 3.14 * rad **2
circumference = 2*3.14*rad
print("area:",area)
print("circumference:",circumference)
# y = 2*x - 2
slope = 2
y_intercept = -2
x_intercept = 1
print('Slope (Task 8):', slope)
print('Y-intercept:', y_intercept)
print('X-intercept:', x_intercept)

# Slope between point (2, 2) and point (6, 10)
x1, y1 = 2, 2
x2, y2 = 6, 10
m = (y2 - y1) / (x2 - x1)
print('Slope (Task 9):', m)

# Compare slopes
print('Comparing slopes:', slope == m)
for i in range (-10,10):
    y= i**2 + 6*i + 9
    if y == 0:
        print(i)
print(len('python')<len('jargon'))
print('on' in 'python' and 'on' in 'jargon')
print('jargon' in 'I hope this course is not full of jargon')
print('on' not in 'dragon' and 'on' not in 'python')
len_py = len('python')
print(float(len_py))
print(str(len_py))
x = int(input("Enter a number to check even/odd: "))
if x % 2 == 0:
    print('even')
else:
    print('odd')
print(7//3==int(2.7))
print(type('10')==type(10))
print(int(9.8)==10)
hours = int(input('Enter hours:'))
rate = int(input('Enter rate per hour:'))
print('Your weekly earning:',hours*rate)
years = int(input('Enter no.of years:'))
print(years*365*24*60*60)
for i in range(1,6):
    square = i*i
    cube = i**3
    print(i,1,i,square,cube)


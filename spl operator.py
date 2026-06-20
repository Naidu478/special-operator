width=10
length=20
area=width*length
print("Area of rectangle:", area)
perimeter=2*(width+length)
print("Perimeter of rectangle:", perimeter)
print("addition of width and length:", width+length)
print("subtraction of width and length:", width-length)
print("multiplication of width and length:", width*length)
print("division of width and length:", width/length)
print("modulus of width and length:", width%length)
print("square of width:", width**2)
print("square of length:", length**2)

a=10
b=50
if a>b:
    print("a is greater than b")
    
elif a<b:
    print("a is less than b")

elif a==b:
    print("a is equal to b")

elif a!=b:
    print("a is not equal to b")

elif a>=b:
    print("a is greater than or equal to b")

elif a<=b: 
    print("a is less than or equal to b")

else:
    print("Invalid input") 


number = 15
text = "hello world"


if number >= 10 and number <= 20:
    print("Number is within range 10-20")

if number < 10 or number > 20:
    print("Number is outside range")

if not ("python" in text):
    print("String does not contain 'python'")



a+=9
print(a)
a-=5
print(a)
a*=2
print(a)
a/=3
print(a)
a%=4
print(a)
a**=2
print(a)


a=10
b=[10,20,30,40,50]
print(a is b)
print(a is not b)
print(a in b)
print(a not in b)
  
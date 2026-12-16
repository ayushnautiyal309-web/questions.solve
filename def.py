print("---menu---")
print("enter 1 for compare")
print("enter 2 for sum of digits")
print("enter 3 for reverse the number")
X = int(input("enter your choice between 1 to 3 \n"))


def compare():
     a = int(input("write a number 1\n"))
     b = int(input("write a number 2\n"))
     c = int(input("write a number 3\n"))
     if a >= b and a >= c:
          print("number 1 is largest\n", a)
     elif b >= a and b >= c:
          print("number 2 is largest\n", b)
     else:
          print("number 3 is the largest number\n", c)


def sum_of_digits():
     a = int(input("write a 3 digit number "))
     sum = 0
     while a > 0:
          a1 = a % 10
          sum = sum + a1
          a = a // 10
     print("sum of digit:\n", sum)

     


def reverse_number():
     b = int(input("write a 3 digit  number"))
     reverse=0
     while b>0:
        b1=b%10
        reverse=reverse*10+b1
        b=b//10
     print("the rverse is :",reverse)

if X == 1:
     compare()
elif X == 2:
     sum_of_digits()
elif X == 3:
     reverse_number()
else:
     print("invalid choice")

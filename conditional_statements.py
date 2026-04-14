# 1.Check Even or Odd

num=6
if num%2==0:
    print("Even Number")
else:
    print("Odd Number")

# Divisible by 5 but not by 10
num =25
if num%5==0 and num%10 !=0:
    print("Condition Satisfy")
else:
    print("Condition not Satisfy")


# 3.Biggest Amony Two

a,b= 4,7
if a>b:
    print("Biggest is :",a)
else:
    print("Biggest is:",b)

# 4.Smallesr Amony Two 

a,b= 4,7
if a<b:
    print("Smallest is:",a)
else:
    print("Smallest is:",b)

# 5.Divisible by 2,3 and 6

num=18
if num%2==0 and num%3==0 and num %6==0:
    print("The number is divisible by 2,3 and 6")
else:
    print("The number is not divisible by 2,3 and 6")

# 6.Voting Eligibility
age=19
if age>=18:
    print("Eligible to vote")
else:
    print("Not eligible")

# 7.Pass in all subjects

m,p,c= 20,30,25
if m>=35 and p>=35 and c>=35:
    print("pass")
else:
    print("Fail")

# 8.Pass inn any subject
m,p,c=40,36,30
if m>=35 or p>=35 or c>=35:
    print("pass")
else:
    print("fail")

# 9.Pass in any two subject
m,p,c=40,20,36
count=0
if m>=35:
    count+=1
if p>=35:
    count+=1
if c>=0:
    count+=1
else:
    print("Fail")

# 10.Biggest amony three
a, b, c = 7, 4, 9

if a > b and a > c:
    print("Biggest is:", a)
elif b > c:
    print("Biggest is:", b)
else:
    print("Biggest is:", c)

# 11.smallest among three
a,b,c=7,8,6
if a<b and a<c:
    print("smallest is:",a)
elif b<c:
    print("smallest is:",b)
else:
    print("smallest is:",c)

# 12.Perfect Square

num = 49

if int(num ** 0.5) ** 2 == num:
    print("Perfect square")
else:
    print("Not perfect square")

# 13.cars required
members=17
cars=(members+4)//5
print("cars needed=",cars)

#14.Second Biggest Among Three
a, b, c = 10, 25, 18

if (a > b and a < c) or (a < b and a > c):
    print("Second biggest:", a)
elif (b > a and b < c) or (b < a and b > c):
    print("Second biggest:", b)
else:
    print("Second biggest:", c)


#15.Leap Year
year=2026
if (year%4==0 and year% 100!=0) or (year% 400==0):
    print("Leap Year")
else:
    print("Not a leap year")
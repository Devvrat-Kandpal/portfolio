a=int(input())
b=int(input())
c=int(input())
if a+b<=c or a+c<=b or b+c<=a:
    print("INVALID")
elif  a==b==c:
    print("EQUILATERAL")
elif a==b or b==c or a==c:
    print("ISOSCELES")
else:
    print("SCALENE")

#question 2
x=int(input())
if x>=0 and (n& (n-1))==0:
    print("yes")
else:
    print("no")

#question 4:
cgpa=float(input())
backlogs=int(input())
if cgpa>=8.5:
    print("YES")
elif cgpa>=8.0 and backlogs==0:
    print("YES")
else:
    print("NO")

#Question 5

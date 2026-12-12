# short code for loops in python(for my practice)
i=0
while i<=100:
  print(i)
i+=1

# short code for loops in python(for my practice)
#printing numbers 100 to 1
i=100
while i>=0:
  print(i)
i-=1

# short code for loops in python(for my practice)
#printing a table of num number given by user
num=int(input("Enter a number:"))
i=1
while i<=10:
  print(i*num)
i+=1

# short code for loops(for my practice)
# code for printing list's index
i=[2,3,5,6,2,6]
n=0
while n<len(i):
  print(i[n])
n+=1


# short code for loops(for my practice)
# code for finding the place of element in i list
i=[2,3,5,6,2,6]
num=int(input("Enter a number yu want to find:"))
n=0
while n<len(i):
   if(i[n]==num):
     print(n)
n+=1

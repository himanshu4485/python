# a=int(input("Enter time in seconds: "))
# b=a/60
# c=a/(60*60)
# print(b,c)

num = int(input("Enter a number: "))
for i in range(1, num + 1):
 if (num % i == 0):
  print(i)
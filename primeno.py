# prime number vho jo khud k table se divide hota hai jaise 2,3, 5,7,

num=7
for i in range(2,num):
    if num%i==0:
        print("not prime number")
        break
        
else:
        
    print("primenumber" ,num)



# by ehile loop

num=6
i=2
while i<=num:
    if num%i==0:
        print("not prime")
        break
    i+=1
else:
    print('prime number')   
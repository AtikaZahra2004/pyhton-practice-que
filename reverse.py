# by slicing method

s='i am atika'
print(s[::-1])

# by for loops

s='pyhton'
rev=""
for ch in s:
    rev=ch+rev
print(rev)

# by while lopps

s='pyhton'

i=len(s)-1
while i>=0:
    print(s[i],end='')
    i-=1

    #by reversed unctions

s='atika'
print("".join(reversed(s))) 
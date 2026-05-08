# sidha or ulta same ho usko pallindrom kehte hai

s="nitin"

rev=""
for ch in s:
    rev=ch+rev
print(rev)
if s==rev:
    print('pallindrom')
else:
    print("not a palindrom")        



# by while loop

s="madam"

start=0
end=len(s)-1
is_pallindrom=True

while start<end:
    if s[start]!=s[end]:
        is_pallindrom=False
        break
    start+=1
    end-=1
if is_pallindrom:
    print('pallindrom')
else:
    print("not a pallindrom")        


# by slicing
s='121'
if s==s[::-1]:
    print("pallindrom")
else:
    print("not a pallindrom")    



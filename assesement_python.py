"""
#prime numbers
for i in range(2,101):
    for j in range(2,i):
        if i%j==0:
            break
    else:
        print(i,end=' ')


#palindrome list
lst=['apple','madam','malayalam','race','racar']
palindrome_list=[]
no_palindrome=[]

for i in lst:
    if i==i[::-1]:
        palindrome_list.append(i)
    else:
        no_palindrome.append(i)
        
        
print(palindrome_list)
print(no_palindrome)
    
   


lst=['apple','madam','malayalam','race','racar']
lst1={}
for i in lst:
    if i==i[::-1]:
        lst1[i]=i[::-1]
    else:
        lst1[i]=len(i)
print(lst1)
"""


a,b=0,1
while a<=50:
    print(a, end=' ')
    a,b=b,a+b

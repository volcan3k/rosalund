dna=input("Enter DNA seq: ")
a=list(dna)
b=a[::-1]
c=[]
for i in b:
    if i=='A':
        i='T'
    elif i=='T':
        i='A'
    elif i=='G':
        i='C'
    elif i=='C':
        i='G'
    c.append(i)
    rev_comple=''.join(c)
print(rev_comple)


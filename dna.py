X=input("enter your dna sequence")
y=X.upper()
print("total number of base pairs=",len(y))
print("total number of A=",y.count('A'))
print("total number of T=",y.count('T'))
print("total number of G=",y.count('G'))
print("total number of C=",y.count('C'))
L=len(y)
S=y.count("A")+ y.count("T")
P=y.count("G")+ y.count("C")
print("AT%=",(S*100)/L)
print("GC%=",(P*100)/L)




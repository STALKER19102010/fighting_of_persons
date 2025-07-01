from operator import index

a=["a","b"]
c=a.index("b")
print(a[(c+1)%len(a) ])
d=a.index("b")
print(a[d])
c=d
print(a[c])

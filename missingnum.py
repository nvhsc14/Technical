#n1 = int(input())
#l1=[]
#for i in range(n1):
#    l1.append(int(input()))
#n2 = int(input())
#l2=[]
#for i in range(n2):
#    l2.append(int(input()))
#m=[]
#for i in l1:
#    if i not in l2:
#        m.append(i)
#print(m)

#another Program

def missingnumbers(l1,l2):
    m=[]
    for i in l1:
        if i not in l2:
            m.append(i)
        return m
n1= int(input())
l1=[]
for i in range(n1):
    l1.append(int(input()))
n2= int(input())
l2=[]
for i in range(n2):
    l2.append(int(input()))
print(sorted(missingnumbers(l1,l2)))
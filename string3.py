s1=input()
s2=input()
res=""
if len(s1) ==len(s2):
    for i in range(len(s1)):
        if s1[i] ==s2[i]:
            res=res+'0'
        else:
            res=res+'1'
print(res)

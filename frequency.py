testdict={"codingal":2,"is":2,"best":2,"for":2,"coding":1}
print("the normal dictionary is :  "+str(testdict))
res=0
for key in testdict:
    if testdict[key]==2:
        res=res+1
print("frequency of k is:  "+str(res))

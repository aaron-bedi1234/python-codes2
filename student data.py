studentdata={
    "id1":{"name":"sara","class":"v","subject_integration":"math,english,science"},
    "id2":{"name":"david","class":"v","subject_integration":"math,english,science"},
    "id3":{"name":"sara","class":"v","subject_integration":"math,english,science"},
    "id4":{"name":"surya","class":"v","subject_integration":"math,english,science"},
}
result={}
seenkeys=[]
for studentid,details in studentdata.items():
    uniquekey=(details["name"],details["class"],details["subject_integration"])
    if uniquekey not in seenkeys:
        seenkeys.append(uniquekey)
        result[studentid]=details 
    for k,v in result.items():
        print(k,":",v)
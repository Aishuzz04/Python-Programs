name =  {"Anu": 85, "Ravi": 90, "Minu": 75, "Sara": 88, "Tom": 94}
print(name)
x=name['Sara']
print("the value of sara is:",x)
name["Kiran"]=80
name.update({"Minu":82})
print("updated names are:",name)
name.pop('Tom')
print("New dictionary is:",name)
x=name.keys()
print("names of students:",x)
x1=name.keys()
x2=name.values()
print ("the keys and values are:",x1,x2)
s1=sorted(name.keys())
s2=sorted(name.values())
print("the sorted name and values are:",s1,s2)
x=max(name,key=name.get)
print("student with highest mark:",x)
newname={"Anusha": 85, "Navin": 70, "Libin": 75}
name.update(newname)
print(name)

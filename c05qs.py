#program 1
f=open("student.txt") 
print(f.read())  
f.close()   

#program 2
with open("textfile.txt","r") as f:  
    line=f.read()  
list=line.splitlines()  
print("The text : ",line)  
print("The list : ",list)

#program 3
import csv 
with open('students.csv', 'r') as file: 
    reader = csv.reader(file) 
    for row in reader: 
        print(row) 
#program 4
import csv 
with open("book.csv",mode="r") as f:  
    csvr=csv.reader(f)  
    print("contents of file are: ")  
    for row in csvr: print (row)  
    f.close()  
    f=open("book.csv","r")  
    col=csv.reader(f)  
    print("The Specific Columns Are: ")  
    for i in col:  
        print(i[0],i[1],i[2],i[3])  
    f.close() 
#program 5

import re 
with open("word.txt","r") as f:  
    txt=f.read()  
    print(txt)  
word=input("Enter the word to search: ")  
occ=re.findall(word,txt,re.IGNORECASE)  
count=len(occ)  
print(occ)  
print("The word ",word,"occures ",count, "times") 
'''
#create a list of numbers given as user input generate a positive list of number
a=input("enter numbers seperated by space")
num=[int(x) for x in a.split()]
print(num)
pnum=[x for x in num if x>0]
print("positive numbers in the list:",pnum)

#negative number
nnum=[x for x in num if x<0]
print("negative numbers in the list:",nnum)

#vowels
word="apple"
vow="aeiouAEIOU"
vowlist=[x for x in word if x in vow]
print(vowlist)

#square
squlist=[x for x in range(5)]
newsqlist=[x**2 for x in squlist]
print("square of numbers in range :",newsqlist)
#even
no=[1,2,3,4,5,6,7,8,9,10]
nolist=[x for x in no if x%2==0]
print("even numbers in the list",nolist)
#uppercase and reverse
fruits=["apple","banana","mango"]
newfrlist=[x.upper() for x in fruits]
print("list in uppercase:",newfrlist)
rev=[x[::-1] for x in fruits]
print("reversed words are:",rev)
'''
#number from 1 to 100 divisible by 3
newlist=[x for x in range(1,100)]
newlist1=[x for x in newlist if x%3==0 and x%5==0]
print("numbers divisible by 3 and 5:",newlist1)

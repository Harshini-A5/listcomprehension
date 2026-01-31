#list comphrehension or linear comphrehension
'''listcomphrehension:def:-every list comphrehension can be rewritten as a for loop  but every for loop cannot rewritten in list comphrehension'''
a=["codegnan","python","course"]
#o/p:["CODEGNAN","PYTHON","COURSE"]
'''b=str(a)
c=b.upper()
print(c)
'''
'''for i in a:
    print(i.upper(),end=" ")'''
#listcom[phrehension syntax:[expression for variable in collection/range]
'''a=[i.upper() for i in a]
print(a)
'''

#task
#1)
'''a="vja","vzg","bng"
#["Vij","Vzg","Bng"]
a=[i.capitalize() for i in a]
print(a)'''
#2)
a=[1,2,4,5,6,8,12,13]
#[1,4,16,36,64,144,169]
'''a=[i*i for i in a]
print(a)'''

'''a=[i**2 for i in a]
print(a)'''

'''
a=[pow(i,2) for i in a]
print(a)'''

#3)
#if usage in list comphrehension -print all even numbers in range of 16
'''a=[x for x in range(16) if x%2==0]
print(a)

a=[pow(x,2) for x in range(16) if x%2==0]
print(a)

a=[x for x in range(16) if x%2!=0]
print(a)

a=[pow(x,2) for x in range(16) if x%2!=0]
print(a)'''

#4)
a=["apple","mango","banana","kiwi","berry","dragon"]
'''a=[x for x in a for i in x if i=="a"]
print(a)'''

'''a=[x for x in a if "a" in x]
print(a)'''

#n0-elif usage in list comprehension but if-else usage can be done in listcomprehension
#5)
'''a=[pow(x,2) if x%2==0 else x*5 for x in range(21)]
print(a)

a=[pow(x,2) if x%2==0 elif x*5 for x in range(21)]
print(a)'''

#6)
'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
#[6,6,6,6,6,6]
c=[a[i]+b[i] for i in range(len(a))] 
print(c)'''






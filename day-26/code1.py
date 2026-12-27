class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print("Bark!!!")

jerry =  Dog(name="jerry")

jerry.name

jerry.bark()



class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print("Bark!!!")

jerry =  Dog(name="jerry")

jerry.name

jerry.bark()




class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print("Bark!!!")

jerry =  Dog(name="jerry")

jerry.name

jerry.bark()                                                                                    



#sliding window technique
a=[1,2,4,2,4,5,7,8,9,10,2,3,2,2,2,4,5]
i=0
j=0
maxx=0
count=0
while(j+1<len(a) and i<=j):
    if(a[j]<a[j+1]):
        count+=1
        j+=1
    else:
        if(count>maxx):
            maxx=count
        count=1
        i=j+1
        j=i
print(maxx)
        
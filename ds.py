


#lang.strip
#print(lang)

#x=109.92

#print(x.as_integer_ratio())
#name ="Ada lovelance"

#print(name.title())


#z=1.7e3
##print(z)



#name="baw1"
#print(dir(name))
      

#type(True)

#print(not 12!=15)

#bool("")false
# bool(0)

#print(10 is 10)
#x=10
#y=10
#print(x is y)
#print('pyhton'*3)








#print(bool(None)==bool(""))
#first_name=input("enter first name").strip()
#last_name=input("enter last name").strip()
#age=16
#print(f"My name is {first_name} {last_name} and I am {age} years old.")
#x = 5
#y = "5"
#print(x == y)
#print(x == int(y))



#bicycle=['trek',
   #      'mark',
   #      'canon']

#print(bicycle[-1].title())


#motorcycles=['honda','yamaha','suzuki']
#print(motorcycles)

#motorcycles.append("ducati")
#print(motorcycles)
#del motorcycles[0]
#print(motorcycles)
#motorcycles.insert





#popped_motorcycle= motorcycles.pop()
#print(motorcycles)
#print(popped_motorcycle)

#motorcycles=['honda','yamaha','suzuki']
#last_owned = motorcycles.pop()
#print("the last motorcycle  "+last_owned.title()+".")


#motorcycles=["honda","suzuki",'mitsubishi']
#print(motorcycles)
#motorcycles.remove("mitsubishi")
##print(motorcycles)









#cars=['bmw','rollsroyce','ferrari','toyota']
#cars.sort(reverse=True)
#print(cars)



#print("\n Here is sorted list")
#print(sorted(cars))


#print("here is the original one")
#print(cars)


#cars.reverse()
#print(cars)

#cars=['bmw','audi','']


#list([89,898,9])
#print(list())





#values=['first','second','third','fourth']
#for index in range(len(values)):
  #value =values[index]
  #print(value)
  
  
#list(range(20))
  
#for value in range(2,20,4):
#   print(value)



#for value in range(20,2,-3): 
#    print(value)
  
#cubeds=[]
#for value in range(1,19):
#    cubed=value**3
   # cubeds.append(cubed)
##    print(cubed)  
  
#players =["clues",'grf','ravenclaw','hapelpuff']
#print(type(players[0:3]))
#print(type(players[0]))
#rokecy_players=['sami','EID','helal']
#for rokecy_player in rokecy_players[:3]:
# print(rokecy_player.title())
 
 
 
 
 
 
 
 
 
#my_food=["fool",'meat','pinnapple']
#=my_food
#mahmoud_food.append('ice cream')
#print("my fav food is "+ my_food)

#it is not  gonna to work
# print(mahmoud_food)



#my_drinks=['shai','bebsi','vcola']
#freinds_drinks=my_drinks.copy()
#my_drinks.append('sa7alab')
#print("  i like ",my_drinks)
#print("for my friends they wanna  ",freinds_drinks)




#tuple is static type for storing variables to keep it in a place could not be changed
#dimensions=(50,100,200)
#print(dimensions[0])
#print(dimensions[1])




#two_d=((0,19),(21,129),(122,11))
#print(two_d)

# you can place different types in a tuple  like g=("abc",(20,3),[1,2,3],{'def':15})

#print(dimensions.count(200))

#string='Hello every one '
#print(string[0])

#print(string.index('y'))
#list(string)
#print(string)
#print(dir(string))

#set1={1,12,33,22,111,44,12}
#print(set1)


#set1.add(16)
#print(set1)

#

#3my_set={1,3}
#print(my_set)
#my_set.update([1,4],{1,6,7})
#print(my_set)
#first_name = input("Enter first name: ").strip()
#last_name = input("Enter last name: ").strip()
#age = 16
#print(f"My name is {first_name} {last_name} and I am {age} years old.")




#  — Ask the user for a number (input, cast to int). Print "even" if divisible by 2, else print "odd".
#num=int(input("enter a number"))
#if num%2==0:
#   print("number is even")  
#else:
#   print("number is  odd")
   
   
   
   
   
#A={1,3,42,55,21}
#B={90,12,33,55,111}
  
#print(A&B)
#print(A-B)
#print(A.intersection(B))

#print(B-A)
#print(A^B)
  
#={"history":50,"sci degree years":21,"eye color":"blue","major":"math"}
#print(human)
#print(dir(human))
#del human["history"]
#print(human)




#human2={'hight':160,'weight':52,'eye color':'green'}
#human3={'name':'mosa','age':22,"language":['arabic','german']}
#print(human3['language'][0])

#humans={1:{"name":"mohamed","age":22,"gender":"male"},
#    2:{"name":"sara","age":25,"gender":"female"},
#      3:{"name":"kamil","age":55,"gender":"male"}
#} 
#print(humans[1]["name"],humans[2]["name"])

#humans[4]={"name":"sami","age":66,"gender":"male"}
#print(humans)
#del humans[4]
#print(humans)
#{} as replacement fields
#'abc is {} def is {} heg is {} '.format("english basic",644,(9,3))
#
# print('abc is {} def is {} heg is {} '.format("english basic",644,(9,3)))
#
# print('abc is {0} def is {2} heg is {1} '.format("english basic",644,(9,3)))
#print('abc is {a} def is {b} heg is {c} '.format(a=1,b=2,c=3))
# you can use tuples and list in format
#print('abc is {a[3]} def is {b[0]} heg is  '.format(a='hello',b=['ahmed','sami']))
# conversion
# print('abc is {a!a}'.format(a='python'))




#'the value of pi is: {0:.5f}'.format(3.14159)

#print('the value of pi is: {0:.5f}'.format(3.14159))

#replacement fields with format specfication
#float prescision
#print('we can also zero-pad integers like this:{:03}'.format(2))


###
#
#f-string instead of typing the variable name in format f" is acutally good
#txt1="my name is{1}, i am {0}".format("john",36)
#print(txt1)
#name ="sami"
#age=17
#txt2=f"My name is {name}, Iam {age}"
#print(txt2)




#f'{17.489:.2f}'












#a ='hElLO'
#b=['ma7si','kebda','kebab']
#print(f'abc is {a.upper()} def is {sorted(b)} and also try{a.replace('E','A').upper()}')
# output abc is HELLO def is ['kebab', 'kebda', 'ma7si'] and also tryHALLO
#str split()method
'''some_text ="My favoirite hobbis are chess,estimation,pingpong"
splited_text=some_text.split(' ')

#what we wanna to do to make the data more readable so we did spilte to make it in a list that make it look good to the Eye
print(splited_text)
#['My', 'favoirite', 'hobbis', 'are', 'chess,estimation,pingpong']
some_text="chess, estimation,finacne , cyber network,role playing"
splited_text=some_text.split(",")
print(splited_text)
#['chess', 'estimation', 'finacne ', ' cyber network', 'role playing']
Lines="""thisis line 1
thisis line 2
thisis line 3"""
#print(Lines)
##thisis line 1
#thisis line 2
#thisis line 3
#
#spiltlines is a built in function btw


print(Lines.splitlines())

'''









































#partition() بتاخد حنة من ال tuple وتقمسه نقصين وتحط ال space : , بينهم
#("Amanda: 89,97,92 and also mike:30,11".partition(': '))
#('Amanda', ': ', '89,97,92 and also mike:30,11')








#print("-27".isdigit())
##print("25".isdigit())
#print('A9876'.isalnum())







# r makes text raw with no changes

#file_path=r'PS C:\\Users\start\\The.Forest.v1.12>'
#print(file_path)
#print(file_path)

#PS C:\\Users\start\\The.Forest.v1.12>
#PS C:\Users\start\The.Forest.v1.12> WITH  NO r









'''

car ='bmw'
if car =='bmw':
   print('yes it is')

car ='bmw'
if True:
   print("yes it is")




'''


#car ='bmw'
#if car:
#   print("yes it is")

#consider stanardizing string when used in conditional tests
'''age = int(input("how old are you?"))
if 60>= age>= 45:
    print("you are adult man")
elif age<45:
     print("too young ya bro")     
else:
    print("sorry yo a bit old")


'''
'''grade = int(input(" enter your grade"))
if grade>=90:
   print("A")
elif grade>=80:
     print('B')
elif grade>=70:
     print('C')
elif grade>=60:
     print('D')
else:
    print("F")'''
'''age = int(input("how old are you?"))
country=input("enta mneen ?")
if 60>= float(age)>=45 and country.lower()=='egypt':
    print("gamed yasta ")
else:
    print("hello")'''

#example when login ask you to enter special char
'''
country=input("enta mneen")
gender=input("what is your gender")
flags=''
if country.lower()=='egypt':
   flags +='p'
#print(flags)
if gender.lower()=='male':
    flags +='m'
else: 
    flags +='f'
if flags =='pm':
   print("ahlan beek")
else:
    print("ezay 7adratek")











'''










##from array import array
#from random import random
#floats= array("d",(random()for i in range(10**7)))
#print(floats[-1])
#floats[-1]
#fp=open("floats.bin",'wb')
#print(floats.tofile(fp))
#fp.close
# read a binary file 
# arrays  in python
# in a list only contains numbers. an array is a more effiecnt way
#
#(.pop ,.insert,.extend ).tofile .frombytes
#
#first we gonna to  import the array type
# create an array of double precision floats(typecode'd')
#
#inspect the last number in the array
# save the array to binary file 
##create an empty array of doubles
#
####
#

#(dir(array))

# num py as np
# 
#
'''
import numpy as np
a = np.arange(12)
print(a)



'''


'''

age = int(input("how old are you?"))
country=input("enta mneen")
if 60>= float(age)>=45:
    if country.lower()=='egypt':
       print("you are an egyptain ")
    else:
     print("you are young man only")
else:
    print("ok")

grade = 85
'passed' if grade >= 60 else "fail"
'''








































































foods =['foul','falafel','batata','pickels']
for food in foods:
    print(food)







counter =1

while counter < 90:
    print(f'[{counter}',end=' ')
    counter*=3 
    print(f'{counter}]',end=' ')   

 






# الجزء الأول: الأكلات الشعبية
my_list = ['fool', 'potato', 'koshary']
while len(my_list) > 0:
    print(my_list[-1])
    my_list.pop()
    print(my_list)
    print("--")   
    
print('---\nalf hana\n---')

# الجزء الثاني: إدخال الرقم وحساب الجذر التربيبي مع استخدام else التابعة للـ while
retries = 1
while retries <= 3:
    user_input = input("type a number: ")
    if not user_input.isdigit(): 
        print("That's not a valid number. Try again!")
        retries += 1
    else: 
        # إذا تم إدخال رقم صحيح، نقوم بالحساب ونكسر الـ loop فوراً
        square_root = int(user_input) ** 0.5
        print(f'Finally! The square root is {square_root}')
        break  
else:
    # هذا الجزء (else التابعة للـ while) سيعمل فقط إذا انتهت المحاولات (retries > 3) دون حدوث break
    print("Sorry, you ran out of retries!")

print("---")

# الجزء الثالث: طباعة القاموس باستخدام enumerate (بعد الإصلاح)
foods_dictionary = {
    "1st dish: ": "fool", 
    "2nd dish: ": "potato", 
    "3rd dish: ": "koshary"
}

# فك العناصر بشكل صحيح وسلس
for counter, (key, value) in enumerate(foods_dictionary.items()):
    print(f"Dish #{counter} -> {key}{value}")


#[2,4,6] if int(input("enter an integer:"))%2==0 print("even"); else[1,3,5]

''' a ..b ..c..d...f'''

#A'if grade >= 90 else('b'if grade>=80 else('c'if grade>=70 else('d'))) 




}

# فك العناصر بشكل صحيح وسلس
for counter, (key, value) in enumerate(foods_dictionary.items()):
    print(f"Dish #{counter} -> {key}{value}")


#[2,4,6] if int(input("enter an integer:"))%2==0 print("even"); else[1,3,5]

#''' #a ..b ..c..d...f'''

#A'if grade >= 90 else('b'if grade>=80 else('c'if grade>=70 else('d'))) 


'''

'''
'''
for counter in range(1,22):
    if counter%2==0:
     print(f"{counter} is even" )
    continue 
print(f'{counter} is odd')

for letter in"this is apple":
   if letter =='1':
     continue 
     pass
print(letter)


foods =['foul','falafel','batata','pickels']
for food in foods:
   if food == 'batata':
      print("i dont like batata")
      break
   print("i like other foods")

'''

#if True:
   #pass























































































''' 

''' 

#text = '''this is sample text with several  words ',
#'this is more sample text with some different words ', 
#'that is also another text with other differnet words'''
#print (text.split())

#word_counts={}




#word ='this'
#for word in text.split():
#    if word in word_counts:
#       word_counts[word]+=1
#else:
#    word_counts[word]=1

#''' #password generator 
#mac address port scanner '''


'''
'''
'''
for word in text.split():
    if word in word_counts:
       word_counts[word]+=1
    else:
         word_counts[word]=1
print(word_counts.items())

for word,count in word_counts.items():
    print(f'{word:<12} :{count}')      
    print(len(word_counts))
'''
'''
'''













































'''
def _greeting():
   name=input(" what is your name")
   print(f'welcome to python{name}')
_greeting()
'''
def generate_greeting(username, title=""):
    # Add a space after the title if one is provided, otherwise leave it blank
    formatted_title = f"{title.title()} " if title else ""
    
    return f"Welcome to Python, {formatted_title}{username.title()}!"
# You can now save the results to variables and use them anywhere
user1 = generate_greeting("sarah", "Ms.")
user2 = generate_greeting("smith", "Dr.")
user3 = generate_greeting("alex") # Uses the default empty title

print(user1)
print(user2)
print(user3)
















































# you can set a default parameter
#def pets(owner_name,pets_name='mindle'):
#   print(f'hi {owner_name.title()} please take care of {pets_name.title()}')


'''
def pets2(owner_name='', pet_name=''):
    return f"Hi {owner_name.title()}, please take care of {pet_name.title()}."
print(pets2('ahmed'))

def fullname(fname='x',mname='y',lname='z'):
    return f'your fullname is:{fname.title()}{mname.title()}{lname.title()}'
print(fullname("magnus"))
'''
'''
def fullname(fname,lname,mname=""):
 if mname:
    fname=f"your full name is :"{fname.title()}{mname.title()}{lname.title()}
   '''

def average(*args):
   return sum(args)/len(args)
print(average(1,2,3,133,190))







'''
def try_to_mod_global():
    x=3.5
print("x printed",x)
print(try_to_mod_global())
'''
def mod_global():
    global x;
    x="hello"
    print("x printed from mod",x)
    print(mod_global)


y=16
print(id(y))      
          
def cube(number):
    print('id (number):',id(number))
    return number **3       
print(cube(y))         
          
print(cube(13))       
'''      
def cuber(x):
    my_list=[1,2,4] 
result = map(cuber,my_list)
print(list(result))      
newresult=[]
for item in my_list
'''



#lambda a,b,q:a+b+q +10
print(lambda a,b,q:a+b+q +10)
f= lambda x:x**2 
print(f(2))




my_list =[2,3,4]
# def cuber(X):
# i dont need def cuber any more i already have lambda
result =list(map(lambda x:x**3,my_list))
print(result)





the_rap=["ahmed","magdi ","hassan","jamal"]
the_rap.sort(key=lambda name:name.split(" ")[-1])

print(the_rap)


# assign first func to variable use that variable to another one
def myfunc(n):
    return lambda a:a*n
my_double = myfunc(2)
print(my_double(11))


# remeber this 
#lambda x,y :3 *(x**2)+2*y-5












'''

def do_math():
    print('sum',22+40)
    print('inside the body ')
do_math()

def mul():
    print(4*92)
mul()
def add(a,b,c):
    print('sum is :'  ,a+b)


add(33,23,323)
def print_name(fname,lname):
    print(f" first name is {fname} last name ie {lname}")


a=12
b=33
c=444
add(a,b,c)
def print_prime_numbers(n):
   for n in range(2,10):
    for x in range(2,n):
     if n%x==0:
      print(n,'equals',x,'*',n//x)
    break
   else: 
    print(n,"is prime num")
    
    
a=65
def add():  
    global x
    x=90
    print("inside add func x=",x) 
add()    
print("outside if teh func a=",a)  
print("X= ",x)
    
    
'''
    
    
    
    
 
''' 
class VR:
    pass
    vr="VR"
    def__init__(self, seeing):
    self.seeing =seeing
    self.status ="Seeking"
print(dir(VR))'''
'''
class dog:
     def bark(self):
         print("hoa ")
print(dog.bark()) 
dog1=dog()
 
 '''
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
def is_pal(x):
    temp=x[:]
    temp.reverse()

    return temp == x

def silly(n):
# asumes n is an int>0
 for i in range(n):
    result =[]
    elem =input("enter element:")
    result.append(elem)
    if is_pal(result):
       print("yes")
    else:
       print("no")
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
    
# why if in the last def_ print_prime_numbers(n): is not indented?
# because it is part of the outer function's scope, not the inner loop's scope
# explain the n%x ==0 it means that that number is not prime like even number
# if n is divisible by x, then n is not a prime number
# for example, 4 % 2 == 0 means 4 is not prime
# why we did for x in range(2,n): because we want to check all possible divisors of n
#sicp mit book see it as abstracting away the details like this
# in math, we often define functions in terms of their inputs and outputs, without worrying about the implementation details
# sicp is explain as pyramids of abstractions
# in scheme, we can define a function to check for prime numbers without specifying the details of the algorithm
''' the final code is in scheme like the def print_prime_numbers(n):
(define (print-prime-numbers n)
  (for ([i (in-range 2 n)])
    (if (prime? i)
        (display i)
        (display "not prime"))))
) and that tells us alot like how we can abstract away the details of the algorithm and focus on the high-level structure of the code.
in trying to explain it to get more of the mastering cs fundementals so it helps to use these kinds of abstractions.
like example in discrete math, we can define a function to check for prime numbers without specifying the details of the algorithm.
like math proof if x is prime then it has no divisors other than 1 and itself.
so y should also have no divisors other than 1 and itself.
thus, if we can prove that x is prime, we can conclude that y is also prime.
and for all primes p, p + 2 is also prime (this is known as the twin prime conjecture).
and that proofs when we put 1  in the variable it becomes 2, which is prime.
and so on 5 becomes 7, which is also prime.
  so hackers do this alot like the discovring some one goal code in python
we know that prime numbers have a specific pattern and can be generated using algorithms.
 and that pattern comes in several forms, such as the Sieve of Eratosthenes or trial division.
or brute force checking.the code is not prime i wanna real code of know how hackers think mathmatically so
in 58 lines: class PrimeChecker:
    def __init__(self, n):
        self.n = n#  this for declaring the number to check

    def is_prime(self):
        if self.n <= 1:
            return False
        for i in range(2, int(self.n**0.5) + 1):
            if self.n % i == 0:
                return False
        return True
in c pl we can do it like this: 
#include <stdio.h>
#include <math.h>

int is_prime(int n) {
    if (n <= 1) return 0;
    for (int i = 2; i <= sqrt(n); i++) {
        if (n % i == 0) return 0;
    }
    return 1;
}

int main() {
    int num = 29;
    if (is_prime(num)) {
        printf("%d is prime\n", num);
    } else {
        printf("%d is not prime\n", num);
    }
    return 0;
}'''




foods =['foul','falafel','batata','pickels']
for food in foods:
   if food == 'batata':
      print("i dont like batata")
      break
   print("i like other foods")



#if True:
   #pass





def print_prime_numbers(n):
   for n in range(2,10):
    for x in range(2,n):
     if n%x==0:
      print(n,'equals',x,'*',n//x)
    break
   else: 
    print(n,"is prime num")
# why if in the last def_ print_prime_numbers(n): is not indented?
# because it is part of the outer function's scope, not the inner loop's scope
# explain the n%x ==0 it means that that number is not prime like even number
# if n is divisible by x, then n is not a prime number
# for example, 4 % 2 == 0 means 4 is not prime
# why we did for x in range(2,n): because we want to check all possible divisors of n
#sicp mit book see it as abstracting away the details like this
# in math, we often define functions in terms of their inputs and outputs, without worrying about the implementation details
# sicp is explain as pyramids of abstractions
# in scheme, we can define a function to check for prime numbers without specifying the details of the algorithm
''' the final code is in scheme like the def print_prime_numbers(n):
(define (print-prime-numbers n)
  (for ([i (in-range 2 n)])
    (if (prime? i)
        (display i)
        (display "not prime"))))
) and that tells us alot like how we can abstract away the details of the algorithm and focus on the high-level structure of the code.
in trying to explain it to get more of the mastering cs fundementals so it helps to use these kinds of abstractions.
like example in discrete math, we can define a function to check for prime numbers without specifying the details of the algorithm.
like math proof if x is prime then it has no divisors other than 1 and itself.
so y should also have no divisors other than 1 and itself.
thus, if we can prove that x is prime, we can conclude that y is also prime.
and for all primes p, p + 2 is also prime (this is known as the twin prime conjecture).
and that proofs when we put 1  in the variable it becomes 2, which is prime.
and so on 5 becomes 7, which is also prime.
  so hackers do this alot like the discovring some one goal code in python
we know that prime numbers have a specific pattern and can be generated using algorithms.
 and that pattern comes in several forms, such as the Sieve of Eratosthenes or trial division.
or brute force checking.the code is not prime i wanna real code of know how hackers think mathmatically so
in 58 lines: class PrimeChecker:
    def __init__(self, n):
        self.n = n#  this for declaring the number to check

    def is_prime(self):
        if self.n <= 1:
            return False
        for i in range(2, int(self.n**0.5) + 1):
            if self.n % i == 0:
                return False
        return True
in c pl we can do it like this: 
#include <stdio.h>
#include <math.h>

int is_prime(int n) {
    if (n <= 1) return 0;
    for (int i = 2; i <= sqrt(n); i++) {
        if (n % i == 0) return 0;
    }
    return 1;
}

int main() {
    int num = 29;
    if (is_prime(num)) {
        printf("%d is prime\n", num);
    } else {
        printf("%d is not prime\n", num);
    }
    return 0;
}'''

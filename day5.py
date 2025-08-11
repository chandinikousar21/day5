#PRIME NUMBER#
#m= int(input())
#n=int(input())
#if m>n:
 #   print("enter valid range")
#elif (m<0 and n<=1):
 #   print("enters valid range")    
#else:
 #   for i in range(m,n+1):
  #      is_prime(i)    
# m = -10 n = 10

#RETURNING A VALUE#
#def add(x,y):
 #   return (x+y)

#a= int(input())
#b = int(input())

#c = add(a,b)
#print(c)

#ARGUMENTS#
#def greet(arg_1="Hi",arg_2="Ram"):
 #   print(arg_1+" "+arg_2)
#greeting = input()
#name = input()
#greet(arg_2=name)

#FACTORIAL USING RECURSION("COGNIZANT")
#def fact(n):
#    if n <=1 :
 #       return 1
  #  return n*fact(n-1)

#n=int(input())
#print(fact(n))

#WRITE A PROGRAM FOR SUM OF FIRST 10 NATURAL NUMBERS USING RECURSION#
#def print_natural_number(n):
 #   if n > 0:
  #      print_natural_number(n-1)
   #     print(n, end=' ')
#print("first 10 natural numbers:")
#print_natural_number(10) 
         
#FIBONACCI SEARCH#
#def fibb(n):
 #   if n <=0 :
  #      return 0
   # if n == 1:
    #    return 1
    #return fibb(n-1) + fibb(n-2)

#n=int(input())
#for i in range(n):
 #   print(fibb(i))
#DICTIONARY#
#dict_a={
#"name":"teja"
#"age":15
#}
###COMPLIANT###
#class AmazonService:
 #   def __init__(self,name,agentid,custId):
  #      self.custId = custId
   #     self.Agentname = agentName
    #    self.agentId = agentid

#agentName = "sai"
#AgentId = 1

#compliant = input("Enter your issue :")
#customerId = int(input("enter cust id :"))
#while compliant:
 #   Agent1 = AmazonService(agentName,AgentId,customerId)
  #  compliant = False
#print(Agent1.agentId,"agent is handling customerId :",Agent1.custId)
#INHERITANCE##
#class c:
 #   def spec(self):
  #      self.ram = "12gb"
   #     self.rom = "512gb"
#class vivo(c):
 #   print(c,spec())
  #  class I

    
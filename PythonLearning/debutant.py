
'''
    pour declarer une fonction il faut tout d'abord 
    il faut utiliser le mot cle def 
    ensuite le nom de la fonction 
    les parameters 
    l'instruction a executer 
'''

#lambda arguments : expression
def myfunc(n):
  return lambda a : a - n

mydoubler = myfunc(2)

print(mydoubler(11))

import random as rd

def nuns(n):
  num = []
  for i in range(n):
    num.append(rd.randint(1,100))
  return num

def selection_sort(num):
  n = len(num)
  for i in range(n-1):
    n = len(num)
    posicao_menor = i
    for p in range(i+1,n):
      if num[p]<num[posicao_menor]:
        posicao_menor = p
  return num
       
#Programa principal
n = int(input("Qtd de n°: "))

numeros = nuns(n)
print(" ".join(map(str,numeros)))

ord = selection_sort(numeros)
print(ord)
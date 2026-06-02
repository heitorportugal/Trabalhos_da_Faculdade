import random as rd

def nuns(n):
  num = []
  for i in range(n):
    num.append(rd.randint(1,100))
  return num

def selection_sort(num):
  n = len(num)
  for i in range(n-1):
    posicao_menor = i
    for p in range(i+1,n):
      if num[p]<num[posicao_menor]:
        posicao_menor = p
    temp = num[i]
    num[i] = num[posicao_menor]
    num[posicao_menor] = temp

  return num
       
#Programa principal
n = int(input("Qtd de itens: "))

numeros = nuns(n)
print(" ".join(map(str,numeros)))

ord = selection_sort(numeros)
print(" ".join(map(str,ord)))
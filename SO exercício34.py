import os

valor: int = 0
dir: str = ""
arq: str =""
arq2: str = ""

dir = "/tmp/exercícios/"
os.makedirs (dir, exist_ok=True)
os.chmod (dir, 0o744)

arq = "ex34.txt"


def main():
 contador: int = 0
 result: int = 0
 valor = int(input("Qual o número entre 1 e 10?"))
 while valor <1 or valor >10:
     valor = int(input("Qual o número entre 1 e 10?"))
 result = mult(valor, contador)

def mult(vlr, tab):
   res: int = 0
   for tab in range (1, 11):
      res = vlr * tab
      result = res
      grava (tab, result)
   res = vlr * tab
   return  result 
   
def grava (c, rslt):
   global dir
   global arq
   file: str = "" 
   tipo: str = ""
   enc: str = ""
   linha: str = ""

   arquivo = dir + arq
   linha = str(rslt) + "\n"
   if (os.path.exists(dir)) and (os.path.isdir(dir)):
      tipo = "w"
      enc = "utf-8"
      if (os.path.exists(arquivo)) and c>0:
         tipo = "a"
      with open (arquivo, tipo, encoding= enc) as file:
         file.write(linha)
           

if __name__ == "__main__":
   main()
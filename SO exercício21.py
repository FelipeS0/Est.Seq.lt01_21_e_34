import os

nota1: float = 0.0
nota2: float = 0.0
nota3: float = 0.0
nota4: float = 0.0
valor_media: float = 0.0
dir: str = ""
arq: str = ""
nome: str = ""

dir = "/tmp/exercícios/"
arq = "ex21.txt"
os.makedirs(dir, exist_ok=True)
os.chmod(dir,0o744)

def main():
    contador: int = 0
    for contador in range (1, 6):
     entrada()

def entrada():
 global nome
 global nota1
 global nota2
 global nota3
 global nota4
 global valor_media

 nome = str(input("Nome do Aluno: "))
 nota1 = float(input("Qual a sua primeira nota? "))
 nota2 = float(input("Qual a sua segunda nota? "))
 nota3 = float(input("Qual a sua terceira nota? "))
 nota4 = float(input("Qual a sua quarta nota? "))
 valor_media = med(nota1, nota2, nota3, nota4)
 print (valor_media)
 cadastro(nome, nota1, nota2, nota3, nota4, valor_media)

def med(n1, n2, n3, n4):
  média_aritmética: float = 0.0
  media: float = 0.0
  média_aritmética = (n1 + n2 + n3 + n4)/4
  media = média_aritmética 
  return media

def cadastro(nm, nt1, nt2, nt3, nt4, vlr_med):
  global dir
  global arq

  linha: str = ""
  linha = nm + " ; " + str(nt1) + " ; " + str(nt2) + " ; " + str(nt3) + " ; " + str(nt4) + " ; " + str(vlr_med) + "\n"
  EscreveArq(dir, arq, linha)

def EscreveArq(caminho, arquivo, linha_arq):
  file: str = ""
  enc: str = ""
  tipo: str = ""
  repositório = caminho + arquivo
  if os.path.exists(caminho) and os.path.isdir(caminho):  
    tipo = "w"
    enc = "utf-8"
    if os.path.exists(repositório):
      tipo = "a"
  with open (repositório,tipo, encoding=enc) as file:
     file.write (linha_arq)

if __name__ == "__main__":
   main()     
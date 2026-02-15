class Pessoa:
    def __init__(self, nome, idade, altura): # O método __init__ é um construtor que é chamado automaticamente quando um objeto da classe é criado. Ele recebe os parâmetros nome, idade e altura e os atribui aos atributos self.nome, self.idade e self.altura do objeto.
        self.__nome = nome #o atributo self.nome é atribuído ao valor do parâmetro nome, o atributo self.idade é atribuído ao valor do parâmetro idade e o atributo self.altura é atribuído ao valor do parâmetro altura. Esses atributos armazenam as informações do nome, da idade e da altura da pessoa.
        self.__idade = idade
        self.altura = altura # O atributo self.altura é atribuído ao valor do parâmetro altura.

    def apresentar(self):# O método apresentar é uma função definida dentro da classe Pessoa que tem acesso aos atributos do objeto (self.nome, self.idade e self.altura). Ele imprime uma mensagem de apresentação usando esses atributos.
        print(f"Olá, meu nome é {self.__nome}, tenho {self.__idade} anos e {self.altura} metros de altura.")
#__.nome encapsula o atributo nome, tornando-o privado e acessível apenas dentro da classe. Isso é feito para proteger o nome de ser modificado diretamente de fora da classe, garantindo que ele seja acessado e modificado apenas por meio de métodos controlados, como o método get_nome.
    def get_nome(self): # O método get_nome é um método getter que retorna o valor do atributo self.nome. Ele é usado para acessar o nome da pessoa de forma controlada, permitindo que o nome seja lido, mas não modificado diretamente.
        return self.__nome
    
    def set_idade(self, nova_idade):
        if nova_idade < 40: # O método set_idade é um método setter que recebe um parâmetro nova_idade e atribui esse valor ao atributo self.idade. Ele é usado para modificar a idade da pessoa de forma controlada, permitindo que a idade seja atualizada, mas não acessada diretamente.
            self.__idade = nova_idade
 # O método set_idade inclui uma verificação para garantir que a nova idade seja menor que 40 antes de atualizar o atributo self.idade. Isso é feito para impor uma restrição na idade da pessoa, garantindo que ela não seja atualizada para um valor considerado inválido ou indesejado.   
p1 = Pessoa("João", 30, 1.75) # Criando um objeto da classe Pessoa chamado p1, passando os valores "João", 30 e 1.75 para os parâmetros nome, idade e altura do método __init__.
p1.apresentar() # Chamando o método apresentar do objeto p1, que irá imprimir a mensagem de apresentação com as informações do nome, idade e altura de João.

p2 = Pessoa("Maria", 25, 1.65) # Criando outro objeto da classe Pessoa chamado p2, passando os valores "Maria", 25 e 1.65 para os parâmetros nome, idade e altura do método __init__.
p2.apresentar() # Chamando o método apresentar do objeto p2, que irá

print(p1.get_nome())
 # Chamando o método get_nome do objeto p1, que irá retornar o valor do atributo self.nome, que é "João". O resultado será impresso na tela.

class Aluno(Pessoa): # A classe Aluno é definida como uma subclasse da classe Pessoa, o que significa que ela herda os atributos e métodos da classe Pessoa. Isso permite que a classe Aluno tenha acesso aos atributos nome, idade e altura, bem como ao método apresentar, sem precisar redefini-los.
    def __init__(self, nome, idade, altura, matricula): # O método __init__ da classe Aluno é definido para receber um parâmetro adicional chamado matricula, além dos parâmetros nome, idade e altura herdados da classe Pessoa. Ele chama o método __init__ da classe Pessoa usando super().__init__(nome, idade, altura) para inicializar os atributos herdados e depois atribui o valor do parâmetro matricula ao atributo self.matricula.
        super().__init__(nome, idade, altura) # O uso de super() permite que a classe Aluno chame o método __init__ da classe Pessoa para garantir que os atributos nome, idade e altura sejam inicializados corretamente.
        self.matricula = matricula # O atributo self.matricula é atribuído ao valor do parâmetro matricula, armazenando a matrícula do aluno.

    def estudante(self): # O método estudante é definido para imprimir uma mensagem indicando que o aluno é um estudante, usando o atributo self.matricula para mostrar a matrícula do aluno.
        print(f"Sou um estudante com matrícula {self.matricula}.")

aluni1 = Aluno("Carlos", 20, 1.80, "2023001") # Criando um objeto da classe Aluno chamado aluni1, passando os valores "Carlos", 20, 1.80 e "2023001" para os parâmetros nome, idade, altura e matricula do método __init__.
aluni1.estudante() # Chamando o método estudante do objeto aluni1,

class Carro:
    def __init__(self, modelo, placa, ano):
        self.modelo = modelo
        self.placa = placa
        self.ano = ano
    
    def mostrar_placa(self):
        print(f"Placa: {self.placa}")

carro1 = Carro("Toyota Corolla", "ABC1234", 2022)
carro1.mostrar_placa()


a = 10
b = 7

try:
    resultado = a / b
    print(f"Sucesso: {a} / {b} = {resultado}")
except ZeroDivisionError:
    print("Erro: Divisão por zero não é permitida.")
except Exception as e:
    print(f"Erro: {e}")
finally:
    print("Operação finalizada.")

def dividir(a,b):
    r = 0
    try: 
        r = a / b
        return print(r)
    except ZeroDivisionError:
        print("Erro: Divisão por zero não é permitida.")
    except:
        print("Erro: Ocorreu um erro inesperado.")
    finally:
        print("Operação de divisão concluída.")

dividir(4,2)
print(dividir(4,'a'))

def pure_increments(element, index):
    new_element = element.copy()
    new_element[index] += 1 
    return new_element  

lidts = [1,2,3,4,5,6,7,8,9,10]

print(pure_increments(lidts, 0))

print(lidts)

for i in range(0, 51):
    if i % 2 == 0:
        print(i)

inicio = int(input("Digite o início do intervalo: "))
fim = int(input("Digite o fim do intervalo: "))

for num in range(inicio, fim + 1):
    if num % 2 == 0:
        print(num)


i = 0
while i < 10:   
    print(i, end=" ")
    i += 1

planetas = ["Mercúrio", "Vênus", "Terra", "Marte", "Júpiter", "Saturno", "Urano", "Netuno"]
print(planetas) 

for planeta in planetas:
    print("Planeta:", planeta)

for i in range(12):
    print("i =", i)


hora = 12   
humor = "sedento"
if humor == "sono" and hora < 10:
    print("café")
elif humor == "sedento" and hora < 4:
    print("limonada")
else:
    print("água")

from collections import deque
frutas = ["maçã", "banana", "laranja", "uva", "morango", "melancia"]
print(frutas)

# Lista
print("--- LISTA ---")
print(frutas)
frutas.append("abacaxi")
print(frutas)
frutas.pop()
print(frutas)

# Pilha (Stack)
print("\n--- PILHA ---")
pilha = []
pilha.append("maçã")
pilha.append("banana")
pilha.append("laranja")
print(pilha)
pilha.pop()
print(pilha)

# Fila (Queue)
print("\n--- FILA ---")
fila = deque()
fila.append("maçã")
fila.append("banana")
fila.append("laranja")
print(fila)
fila.popleft()
print(fila)

print("\n--- PERCORRENDO A LISTA ---")
for fruta in frutas:
    print(fruta)    

    print("\n--- FILTRANDO FRUTAS ---")
    for fruta in frutas:
        if fruta == "maçã" or fruta == "laranja":
            print(fruta)

numeros = 1
while numeros <= 55:
    print(numeros)
    numeros += 1


nota = 7

if nota >= 7:
    print("Aprovado")   
else:    
    print("Reprovado")

frutas = ["maçã", "banana", "laranja", "uva"]
print(frutas)

for fruta in frutas:
    print(fruta)

from collections import deque

pilha = []
pilha.append("Primeiro elemento")   
pilha.append("Segundo elemento")
pilha.append("Terceiro elemento")
pilha.append("Quarto elemento")
print(pilha)  # Exibe a pilha atual 
pilha.pop()  # Remove o último elemento da pilha que entrou na lista.
print(pilha)  # Exibe a pilha após remover o último elemento

fila = deque()
fila.append("Primeiro elemento")
fila.append("Segundo elemento") 
fila.append("Terceiro elemento")
fila.append("Quarto elemento")
print(fila)  # Exibe a fila atual
fila.popleft()  # Remove o primeiro elemento da fila que entrou na lista.
print(fila)  # Exibe a fila após remover o primeiro elemento

# Lista de alunos
alunos = [
    "João Silva",
    "Maria Santos",
    "Pedro Oliveira",
    "Ana Costa",
    "Lucas Ferreira"
]

# Exibindo a lista
print(alunos)

alunos.append("Carlos Mendes")
print(alunos)

alunos.append("Cristian Vanzuita")
print(alunos)

alunos.pop(6)
print(alunos)

alunos.append("Cristian Vanzuita")
print(alunos)

# Dicionário de alunos com índice
alunos_dict = {i: aluno for i, aluno in enumerate(alunos)}

# Pesquisar um aluno específico
nome_pesquisado = "Cristian Vanzuita"
for indice, nome in alunos_dict.items():
    if nome == nome_pesquisado:
        print(f"Aluno encontrado: {nome} (índice: {indice})")
        break
else:
    print("Aluno não encontrado")
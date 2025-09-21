import time
import os

class Node:
    """
    Representa um nó na lista encadeada. Cada nó tem um dado (data)
    e uma referência para o próximo nó (next).
    """
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """
    Implementa a estrutura de dados de Lista Encadeada.
    """
    def __init__(self):
        self.head = None

    def adicionar(self, data, position):
        """
        Adiciona um novo nó com 'data' na 'position' especificada.
        """
        new_node = Node(data)

        if position < 0:
            print(f"ERRO: Posicao {position} e invalida.")
            return

        if position == 0:
            new_node.next = self.head
            self.head = new_node
            print(f"INFO: Valor {data} adicionado na posicao {position}.")
            return

        current_node = self.head
        current_position = 0

        # Navega até o nó anterior à posição de inserção
        while current_node is not None and current_position < position - 1:
            current_node = current_node.next
            current_position += 1

        if current_node is None:
            print(f"ERRO: Posicao {position} e invalida ou fora do alcance da lista.")
        else:
            new_node.next = current_node.next
            current_node.next = new_node
            print(f"INFO: Valor {data} adicionado na posicao {position}.")

    def remover(self, data):
        """
        Remove o primeiro nó encontrado que contém o 'data' especificado.
        """
        current_node = self.head
        previous_node = None

        if current_node is None:
            print(f"ERRO: Nao e possivel remover o valor {data}, pois a lista esta vazia.")
            return

        # Caso o nó a ser removido seja o primeiro (head)
        if current_node.data == data:
            self.head = current_node.next
            print(f"INFO: Valor {data} removido da lista.")
            return

        # Procura pelo nó que contém o dado
        while current_node is not None and current_node.data != data:
            previous_node = current_node
            current_node = current_node.next

        if current_node is None:
            print(f"ERRO: Valor {data} nao encontrado na lista.")
        else:
            # Remove o nó religando o anterior ao próximo
            previous_node.next = current_node.next
            print(f"INFO: Valor {data} removido da lista.")

    def imprimir_lista(self):
        """
        Imprime todos os valores da lista no console.
        """
        current_node = self.head
        
        if current_node is None:
            print("Lista atual: (vazia)")
            return

        nodes = []
        while current_node is not None:
            nodes.append(str(current_node.data))
            current_node = current_node.next
        
        print("Lista atual: " + " ".join(nodes))

def executar_comandos(nome_arquivo_comandos, lista):
    """
    Lê e executa os comandos (A, R, P) de um arquivo de texto.
    """
    try:
        with open(nome_arquivo_comandos, 'r') as arquivo:
            print("\n--- Executando Comandos do Arquivo ---")
            for linha in arquivo:
                # Ignora linhas vazias ou comentários
                linha = linha.strip()
                if not linha or linha.startswith('#'):
                    continue

                print(f"> {linha}") # Mostra o comando
                
                partes = linha.split()
                acao = partes[0].upper()

                try:
                    if acao == 'A':
                        if len(partes) == 3:
                            numero = float(partes[1])
                            posicao = int(partes[2])
                            lista.adicionar(numero, posicao)
                        else:
                            print("ERRO DE SINTAXE: Para adicionar, use o formato: A [numero] [posicao]")
                    
                    elif acao == 'R':
                        if len(partes) == 2:
                            numero = float(partes[1])
                            lista.remover(numero)
                        else:
                             print("ERRO DE SINTAXE: Para remover, use o formato: R [numero]")

                    elif acao == 'P':
                        lista.imprimir_lista()
                    
                    else:
                        print(f"ERRO: Acao invalida '{partes[0]}' encontrada no arquivo.")

                except (ValueError, IndexError):
                     print("ERRO DE SINTAXE: Verifique os numeros e o formato do comando.")

            print("--------------------------------------\n")

    except FileNotFoundError:
        print(f"ERRO: Nao foi possivel abrir o arquivo de comandos '{nome_arquivo_comandos}'.")


def main():
    """
    Função principal que orquestra a execução do programa.
    """
    # --- Inicia a medição de tempo ---
    start_real = time.perf_counter()
    # os.times() retorna o tempo de CPU gasto pelo processo.
    # .user -> tempo em modo de usuário; .system -> tempo em modo de sistema (kernel)
    start_times = os.times()

    # 1. Carregar a lista inicial
    lista = LinkedList()
    nome_arquivo_lista = "lista_inicial.txt"
    try:
        with open(nome_arquivo_lista, 'r') as arquivo:
            # Lê todos os números do arquivo, mesmo que separados por espaços ou quebras de linha
            conteudo = arquivo.read().split()
            if conteudo:
                valores_iniciais = [float(valor) for valor in conteudo]
                for i, valor in enumerate(valores_iniciais):
                    lista.adicionar(valor, i)
            
                print(f"\nLista inicial carregada do arquivo '{nome_arquivo_lista}':")
                lista.imprimir_lista()
            else:
                print(f"AVISO: Arquivo '{nome_arquivo_lista}' encontrado, mas esta vazio.")

    except FileNotFoundError:
        print(f"AVISO: Arquivo '{nome_arquivo_lista}' nao encontrado. A lista comecara vazia.")
    except ValueError:
        print(f"ERRO: O arquivo '{nome_arquivo_lista}' contem dados invalidos (nao numericos).")

    # 2. Executar comandos do arquivo
    executar_comandos("comandos.txt", lista)

    print("Programa encerrado. Calculando tempos...")

    # --- Finaliza a medição de tempo ---
    end_real = time.perf_counter()
    end_times = os.times()
    
    # Calcula a duração
    real_duration = end_real - start_real
    user_duration = end_times.user - start_times.user
    sys_duration = end_times.system - start_times.system
    
    # --- Imprime os resultados ---
    print("\n--- Tempos de Execucao ---")
    print(f"real\t{real_duration:.3f}s")
    print(f"user\t{user_duration:.3f}s")
    print(f"sys\t{sys_duration:.3f}s")


# Ponto de entrada do programa
if __name__ == "__main__":
    main()
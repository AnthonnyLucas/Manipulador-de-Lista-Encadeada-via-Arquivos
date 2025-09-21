# Manipulador-de-Lista-Encadeada-via-Arquivos
Este projeto apresenta uma implementação da estrutura de dados de lista encadeada em Python, com um sistema de manipulação totalmente orientado por arquivos de texto. O programa inicializa a lista a partir de um arquivo lista_inicial.txt e, em seguida, executa sequencialmente os comandos de adição, remoção e impressão contidos em comandos.txt. A solução foi projetada para ser robusta, tratando erros como a tentativa de adicionar ou remover elementos em posições inválidas sem interromper a execução. Ao final do processo, o script realiza uma medição de performance, reportando os tempos de execução real, user e sys, oferecendo uma visão completa do desempenho das operações.
## 📝 Descrição

Este projeto é uma implementação em Python da estrutura de dados de lista encadeada. O programa é totalmente controlado por arquivos de texto:

1.  **Inicialização**: A lista é populada inicialmente com dados de um arquivo `lista_inicial.txt`.
2.  **Execução**: Uma série de comandos para adicionar, remover e imprimir elementos é lida e executada a partir do arquivo `comandos.txt`.

Além da manipulação da estrutura, o script mede e exibe o tempo total de execução, detalhando os tempos **real**, **user** e **sys**.

## ✨ Funcionalidades

-   **Estrutura de Dados**: Implementação de uma lista encadeada simples com as operações fundamentais.
-   **Controle por Arquivos**: Carga inicial e execução de comandos totalmente baseadas em arquivos de texto.
-   **Tratamento de Erros**: O programa lida com comandos inválidos (ex: adicionar em posição inexistente, remover valor ausente) sem travar, apenas reportando o erro e continuando para a próxima instrução.
-   **Medição de Performance**: Cálculo preciso do tempo de execução do script.

## 🛠️ Requisitos

-   Python 3.6 ou superior.
-   Nenhuma dependência externa é necessária. Todas as bibliotecas utilizadas (`time`, `os`) são padrão do Python.

## 🚀 Como Executar

Siga os passos abaixo para rodar o projeto em sua máquina local.

### Passo 1: Baixar o Código

Clone o repositório para a sua máquina usando o comando git:
```bash
git clone [https://URL-DO-SEU-REPOSITORIO.git](https://URL-DO-SEU-REPOSITORIO.git)
```
*Substitua `URL-DO-SEU-REPOSITORIO.git` pela URL real do seu projeto.*

Ou, se preferir, baixe o arquivo ZIP do projeto e extraia-o em uma pasta de sua escolha.

### Passo 2: Navegar para a Pasta do Projeto

Abra um terminal e acesse a pasta que você acabou de clonar/extrair:
```bash
cd nome-da-pasta-do-projeto
```

### Passo 3: Criar os Arquivos de Entrada

Na raiz do projeto (na mesma pasta onde está o `script.py`), crie os dois arquivos de texto a seguir:

-   `lista_inicial.txt`
-   `comandos.txt`

Popule estes arquivos com os dados desejados, seguindo a estrutura detalhada na próxima seção.

### Passo 4: Executar o Script

Com os arquivos de entrada prontos, execute o programa com o seguinte comando no terminal:
```bash
python script.py
```
O resultado das operações e a medição de tempo serão exibidos diretamente no seu terminal.

## 📂 Estrutura dos Arquivos de Entrada

### `lista_inicial.txt`
Este arquivo deve conter os números que irão compor a lista inicial. Os números podem ser separados por espaços ou quebras de linha.

**Exemplo:**
```txt
10 25.5 30 42 50.1
```

### `comandos.txt`
Este arquivo contém a sequência de ações a serem executadas na lista. Cada linha representa um comando. Linhas vazias ou iniciadas com `#` são ignoradas.

**Formatos de Comando:**

-   **Adicionar**: `A [numero] [posicao]`
    -   `A 15 2` (Adiciona o número `15` na posição `2`)
-   **Remover**: `R [numero]`
    -   `R 30` (Remove a primeira ocorrência do número `30`)
-   **Imprimir**: `P`
    -   `P` (Imprime o estado atual da lista no console)

**Exemplo:**
```txt
# Adiciona o valor 99 na posicao 2
A 99 2

# Imprime a lista para ver a alteração
P

# Remove o valor 42
R 42

# Tenta remover um valor que não existe (gerará um erro)
R 123

# Imprime o estado final da lista
P
```

## 📄 Exemplo de Saída

Usando os arquivos de exemplo acima, a saída no console será:

```console
Lista inicial carregada do arquivo 'lista_inicial.txt':
INFO: Valor 10.0 adicionado na posicao 0.
INFO: Valor 25.5 adicionado na posicao 1.
INFO: Valor 30.0 adicionado na posicao 2.
INFO: Valor 42.0 adicionado na posicao 3.
INFO: Valor 50.1 adicionado na posicao 4.
Lista atual: 10.0 25.5 30.0 42.0 50.1

--- Executando Comandos do Arquivo ---
> A 99 2
INFO: Valor 99.0 adicionado na posicao 2.
> P
Lista atual: 10.0 25.5 99.0 30.0 42.0 50.1
> R 42
INFO: Valor 42.0 removido da lista.
> R 123
ERRO: Valor 123.0 nao encontrado na lista.
> P
Lista atual: 10.0 25.5 99.0 30.0 50.1
--------------------------------------

Programa encerrado. Calculando tempos...

--- Tempos de Execucao ---
real    0.001s
user    0.000s
sys     0.000s
```

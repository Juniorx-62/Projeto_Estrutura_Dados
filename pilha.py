# pilha.py
# Implementação de uma Pilha (Stack), com nós e ponteiros.

class No: # Cria cada elemento da pilha.
    """Um nó da pilha: guarda um valor e aponta para o nó de baixo."""

    def __init__(self, valor):
        self.valor = valor
        self.abaixo = None  # ponteiro para o próximo nó (o que está embaixo)


class Pilha: # Implementa a estrutura de dados do tipo Pilha.
    """Pilha LIFO (o último a entrar é o primeiro a sair)."""

    def __init__(self):
        self.topo = None     # começa vazia, então o topo não aponta para ninguém
        self.tamanho = 0

    def vazia(self):
        return self.topo is None

    def push(self, valor):
        """Empilha: cria um nó novo que passa a ser o topo."""
        novo = No(valor)
        novo.abaixo = self.topo   # o novo nó aponta para o antigo topo
        self.topo = novo          # e o topo agora é o novo nó
        self.tamanho += 1

    def pop(self):
        """Desempilha: remove o topo e devolve o valor dele."""
        if self.vazia():
            raise IndexError("A pilha está vazia")
        removido = self.topo
        self.topo = removido.abaixo   # o topo desce um nó
        self.tamanho -= 1
        return removido.valor

    def percorrer(self):
        """Devolve os valores do topo até a base, sem alterar a pilha.
        Serve só para mostrar a pilha na tela do navegador."""
        valores = []
        atual = self.topo
        while atual is not None:
            valores = valores + [atual.valor]
            atual = atual.abaixo
        return valores

    def peek(self):
        """Mostra o valor do topo sem remover."""
        if self.vazia():
            raise IndexError("A pilha está vazia")
        return self.topo.valor

# editor.py
# Editor de texto simples com "Desfazer" inteligente.
# Estrutura principal: Pilha (veja pilha.py).
#
# Como funciona:
#   - Antes de cada alteração, a versão atual do texto vai para a pilha (push).
#   - Ao desfazer, tiramos a versão anterior da pilha (pop) e pedimos à IA
#     um resumo do que mudou entre a versão desfeita e a recuperada.

from pilha import Pilha # Inportação da estrutura de dados Pilha.
from ia import resumir_mudanca # Inportação a função responsável por utilizar a IA.

class Editor:
    def __init__(self): # O método construtor da classe.
        self.texto = ""          # texto atual
        self.historico = Pilha() # versões anteriores do texto

    def escrever(self, novo_texto):
        """Substitui o texto inteiro, guardando a versão anterior."""
        self.historico.push(self.texto)
        self.texto = novo_texto

    def acrescentar(self, trecho):
        """Adiciona um trecho ao final, guardando a versão anterior."""
        self.historico.push(self.texto)
        self.texto = self.texto + trecho

    def desfazer(self):
        """Volta para a versão anterior e devolve o resumo da IA."""
        if self.historico.vazia():
            return None  # nada para desfazer

        texto_desfeito = self.texto          # versão "nova" (que será desfeita)
        self.texto = self.historico.pop()    # recupera a versão antiga

        resumo = resumir_mudanca(self.texto, texto_desfeito)
        return resumo


def mostrar_menu():
    print("\n=== EDITOR COM DESFAZER INTELIGENTE ===")
    print("1 - Escrever (substitui o texto todo)")
    print("2 - Acrescentar ao final")
    print("3 - Desfazer")
    print("4 - Ver texto atual")
    print("0 - Sair")


def main():
    editor = Editor()

    while True: # Laço de repetição
        mostrar_menu()
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            editor.escrever(input("Novo texto: "))

        elif opcao == "2":
            editor.acrescentar(input("Trecho a acrescentar: "))

        elif opcao == "3":
            print("Consultando a IA...")
            resumo = editor.desfazer()
            if resumo is None:
                print("Não há nada para desfazer.")
            else:
                print(f"Ação desfeita: {resumo}")

        elif opcao == "4":
            print(f"\nTexto atual: {editor.texto or '(vazio)'}")
            print(f"Versões guardadas: {editor.historico.tamanho}")

        elif opcao == "0":
            print("Encerrando.")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()

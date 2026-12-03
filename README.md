# Editor com "Desfazer" Inteligente

Projeto 3 de Estrutura de Dados I.

É um editor de texto em que cada alteração guarda a versão anterior em uma **Pilha**.
Ao desfazer, o programa recupera essa versão e a IA (Ollama) explica em uma frase o
que mudou.

## O que você precisa

- [Python 3](https://www.python.org/downloads/)
- [Ollama](https://ollama.com/download)

## Como rodar

Faça os passos 1 e 2 apenas na primeira vez.

**1. Baixe o modelo de IA**

```
ollama pull phi3
```

**2. Instale a biblioteca do Ollama para Python**

```
pip install ollama
```

**3. Abra o Ollama**

No Windows, procure "Ollama" no menu Iniciar. Ele fica rodando perto do relógio.

**4. Abra o terminal na pasta do projeto**

Abra o projeto no VS Code ou em outro editor de código:

1. Clique em **Arquivo > Abrir Pasta** e escolha a pasta do projeto.
2. Clique em **Terminal > Novo Terminal**.

Se usar outro terminal, entre na pasta com o comando `cd`:

```
cd caminho\da\pasta\do\projeto
```

Agora escolha **uma** das duas formas abaixo.

## Rodar no terminal

1. Digite o comando e aperte Enter:
   ```
   python editor.py
   ```
2. O menu aparece no próprio terminal.
3. Digite o número da opção e aperte Enter.
4. Para sair, escolha a opção `0`.

## Abrir a página (index.html) em uma porta local

1. Digite o comando e aperte Enter:
   ```
   python servidor.py
   ```
2. Esse comando abre um servidor local na porta **8000**, e o navegador abre sozinho.
3. Se não abrir, digite este endereço no navegador:
   ```
   http://localhost:8000
   ```
4. Deixe o terminal aberto enquanto usa a página.
5. Para encerrar, clique no terminal e aperte `Ctrl+C`.

Não abra o `index.html` com duplo clique, pois os botões não funcionam assim.

Se a porta 8000 estiver ocupada, troque o número na linha `PORTA = 8000` do arquivo
`servidor.py` e use o mesmo número no endereço.

## Como usar

### Na página (versão visual)

Digite um texto na caixa e clique em um botão. Depois de cada ação, a página explica
em uma mensagem o que foi feito.

| Botão | O que acontece |
|---|---|
| Escrever | O texto digitado substitui o atual. A versão anterior vai para a pilha |
| Acrescentar ao final | O trecho é somado ao texto. A versão anterior vai para a pilha |
| Desfazer | A última versão sai da pilha e a IA diz o que foi desfeito |

O quadro "Pilha de versões" mostra o que está guardado, com o topo em primeiro.

### No terminal

Opções do menu:

| Opção | O que faz |
|---|---|
| 1 | Escreve um texto novo (substitui o atual) |
| 2 | Acrescenta um trecho ao final |
| 3 | Desfaz a última alteração |
| 4 | Mostra o texto atual |
| 0 | Sai do programa |

### Exemplo

1. Escolha `1` e digite: `O contrato vale por 12 meses.`
2. Escolha `2` e digite: ` Há multa em caso de cancelamento.`
3. Escolha `3`. A resposta será parecida com:

```
Ação desfeita: A cláusula sobre multa foi adicionada.
```

A frase da IA pode variar a cada execução.

## Como funciona

1. Antes de mudar o texto, a versão atual é empilhada (`push`).
2. Ao desfazer, a versão do topo é retirada da pilha (`pop`).
3. As duas versões são enviadas à IA, que resume o que mudou.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `pilha.py` | A Pilha: `push`, `pop`, `peek` e `vazia` |
| `editor.py` | O editor e o menu do terminal |
| `ia.py` | A comunicação com o Ollama |
| `servidor.py` | Liga a página web ao editor em Python |
| `index.html` | A página web |

## Problemas comuns

| Problema | Solução |
|---|---|
| `No module named 'ollama'` | Rode `pip install ollama` |
| A IA não responde | Confira se o Ollama está aberto |
| Modelo não encontrado | Rode `ollama pull phi3` |
| Os botões da página não funcionam | Rode `python servidor.py` e use `http://localhost:8000` |
| A primeira resposta demora | É normal, o modelo está sendo carregado |

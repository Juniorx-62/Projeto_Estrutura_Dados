# ia.py
# Comunicação com o Ollama (IA local) usando a biblioteca oficial.

import ollama # Biblioteca da Ollama

MODELO = "phi3"  # modelo leve que está instalado no Ollama


def resumir_mudanca(texto_antigo, texto_novo):
    """Pede para a IA resumir, em uma frase, o que mudou entre dois textos.

    Se o Ollama não estiver rodando, devolve uma mensagem de aviso
    para o programa não quebrar.
    """
    pergunta = (
        "Compare os dois textos e diga em UMA frase curta, em português, o que mudou "
        "do TEXTO ANTIGO para o TEXTO NOVO.\n"
        "Não copie o texto. Descreva a mudança, dizendo se uma informação foi "
        "adicionada, removida ou alterada.\n\n"
        "Exemplo:\n"
        "TEXTO ANTIGO: A loja abre às 8h.\n"
        "TEXTO NOVO: A loja abre às 8h. Aceita cartão.\n"
        "RESPOSTA: A informação sobre o pagamento com cartão foi adicionada.\n\n"
        "Agora é a sua vez:\n"
        f"TEXTO ANTIGO: {texto_antigo or '(vazio)'}\n"
        f"TEXTO NOVO: {texto_novo or '(vazio)'}\n"
        "RESPOSTA:"
    )

    try:
        resposta = ollama.chat(
            model=MODELO,
            messages=[{"role": "user", "content": pergunta}],
            options={"temperature": 0},  # respostas mais estáveis, com menos variação
        )
        return resposta["message"]["content"].strip()
    except Exception as erro:
        return f"(não foi possível consultar a IA: {erro})"

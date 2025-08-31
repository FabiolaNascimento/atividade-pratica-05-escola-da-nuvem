# Função que verifica se uma palavra ou frase é palíndromo

def eh_palindromo(texto: str) -> bool:
    texto_formatado = ''.join(c.lower() for c in texto if c.isalnum())
    return texto_formatado == texto_formatado[::-1]

# Exemplo de uso
frase = input("Digite uma palavra ou frase: ")

if eh_palindromo(frase):
    print("Sim")
else:
    print("Não")

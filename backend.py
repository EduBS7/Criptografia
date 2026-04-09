import string
import random

def format_text(text):
    return "".join(c.upper() for c in text if c.isalpha())

def caesar(text, key, mode="encrypt"):
    try:
        shift = int(key)
    except ValueError:
        raise ValueError("A chave de César deve ser um número inteiro.")
    
    if mode == "decrypt":
        shift = -shift
        
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)

def monoalphabetic(text, key, mode="encrypt"):
    key = format_text(key)
    if len(set(key)) != 26:
        raise ValueError("chave deve conter 26 letras.")
    alphabet = string.ascii_uppercase

    if mode == "decrypt":
        trans = str.maketrans(key, alphabet, string.ascii_lowercase + string.whitespace + string.punctuation)
    else:
        trans = str.maketrans(alphabet, key, string.ascii_lowercase + string.whitespace + string.punctuation)
    return text.upper().translate(trans)

def gerar_chave_mono():
    alfabeto = list(string.ascii_uppercase)
    random.shuffle(alfabeto)
    return "".join(alfabeto)

def processar_cifra(cifra, text, key, mode="encrypt"):
    cifras_map = {
        "Cifra de César": caesar,
        "Substituição Monoalfabética": monoalphabetic
    }
    
    if cifra not in cifras_map:
        raise ValueError("Cifra não implementada.")
        
    return cifras_map[cifra](text, key, mode)
def contador (frase_divida):
    vogais = ["a","e","i","o","u","á","é","ê","í","ó","ô","ú"]
    contagem = 0
    for palavra in frase_divida:
        palavra_corrigida = palavra.lower()
        for letra in palavra_corrigida:
            if letra in vogais:
                contagem+=1
            else:
                continue
    return contagem
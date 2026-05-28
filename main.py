from count import contador

def main():
    texto = input("Digite um texto: ")
    separador = texto.split()
    if texto == "":
        print("Nada foi digitado")
    else:
        total_vogais = contador(separador)
        print(f"O texto contém {total_vogais} vogais")
    
if __name__=="__main__":
    main()
def processar_e_gravar(lista_numeros, nome_arquivo):
    maior = max(lista_numeros)
    menor = min(lista_numeros)
    
    with open(nome_arquivo, 'w', encoding='utf-8') as arq:
        for num in lista_numeros:
            arq.write(f"{num}\n")
        
        arq.write(f"Maior: {maior}\n")
        arq.write(f"Menor: {menor}\n")
    print(f"Arquivo '{nome_arquivo}' gerado com sucesso.")

# Exemplo de uso:
numeros = [10, 5, 20, 8, 15]
processar_e_gravar(numeros, "resultados.txt")

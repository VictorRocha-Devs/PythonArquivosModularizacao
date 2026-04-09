def calcular_fatorial(n):
    fat = 1
    for i in range(2, n + 1):
        fat *= i
    return fat

def calcular_divisao(numerador, denominador):
    return numerador / denominador if denominador != 0 else 0

def gravar_somatorio(n_termos, nome_arquivo):
    soma_total = 0
    with open(nome_arquivo, 'w', encoding='utf-8') as arq:
        for i in range(1, n_termos + 1):
            fat = calcular_fatorial(i)
            termo = calcular_divisao(1, fat)
            soma_total += termo
            # Grava cada termo individualmente conforme pedido
            arq.write(f"Termo {i} (1/{i}!): {termo}\n")
        
        # Grava o resultado final no fim do arquivo
        arq.write(f"\nResultado Final do Somatorio: {soma_total}\n")

# Chamada do procedimento para calcular 5 termos e salvar em somatorio.txt
gravar_somatorio(5, "somatorio.txt")
print("Exercício 3 concluído! Arquivo 'somatorio.txt' gerado.")

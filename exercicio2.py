def filtrar_multiplos_cinco(arquivo_origem, arquivo_destino):
    with open(arquivo_origem, 'r', encoding='utf-8') as leitura:
        with open(arquivo_destino, 'w', encoding='utf-8') as escrita:
            for linha in leitura:
                # Remove espaços e verifica se a linha contém apenas números
                conteudo = linha.strip()
                
                if "Maior" not in conteudo and "Menor" not in conteudo and conteudo != "":
                    try:
                        numero = int(conteudo)
                        if numero % 5 == 0:
                            escrita.write(f"{numero}\n")
                    except ValueError:
                        continue
    print(f"Filtro concluído. Verifique '{arquivo_destino}'.")

# Execução
filtrar_multiplos_cinco("resultados.txt", "multiplos_cinco.txt")

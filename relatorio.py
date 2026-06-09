from dados import dados_missao, areas_monitoradas
from analises import classificar_ciclo

def gerar_relatorio(riscos, riscos_por_area):
    print("============================================================")
    print("RELATÓRIO FINAL DA MISSÃO")
    print("============================================================")
    print("Missão: Bioreator de Cultivo de Algas para Marte")
    print("Equipe: Equipe A.R.E.S")
    print(f"Total de ciclos analisados: {len(riscos)}")
    print("------------------------------------------------------------")
    print("BIOREATOR:")
    print(f"Média de temperatura: {sum([ciclo[0] for ciclo in dados_missao])/len(dados_missao):.2f}°C")
    print(f"Média de pH: {sum([ciclo[1] for ciclo in dados_missao])/len(dados_missao):.2f}")
    print(f"Média de oxigênio: {sum([ciclo[2] for ciclo in dados_missao])/len(dados_missao):.2f}%")
    print(f"Média de CO2: {sum([ciclo[3] for ciclo in dados_missao])/len(dados_missao):.2f}%")
    print(f"Média de luminosidade: {sum([ciclo[4] for ciclo in dados_missao])/len(dados_missao):.2f}%")
    print(f"Média de biomassa: {sum([ciclo[5] for ciclo in dados_missao])/len(dados_missao):.2f}g/L")
    print("------------------------------------------------------------")
    print("SISTEMA:")
    print(f"Média de comunicação: {sum([ciclo[6] for ciclo in dados_missao])/len(dados_missao):.2f}%")
    print(f"Média de energia: {sum([ciclo[7] for ciclo in dados_missao])/len(dados_missao):.2f}%")
    print(f"Média de estabilidade: {sum([ciclo[8] for ciclo in dados_missao])/len(dados_missao):.2f}%")
    print("------------------------------------------------------------")
    print("CICLOS:")
    print(f"Ciclo mais crítico: {riscos.index(max(riscos))+1}")
    print(f"Maior pontuação de risco: {max(riscos)}")
    print(f"Risco médio da missão: {sum(riscos)/len(riscos):.2f}")
    print("============================================================\n")
    
    if riscos[-1] > riscos[0]:
        print("Tendência: Piorou")
    elif riscos[-1] < riscos[0]:
        print("Tendência: Melhorou")
    else:
        print("Tendência: Estável")

    print("------------------------------------------------------------")
    print("PONTUAÇÃO ACUMULADA POR ÁREA:")
    for area, risco in zip(areas_monitoradas, riscos_por_area):
        print(f"{area}: {risco} pontos")
    print("------------------------------------------------------------")

    maior_risco = -1
    area_afetada = ""
    for i in range(len(riscos_por_area)):
        if riscos_por_area[i] > maior_risco:
            maior_risco = riscos_por_area[i]
            area_afetada = areas_monitoradas[i]
    print(f"ÁREA MAIS AFETADA:\n{area_afetada}")
    print("------------------------------------------------------------")

    risco_medio = sum(riscos)/len(riscos)
    classificacao_final = classificar_ciclo(risco_medio)
    print(f"CLASSIFICAÇÃO FINAL DA MISSÃO: {classificacao_final}")
    print("============================================================\n")


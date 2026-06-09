from dados import dados_missao
from analises import *
from recomendacao import *
from relatorio import gerar_relatorio

def mostrar_menu():
    print("============================================================")
    print("MENU - MISSION CONTROL AI")
    print("1 - Inserir novo ciclo de dados")
    print("2 - Visualizar status do último ciclo")
    print("3 - Executar análise dos ciclos registrados")
    print("4 - Histórico de leituras")
    print("5 - Relatório final da missão")
    print("0 - Encerrar sistema")
    print("============================================================")

def inserir_novo_ciclo():
    print("============================================================")
    print("Insira os dados do novo ciclo:")
    temp = float(input("Temperatura (°C): "))
    ph = float(input("pH: "))
    o2 = float(input("Oxigênio (%): "))
    co2 = float(input("CO2 (%): "))
    lum = float(input("Luminosidade (%): "))
    bio = float(input("Biomassa (g/L): "))
    com = float(input("Comunicação (%): "))
    energia = float(input("Energia (%): "))
    est = float(input("Estabilidade (%): "))
    dados_missao.append([temp, ph, o2, co2, lum, bio, com, energia, est])
    print("Novo ciclo inserido com sucesso!")
    print("============================================================\n")
    voltar_menu()

def visualizar_ultimo_ciclo():
    ciclo = dados_missao[-1]
    print("============================================================")
    print("ÚLTIMO CICLO REGISTRADO")
    print("============================================================")
    print("------------------------------------------------------------")
    print("BIOREATOR:")
    print(f"Temperatura: {ciclo[0]}°C")
    print(f"pH: {ciclo[1]}")
    print(f"Oxigênio: {ciclo[2]}%")
    print(f"CO2: {ciclo[3]}%")
    print(f"Luminosidade: {ciclo[4]}%")
    print(f"Biomassa: {ciclo[5]} g/L")
    print("------------------------------------------------------------")
    print("SISTEMA:")
    print(f"Comunicação: {ciclo[6]}%")
    print(f"Energia: {ciclo[7]}%")
    print(f"Estabilidade: {ciclo[8]}%")
    print("============================================================\n")
    voltar_menu()

def executar_analise_ciclos():
    print("============================================================")
    print("MISSION CONTROL AI")
    print("============================================================")
    print("Missão: Bioreator de Cultivo de Algas para Marte")
    print("Equipe: A.R.E.S")
    print("Quantidade de ciclos analisados: ", len(dados_missao))
    print("============================================================\n")

    riscos = []
    ciclo_num = 1

    for ciclo in dados_missao:
        print("============================================================")
        print(f"CICLO {ciclo_num} | MONITORAMENTO DO BIOREATOR E SISTEMA")
        print("------------------------------------------------------------")
        temp, ph, o2, co2, lum, bio, com, energia, est = ciclo

        temp_pontos, temp_status = analisar_temperatura(temp)
        ph_pontos, ph_status = analisar_pH(ph)
        o2_pontos, o2_status = analisar_oxigenio(o2)
        co2_pontos, co2_status = analisar_co2(co2)
        lum_pontos, lum_status = analisar_luminosidade(lum)
        bio_pontos, bio_status = analisar_biomassa(bio)
        com_pontos, com_status = analisar_comunicacao(com)
        energia_pontos, energia_status = analisar_energia(energia)
        est_pontos, est_status = analisar_estabilidade(est)

        pontos = temp_pontos + ph_pontos + o2_pontos + co2_pontos + lum_pontos + bio_pontos + com_pontos + energia_pontos + est_pontos
        riscos.append(pontos)
        classificacao = classificar_ciclo(pontos)
        print(f"BIOREATOR:")
        print(f"Temperatura: {temp}°C  | {temp_status} | {recomendacao_temp(temp_pontos)}")
        print(f"pH: {ph}              | {ph_status} | {recomendacao_ph(ph_pontos)}")
        print(f"O2: {o2}%            | {o2_status} | {recomendacao_o2(o2_pontos)}")
        print(f"CO2: {co2}%            | {co2_status} | {recomendacao_co2(co2_pontos)}")
        print(f"Luminosidade: {lum}%  | {lum_status} | {recomendacao_lum(lum_pontos)}")
        print(f"Biomassa: {bio}g/L     | {bio_status} | {recomendacao_bio(bio_pontos)}")
        print("------------------------------------------------------------")
        print(f"SISTEMA:")
        print(f"Comunicação: {com}% | {com_status} | {recomendacao_com(com_pontos)}")
        print(f"Energia: {energia}%      | {energia_status} | {recomendacao_energia(energia_pontos)}")
        print(f"Estabilidade: {est}% | {est_status} | {recomendacao_est(est_pontos)}")
        print("------------------------------------------------------------")
        print(f"AVISO:")
        print(f"Pontuação de risco do ciclo: {pontos}")
        print(f"Classificação do ciclo: {classificacao}")
        print("============================================================\n")
        ciclo_num += 1
    voltar_menu()

def gerar_relatorio_final():
    riscos = []
    for ciclo in dados_missao:
        temp_pontos, temp_status = analisar_temperatura(ciclo[0])
        ph_pontos, ph_status = analisar_pH(ciclo[1])
        o2_pontos, o2_status = analisar_oxigenio(ciclo[2])
        co2_pontos, co2_status = analisar_co2(ciclo[3])
        lum_pontos, lum_status = analisar_luminosidade(ciclo[4])
        bio_pontos, bio_status = analisar_biomassa(ciclo[5])
        com_pontos, com_status = analisar_comunicacao(ciclo[6])
        energia_pontos, energia_status = analisar_energia(ciclo[7])
        est_pontos, est_status = analisar_estabilidade(ciclo[8])

        pontos = (temp_pontos + ph_pontos + o2_pontos + co2_pontos + lum_pontos + bio_pontos + com_pontos + energia_pontos + est_pontos)
        riscos.append(pontos)

    riscos_por_area = analisar_areas(dados_missao)
    gerar_relatorio(riscos, riscos_por_area)
    voltar_menu()

def visualizar_historico():
    print("============================================================")
    print("HISTÓRICO DE LEITURAS")
    print("============================================================")

    contador = 1

    for ciclo in dados_missao:
        print(f"Ciclo {contador}: {ciclo}")
        contador += 1
    print("============================================================\n")
    voltar_menu()

def voltar_menu():
    while True:
        opcao = input("Digite 1 para voltar ao menu: ")
        print("")
        if opcao == "1":
            break
        print("Opção inválida.\n")

def executar_menu():
    while True:
        mostrar_menu()
        opcao = input("\nEscolha uma opção: ")
        print("")
        if opcao == "1":
            inserir_novo_ciclo()
        elif opcao == "2":
            visualizar_ultimo_ciclo()
        elif opcao == "3":
            executar_analise_ciclos()
        elif opcao == "4":
            visualizar_historico()
        elif opcao == "5":
            gerar_relatorio_final()
        elif opcao == "0":
            print("============================================================")
            print("Encerrando sistema...")
            print("============================================================\n")
            break
        else:
            print("Opção inválida. Tente novamente.\n")
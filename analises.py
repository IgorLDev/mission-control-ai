from dados import areas_monitoradas

def analisar_temperatura(temp):
    if temp < 18 or temp > 35:
        return 2, "CRÍTICO"
    elif temp < 25 or temp > 30:
        return 1, "ATENÇÃO"
    else:
        return 0, "NORMAL"

def analisar_pH(ph):
    if ph < 6.5 or ph > 8.5:
        return 2, "CRÍTICO"
    elif ph < 6.8 or ph > 8.2:
        return 1, "ATENÇÃO"
    else:
        return 0, "NORMAL"

def analisar_oxigenio(o2):
    if o2 < 80:
        return 2, "CRÍTICO"
    elif o2 < 90:
        return 1, "ATENÇÃO"
    else:
        return 0, "NORMAL"

def analisar_co2(co2):
    if co2 < 2 or co2 > 10:
        return 2, "CRÍTICO"
    elif co2 < 4 or co2 > 8:
        return 1, "ATENÇÃO"
    else:
        return 0, "NORMAL"
    
def analisar_luminosidade(lum):
    if lum < 50:
        return 2, "CRÍTICO"
    elif lum < 80:
        return 1, "ATENÇÃO"
    else:
        return 0, "NORMAL"

def analisar_biomassa(bio):
    if bio < 0.5:
        return 2, "CRÍTICO"
    elif bio < 0.7 or bio > 1.5:
        return 1, "ATENÇÃO"
    else:
        return 0, "NORMAL"
    
def analisar_comunicacao(com):
    if com < 30:
        return 2, "CRÍTICO"
    elif com < 60:
        return 1, "ATENÇÃO"
    else:
        return 0, "NORMAL"

def analisar_energia(energia):
    if energia < 20:
        return 2, "CRÍTICO"
    elif energia < 50:
        return 1, "ATENÇÃO"
    else:
        return 0, "NORMAL"

def analisar_estabilidade(est):
    if est < 40:
        return 2, "CRÍTICO"
    elif est < 70:
        return 1, "ATENÇÃO"
    else:
        return 0, "NORMAL"

def analisar_areas(dados_missao):
    riscos_por_area = [0] * len(areas_monitoradas)
    for ciclo in dados_missao:
        temp, ph, o2, co2, lum, bio, com, energia, est = ciclo
        riscos_por_area[0] += analisar_temperatura(temp)[0]
        riscos_por_area[1] += analisar_pH(ph)[0]
        riscos_por_area[2] += analisar_oxigenio(o2)[0]
        riscos_por_area[3] += analisar_co2(co2)[0]
        riscos_por_area[4] += analisar_luminosidade(lum)[0]
        riscos_por_area[5] += analisar_biomassa(bio)[0]
        riscos_por_area[6] += analisar_comunicacao(com)[0]
        riscos_por_area[7] += analisar_energia(energia)[0]
        riscos_por_area[8] += analisar_estabilidade(est)[0]
    return riscos_por_area

def classificar_ciclo(pontos):
    if pontos <= 2:
        return "MISSÃO ESTÁVEL"
    elif pontos <= 5:
        return "MISSÃO EM ATENÇÃO"
    else:
        return "MISSÃO CRÍTICA"
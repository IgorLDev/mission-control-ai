def recomendacao_temp(temp_pontos):
    if temp_pontos > 0:
        return "Ajustar controle térmico."
    elif temp_pontos > 2:
        return "Ativar sistema de resfriamento ou aquecimento."
    elif temp_pontos > 5:
        return "Avaliar falhas no sistema de controle térmico."
    else:
        return "Temperatura dentro dos parâmetros normais."
    
def recomendacao_ph(ph_pontos):
    if ph_pontos > 0:
        return "Corrigir nível de pH."
    elif ph_pontos > 2:
        return "Adicionar agentes tamponantes."
    elif ph_pontos > 5:
        return "Investigar causas de variação de pH."
    else:
        return "pH dentro dos parâmetros normais."
    
def recomendacao_o2(o2_pontos):
    if o2_pontos > 0:
        return "Ativar suporte de oxigênio."
    elif o2_pontos > 2:
        return "Verificar integridade do sistema de oxigênio."
    elif o2_pontos > 5:
        return "Investigar causas de baixa oxigenação."
    else:
        return "Nível de oxigênio adequado."
    
def recomendacao_co2(co2_pontos):
    if co2_pontos > 0:
        return "Regular concentração de CO2."
    elif co2_pontos > 2:
        return "Ajustar sistema de ventilação."
    elif co2_pontos > 5:
        return "Investigar causas de acúmulo de CO2."
    else:
        return "Concentração de CO2 dentro dos parâmetros normais."

def recomendacao_lum(lum_pontos):
    if lum_pontos > 0:
        return "Ajustar luminosidade."
    elif lum_pontos > 2:
        return "Verificar sistema de iluminação."
    elif lum_pontos > 5:
        return "Investigar causas de variação de luminosidade."
    else:
        return "Luminosidade dentro dos parâmetros normais."
    
def recomendacao_bio(bio_pontos):
    if bio_pontos > 0:
        return "Monitorar biomassa."
    elif bio_pontos > 2:
        return "Ajustar condições de cultivo."
    elif bio_pontos > 5:
        return "Investigar causas de variação de biomassa."
    else:
        return "Biomassa dentro dos parâmetros normais."

def recomendacao_com(com_pontos):
    if com_pontos > 0:
        return "Restabelecer comunicação."
    elif com_pontos > 2:
        return "Verificar integridade do sistema de comunicação."
    elif com_pontos > 5:
        return "Investigar causas de falhas na comunicação."
    else:
        return "Comunicação dentro dos parâmetros normais."

def recomendacao_energia(energia_pontos):
    if energia_pontos > 0:
        return "Reduzir consumo de energia."
    elif energia_pontos > 2:
        return "Ativar sistemas de economia de energia."
    elif energia_pontos > 5:
        return "Investigar causas de alto consumo de energia."
    else:
        return "Consumo de energia dentro dos parâmetros normais."

def recomendacao_est(est_pontos):
    if est_pontos > 0:
        return "Avaliar estabilidade do sistema."
    elif est_pontos > 2:
        return "Verificar integridade do sistema de estabilidade."
    elif est_pontos > 5:
        return "Investigar causas de instabilidade."
    else:
        return "Estabilidade dentro dos parâmetros normais."
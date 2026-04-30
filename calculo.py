def calcular_consumo(tdp_cpu, uso_cpu, tdp_gpu, uso_gpu, modulos_ram):
    consumo_cpu = tdp_cpu * (uso_cpu / 100)
    consumo_gpu = tdp_gpu * (uso_gpu / 100)
    consumo_ram = modulos_ram * 4  # média de 4W por módulo

    outros = 50  # placa-mãe, SSD, fans

    total = consumo_cpu + consumo_gpu + consumo_ram + outros
    total_final = total * 1.3  # margem de segurança

    return total, total_final


def recomendar_fonte(watts):
    fontes = [450, 500, 550, 600, 650, 700, 750, 850, 1000, 1200]

    for fonte in fontes:
        if watts <= fonte:
            return fonte

    return fontes[-1]  # fallback (caso ultrapasse tudo)

def classificar_fonte(watts):
    if watts < 400:
        return "Entrada"
    elif watts < 700:
        return "Intermediário"
    else:
        return "High-end"
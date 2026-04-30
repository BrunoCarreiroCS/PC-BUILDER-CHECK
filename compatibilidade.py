def verificar_fonte(fonte_watts, fonte_recomendada):
    if fonte_watts >= fonte_recomendada:
        return "Fonte adequada para essa configuração."
    else:
        return "Fonte abaixo do recomendado. Considere uma fonte mais potente."
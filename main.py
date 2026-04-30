from dados import cpus, gpus
from calculo import calcular_consumo, recomendar_fonte, classificar_fonte
from compatibilidade import verificar_fonte

print("=== PC Build Checker ===")

print("\nCPUs disponíveis:")
for cpu in cpus:
    print("-", cpu)

cpu_escolhida = input("\nDigite sua CPU exatamente como aparece na lista: ")

print("\nGPUs disponíveis:")
for gpu in gpus:
    print("-", gpu)

gpu_escolhida = input("\nDigite sua GPU exatamente como aparece na lista: ")

uso_cpu = int(input("\nUso estimado da CPU em % (ex: 70): "))
uso_gpu = int(input("Uso estimado da GPU em % (ex: 90): "))
modulos_ram = int(input("Quantidade de módulos de RAM (ex: 2): "))
fonte = int(input("Digite a potência da sua fonte em watts: "))

cpu_watts = cpus[cpu_escolhida]
gpu_watts = gpus[gpu_escolhida]

consumo_base, consumo_com_margem = calcular_consumo(
    cpu_watts,
    uso_cpu,
    gpu_watts,
    uso_gpu,
    modulos_ram
)

fonte_recomendada = recomendar_fonte(consumo_com_margem)
resultado = verificar_fonte(fonte, fonte_recomendada)
classificacao = classificar_fonte(fonte)

print("\n=== Resultado da Análise ===")
print(f"Consumo estimado: {consumo_base:.0f}W")
print(f"Consumo com margem de segurança: {consumo_com_margem:.0f}W")
print(f"Fonte recomendada: {fonte_recomendada}W")
print(f"Classificação da sua fonte: {classificacao}")
print(resultado)
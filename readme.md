# 🔌 PC Power Calculator

Aplicação em Python para estimar o consumo energético de um computador e
recomendar a fonte de alimentação (PSU) ideal com base nos componentes
selecionados.

------------------------------------------------------------------------

## 🧠 Sobre o projeto

Este projeto simula o consumo de energia de um setup real considerando
CPU, GPU e memória RAM.\
A partir desses dados, calcula o consumo total do sistema, aplica uma
margem de segurança e sugere automaticamente a potência adequada da
fonte.

------------------------------------------------------------------------

## ⚙️ Funcionalidades

-   ✔️ Cálculo de consumo baseado em TDP\
-   ✔️ Suporte a uso percentual (simulação realista)\
-   ✔️ Estimativa de consumo de RAM\
-   ✔️ Inclusão de consumo de outros componentes\
-   ✔️ Margem de segurança automática (30%)\
-   ✔️ Recomendação de fonte (PSU)

------------------------------------------------------------------------

## 🧮 Como funciona

    total = (tdp_cpu * uso_cpu) + (tdp_gpu * uso_gpu) + (ram * 4) + 50
    total_final = total * 1.3

------------------------------------------------------------------------

## 🚀 Como executar

``` bash
git clone https://github.com/seu-usuario/pc-power-calculator.git
cd pc-power-calculator
python main.py
```

------------------------------------------------------------------------

## 💻 Exemplo de uso

``` python
total, final = calcular_consumo(
    tdp_cpu=105,
    uso_cpu=0.6,
    tdp_gpu=200,
    uso_gpu=0.9,
    modulos_ram=2
)

fonte = recomendar_fonte(final)

print(f"Consumo estimado: {final}W")
print(f"Fonte recomendada: {fonte}W")
```

------------------------------------------------------------------------

## 🧩 Próximas melhorias

-   🔹 Banco de dados de CPUs e GPUs reais\
-   🔹 Interface web\
-   🔹 Sistema de compatibilidade\
-   🔹 Histórico de upgrades

------------------------------------------------------------------------

## 👨‍💻 Autor

Bruno Carreiro dos Santos 

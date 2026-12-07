def verificar_fermentacao(medicoes):
    if len(medicoes) < 2:
        return "Dados insuficientes"
    
    inicial = medicoes[0]
    final = medicoes[-1]
    queda = inicial - final
    
    if queda < 0.010:
        return "Fermentação ativa"
    else:
        return "Fermentação concluída"

medicoes_teste = [1.052, 1.048, 1.045, 1.040, 1.010, 1.010]
resultado = verificar_fermentacao(medicoes_teste)
print(f"{resultado}. Densidade final: {medicoes_teste[-1]}")
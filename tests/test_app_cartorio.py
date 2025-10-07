import pytest
from app_cartorio import CalculadoraCustosRegistro

def test_calculo_venda_faixa_1():
    """Testa o cálculo de custos para imóvel na primeira faixa de valores."""
    calc = CalculadoraCustosRegistro(valor_imovel=45000)
    custos = calc.calcular_custos_registro_venda()
    assert custos["emolumentos"] == 450.0
    assert custos["fepj"] == 90.0      # 20% de 450
    assert custos["farpen"] == 175.0   # Valor fixo FARPEN
    assert custos["issqn"] == 22.5     # 5% de 450
    assert custos["total"] == 737.5

def test_calculo_venda_faixa_3():
    """Testa o cálculo de custos para imóvel na terceira faixa de valores."""
    calc = CalculadoraCustosRegistro(valor_imovel=180000)
    custos = calc.calcular_custos_registro_venda()
    assert custos["emolumentos"] == 1600.0
    assert custos["fepj"] == 320.0     # 20% de 1600
    assert custos["farpen"] == 175.0   # Valor fixo FARPEN
    assert custos["issqn"] == 80.0     # 5% de 1600
    assert custos["total"] == 2175.0

def test_calculo_financiamento():
    """Testa o cálculo de custos para registro de financiamento."""
    calc = CalculadoraCustosRegistro(valor_imovel=250000, valor_financiamento=150000)
    custos = calc.calcular_custos_registro_financiamento()
    assert custos["emolumentos"] == 1600.0  
    assert custos["total"] == 2175.0

def test_calculo_total_operacao():
    """Testa o cálculo do custo total da operação (venda + financiamento)."""
    calc = CalculadoraCustosRegistro(valor_imovel=300000, valor_financiamento=180000)
    resultado_total = calc.calcular_custo_total_operacao()
    # Custo da venda (base 300k): emol=2200, fepj=440, farpen=175, issqn=110 -> total = 2925
    # Custo do financ. (base 180k): emol=1600, fepj=320, farpen=175, issqn=80 -> total = 2175
    assert resultado_total["custos_venda"]["total"] == 2925.0
    assert resultado_total["custos_financiamento"]["total"] == 2175.0
    assert resultado_total["total_geral"] == 5100.0

def test_financiamento_zero_gera_custo_zero():
    """Testa que financiamento com valor zero não gera custos."""
    calc = CalculadoraCustosRegistro(valor_imovel=100000, valor_financiamento=0)
    custos_financiamento = calc.calcular_custos_registro_financiamento()
    assert custos_financiamento["total"] == 0

def test_valor_imovel_invalido():
    """Testa que valores inválidos de imóvel levantam exceção."""
    with pytest.raises(ValueError, match="O valor do imóvel deve ser um número positivo."):
        CalculadoraCustosRegistro(valor_imovel=-50000)

def test_valor_financiamento_invalido():
    """Testa que valores inválidos de financiamento levantam exceção."""
    with pytest.raises(ValueError, match="O valor do financiamento deve ser um número positivo ou zero."):
        CalculadoraCustosRegistro(valor_imovel=100000, valor_financiamento="abc")

def test_obter_tabela_emolumentos():
    """Testa se a tabela de emolumentos é retornada corretamente."""
    calc = CalculadoraCustosRegistro(valor_imovel=100000)
    tabela = calc.obter_tabela_emolumentos()
    assert len(tabela) == 5
    assert tabela[0]["limite"] == 50000
    assert tabela[0]["taxa"] == 450.0
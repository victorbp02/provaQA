#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de demonstração da Calculadora de Custos de Registro Cartorário
"""

from app_cartorio import CalculadoraCustosRegistro


def formatar_moeda(valor):
    """Formata um valor numérico como moeda brasileira."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def exibir_detalhamento(titulo, custos):
    """Exibe os custos de forma detalhada."""
    print(f"\n{titulo}")
    print("─" * 60)
    print(f"  Emolumentos.............: {formatar_moeda(custos['emolumentos'])}")
    print(f"  FEPJ (20%)..............: {formatar_moeda(custos['fepj'])}")
    print(f"  FARPEN..................: {formatar_moeda(custos['farpen'])}")
    print(f"  ISSQN (5%)..............: {formatar_moeda(custos['issqn'])}")
    print("─" * 60)
    print(f"  Subtotal................: {formatar_moeda(custos['total'])}")


def main():
    # Valores para simulação
    valor_do_imovel = 350000
    valor_do_financiamento = 280000

    print("\n" + "=" * 60)
    print("  CALCULADORA DE CUSTOS DE REGISTRO CARTORÁRIO")
    print("=" * 60)
    print(f"\n📋 Valor do Imóvel.......: {formatar_moeda(valor_do_imovel)}")
    print(f"💰 Valor do Financiamento: {formatar_moeda(valor_do_financiamento)}")

    # Instancia a calculadora
    calculadora = CalculadoraCustosRegistro(
        valor_imovel=valor_do_imovel, 
        valor_financiamento=valor_do_financiamento
    )

    # Realiza os cálculos
    custos_totais = calculadora.calcular_custo_total_operacao()

    # Exibe os resultados detalhados
    exibir_detalhamento("📄 CUSTOS DO REGISTRO DE COMPRA E VENDA", custos_totais['custos_venda'])
    exibir_detalhamento("🏦 CUSTOS DO REGISTRO DE FINANCIAMENTO", custos_totais['custos_financiamento'])

    # Total geral
    print("\n" + "=" * 60)
    print(f"  💵 VALOR TOTAL DA OPERAÇÃO: {formatar_moeda(custos_totais['total_geral'])}")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
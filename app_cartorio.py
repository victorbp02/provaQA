class CalculadoraCustosRegistro:
    """
    Classe responsável pelo cálculo de custos cartoários para registro de imóveis.
    Inclui cálculo de emolumentos, taxas e impostos relacionados.
    """
    
    # Tabela progressiva de emolumentos baseada no valor do imóvel/financiamento
    TABELA_EMOLUMENTOS = [
        {"limite": 50000, "taxa": 450.0},
        {"limite": 100000, "taxa": 850.0},
        {"limite": 200000, "taxa": 1600.0},
        {"limite": 400000, "taxa": 2200.0},
        {"limite": float('inf'), "taxa": 3000.0},
    ]

    # Alíquotas e taxas aplicáveis
    PERCENTUAL_FEPJ = 0.20    # 20% sobre emolumentos (Fundo Especial do Poder Judiciário)
    VALOR_FARPEN = 175.0      # Valor fixo do FARPEN por ato registral
    PERCENTUAL_ISSQN = 0.05   # 5% sobre emolumentos (ISS - Imposto Sobre Serviços)

    def __init__(self, valor_imovel, valor_financiamento=0):
        if not isinstance(valor_imovel, (int, float)) or valor_imovel <= 0:
            raise ValueError("O valor do imóvel deve ser um número positivo.")
        if not isinstance(valor_financiamento, (int, float)) or valor_financiamento < 0:
            raise ValueError("O valor do financiamento deve ser um número positivo ou zero.")
        
        self.valor_imovel = valor_imovel
        self.valor_financiamento = valor_financiamento

    def _calcular_emolumentos_por_valor(self, valor_base):
        """
        Calcula os emolumentos com base em uma tabela progressiva.
        
        Args:
            valor_base: Valor do imóvel ou financiamento
            
        Returns:
            float: Valor dos emolumentos calculados
        """
        if valor_base <= 0:
            return 0.0
            
        for faixa in self.TABELA_EMOLUMENTOS:
            if valor_base <= faixa["limite"]:
                return faixa["taxa"]
        
        return 0.0

    def calcular_custos_registro_venda(self):
        """
        Calcula os custos para o registro da compra e venda.
        Retorna um dicionário com os valores detalhados.
        """
        if self.valor_imovel <= 0:
            return {
                "emolumentos": 0, "fepj": 0, "farpen": 0, "issqn": 0, "total": 0
            }

        emolumentos = self._calcular_emolumentos_por_valor(self.valor_imovel)
        fepj = emolumentos * self.PERCENTUAL_FEPJ
        farpen = self.VALOR_FARPEN
        issqn = emolumentos * self.PERCENTUAL_ISSQN
        total = emolumentos + fepj + farpen + issqn

        return {
            "emolumentos": round(emolumentos, 2),
            "fepj": round(fepj, 2),
            "farpen": round(farpen, 2),
            "issqn": round(issqn, 2),
            "total": round(total, 2)
        }

    def calcular_custos_registro_financiamento(self):
        """
        Calcula os custos para o registro da alienação fiduciária.
        Retorna um dicionário com os valores detalhados.
        """
        if self.valor_financiamento <= 0:
            return {
                "emolumentos": 0, "fepj": 0, "farpen": 0, "issqn": 0, "total": 0
            }

        emolumentos = self._calcular_emolumentos_por_valor(self.valor_financiamento)
        fepj = emolumentos * self.PERCENTUAL_FEPJ
        farpen = self.VALOR_FARPEN
        issqn = emolumentos * self.PERCENTUAL_ISSQN
        total = emolumentos + fepj + farpen + issqn

        return {
            "emolumentos": round(emolumentos, 2),
            "fepj": round(fepj, 2),
            "farpen": round(farpen, 2),
            "issqn": round(issqn, 2),
            "total": round(total, 2)
        }

    def calcular_custo_total_operacao(self):
        """
        Calcula o custo total da operação somando os custos de venda e financiamento.
        
        Returns:
            dict: Dicionário contendo custos detalhados da venda, financiamento e total geral
        """
        custos_venda = self.calcular_custos_registro_venda()
        custos_financiamento = self.calcular_custos_registro_financiamento()

        total_geral = custos_venda["total"] + custos_financiamento["total"]
        
        return {
            "custos_venda": custos_venda,
            "custos_financiamento": custos_financiamento,
            "total_geral": round(total_geral, 2)
        }
    
    def obter_tabela_emolumentos(self):
        """
        Retorna a tabela de emolumentos em formato legível.
        
        Returns:
            list: Lista com as faixas de valores e custos correspondentes
        """
        return self.TABELA_EMOLUMENTOS.copy()
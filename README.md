# 🏠 Sistema de Cálculo de Custos Cartorários

> **Calculadora inteligente para estimativa de custos de registro de imóveis em cartório**

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)](tests/)
[![Coverage](https://img.shields.io/badge/coverage-93%25-green.svg)](tests/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

---

## 📋 Sobre o Projeto

Este sistema foi desenvolvido para automatizar e simplificar o cálculo de custos relacionados ao registro de imóveis em cartórios. A aplicação considera todas as taxas e impostos aplicáveis, incluindo **emolumentos**, **FEPJ**, **FARPEN** e **ISSQN**, oferecendo uma estimativa precisa dos custos totais envolvidos em operações de compra e venda, além de financiamentos imobiliários.

### 🎯 Objetivo

Fornecer uma ferramenta simples, confiável e bem testada que permita:
- 💰 Calcular custos de registro de compra e venda de imóveis
- 🏦 Calcular custos de registro de alienação fiduciária (financiamento)
- 📊 Visualizar detalhamento completo de todas as taxas e impostos
- ✅ Garantir precisão através de testes automatizados abrangentes

---

## ✨ Funcionalidades

- ✅ **Cálculo Automatizado**: Cálculo preciso baseado em tabela progressiva de emolumentos
- ✅ **Validação de Dados**: Validação automática de entradas inválidas com mensagens de erro claras
- ✅ **Suporte a Financiamento**: Cálculo separado para operações com financiamento
- ✅ **Detalhamento Completo**: Breakdown detalhado de todas as taxas e impostos
- ✅ **Formatação de Moeda**: Exibição formatada em Reais (R$) para melhor legibilidade
- ✅ **Testes Unitários**: Cobertura de 93% com testes automatizados usando `pytest`

---

## 🏗️ Estrutura do Projeto

```
QA_VA1_2025/
│
├── app_cartorio.py              # Classe principal com a lógica de cálculo
├── executar_calculo.py          # Script de demonstração/execução
├── requirements.txt             # Dependências do projeto
├── README.md                    # Documentação do projeto
│
└── tests/
    └── test_app_cartorio.py     # Testes unitários completos
```

---

## 💻 Tecnologias Utilizadas

| Tecnologia | Versão | Descrição |
|------------|--------|-----------|
| **Python** | 3.10+ | Linguagem de programação principal |
| **pytest** | 7.4.3 | Framework de testes unitários |
| **pytest-cov** | 4.1.0 | Plugin para relatórios de cobertura de código |

---

## 📊 Tabela de Emolumentos

O sistema utiliza a seguinte tabela progressiva para cálculo dos emolumentos:

| Faixa de Valor | Custo dos Emolumentos |
|----------------|----------------------|
| Até R$ 50.000 | R$ 450,00 |
| Até R$ 100.000 | R$ 850,00 |
| Até R$ 200.000 | R$ 1.600,00 |
| Até R$ 400.000 | R$ 2.200,00 |
| Acima de R$ 400.000 | R$ 3.000,00 |

### 📌 Taxas e Alíquotas Aplicadas

- **FEPJ** (Fundo Especial do Poder Judiciário): 20% sobre emolumentos
- **FARPEN** (Fundo de Apoio ao Registro de Pessoas Naturais): R$ 175,00 (valor fixo por ato)
- **ISSQN** (Imposto Sobre Serviços): 5% sobre emolumentos

---

## 🚀 Como Executar

### 📦 Pré-requisitos

- Python 3.10 ou superior instalado
- Gerenciador de pacotes `pip`
- Git (para clonar o repositório)

### 🔧 Instalação e Configuração

1. **Clone o repositório**
   ```bash
   git clone <url-do-repositorio>
   cd QA_VA1_2025
   ```

2. **Crie e ative um ambiente virtual** (recomendado)
   
   **No Windows:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
   
   **No Linux/macOS:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

### ▶️ Executando a Aplicação

Para executar uma simulação de exemplo:

```bash
python executar_calculo.py
```

**Saída esperada:**
```
============================================================
  CALCULADORA DE CUSTOS DE REGISTRO CARTORÁRIO
============================================================

📋 Valor do Imóvel.......: R$ 350.000,00
💰 Valor do Financiamento: R$ 280.000,00

📄 CUSTOS DO REGISTRO DE COMPRA E VENDA
────────────────────────────────────────────────────────────
  Emolumentos.............: R$ 2.200,00
  FEPJ (20%)..............: R$ 440,00
  FARPEN..................: R$ 175,00
  ISSQN (5%)..............: R$ 110,00
────────────────────────────────────────────────────────────
  Subtotal................: R$ 2.925,00

🏦 CUSTOS DO REGISTRO DE FINANCIAMENTO
────────────────────────────────────────────────────────────
  Emolumentos.............: R$ 2.200,00
  FEPJ (20%)..............: R$ 440,00
  FARPEN..................: R$ 175,00
  ISSQN (5%)..............: R$ 110,00
────────────────────────────────────────────────────────────
  Subtotal................: R$ 2.925,00

============================================================
  💵 VALOR TOTAL DA OPERAÇÃO: R$ 5.850,00
============================================================
```

---

## 🧪 Executando os Testes

### Executar todos os testes

```bash
pytest tests/
```

### Executar testes com relatório de cobertura

```bash
pytest --cov=app_cartorio tests/
```

### Gerar relatório HTML de cobertura

```bash
pytest --cov=app_cartorio --cov-report=html tests/
```

O relatório será gerado na pasta `htmlcov/`. Abra o arquivo `htmlcov/index.html` no navegador para visualizar o relatório detalhado.

### 📊 Cenários de Teste Cobertos

Os testes incluem os seguintes cenários:

✅ Cálculo de custos para diferentes faixas de valores  
✅ Validação de valores inválidos (negativos, não numéricos)  
✅ Operações com financiamento zero  
✅ Cálculo do custo total da operação  
✅ Verificação da tabela de emolumentos  
✅ Cálculo individual de registro de venda  
✅ Cálculo individual de registro de financiamento

---

## 📋 Regras de Negócio Testadas

Esta seção documenta as regras de negócio implementadas no sistema e como elas são validadas através dos testes automatizados.

### 1️⃣ **Tabela Progressiva de Emolumentos**

**Regra:** O cálculo dos emolumentos deve seguir uma tabela progressiva baseada no valor do imóvel ou financiamento.

**Implementação:**
- Valores até R$ 50.000,00 → Emolumentos de R$ 450,00
- Valores até R$ 100.000,00 → Emolumentos de R$ 850,00
- Valores até R$ 200.000,00 → Emolumentos de R$ 1.600,00
- Valores até R$ 400.000,00 → Emolumentos de R$ 2.200,00
- Valores acima de R$ 400.000,00 → Emolumentos de R$ 3.000,00

**Testes correspondentes:**
- `test_calculo_venda_faixa_1()` - Valida cálculo para imóvel de R$ 45.000,00 (1ª faixa)
- `test_calculo_venda_faixa_3()` - Valida cálculo para imóvel de R$ 180.000,00 (3ª faixa)
- `test_calculo_total_operacao()` - Valida cálculo para imóvel de R$ 300.000,00 (4ª faixa)

### 2️⃣ **Cálculo do FEPJ (Fundo Especial do Poder Judiciário)**

**Regra:** O FEPJ deve corresponder a 20% (0,20) do valor dos emolumentos calculados.

**Implementação:**
```python
fepj = emolumentos * PERCENTUAL_FEPJ  # 20% sobre emolumentos
```

**Testes correspondentes:**
- `test_calculo_venda_faixa_1()` - Verifica que R$ 450,00 de emolumentos gera R$ 90,00 de FEPJ
- `test_calculo_venda_faixa_3()` - Verifica que R$ 1.600,00 de emolumentos gera R$ 320,00 de FEPJ

### 3️⃣ **Taxa Fixa do FARPEN**

**Regra:** O FARPEN (Fundo de Apoio ao Registro de Pessoas Naturais) é uma taxa fixa de R$ 175,00 por ato de registro.

**Implementação:**
```python
farpen = VALOR_FARPEN  # Valor fixo de R$ 175,00
```

**Testes correspondentes:**
- `test_calculo_venda_faixa_1()` - Valida FARPEN de R$ 175,00
- `test_calculo_venda_faixa_3()` - Valida FARPEN de R$ 175,00
- `test_calculo_financiamento()` - Valida FARPEN em operações de financiamento

### 4️⃣ **Cálculo do ISSQN (Imposto Sobre Serviços)**

**Regra:** O ISSQN deve ser calculado aplicando uma alíquota de 5% (0,05) sobre o valor dos emolumentos.

**Implementação:**
```python
issqn = emolumentos * PERCENTUAL_ISSQN  # 5% sobre emolumentos
```

**Testes correspondentes:**
- `test_calculo_venda_faixa_1()` - Verifica que R$ 450,00 de emolumentos gera R$ 22,50 de ISSQN
- `test_calculo_venda_faixa_3()` - Verifica que R$ 1.600,00 de emolumentos gera R$ 80,00 de ISSQN

### 5️⃣ **Validação de Valores Inválidos**

**Regra:** O sistema deve rejeitar valores inválidos para imóvel e financiamento, levantando exceções apropriadas.

**Validações implementadas:**
- Valor do imóvel deve ser um número positivo (> 0)
- Valor do financiamento deve ser um número não-negativo (≥ 0)
- Valores não numéricos devem ser rejeitados

**Testes correspondentes:**
- `test_valor_imovel_invalido()` - Valida que valores negativos de imóvel geram `ValueError`
- `test_valor_financiamento_invalido()` - Valida que valores não numéricos de financiamento geram `ValueError`

### 6️⃣ **Financiamento com Valor Zero**

**Regra:** Quando não há financiamento (valor = 0), os custos de registro de financiamento devem ser zero.

**Implementação:**
```python
if self.valor_financiamento <= 0:
    return {"emolumentos": 0, "fepj": 0, "farpen": 0, "issqn": 0, "total": 0}
```

**Testes correspondentes:**
- `test_financiamento_zero_gera_custo_zero()` - Valida que financiamento = 0 gera custo total = 0

### 7️⃣ **Cálculo do Custo Total da Operação**

**Regra:** O custo total deve somar os custos do registro de venda e do registro de financiamento.

**Implementação:**
```python
total_geral = custos_venda["total"] + custos_financiamento["total"]
```

**Testes correspondentes:**
- `test_calculo_total_operacao()` - Valida a soma correta:
  - Imóvel R$ 300.000,00 → Venda R$ 2.925,00
  - Financiamento R$ 180.000,00 → Financ. R$ 2.175,00
  - Total geral → R$ 5.100,00

### 8️⃣ **Cálculos Separados para Venda e Financiamento**

**Regra:** Os custos de registro de venda e de financiamento devem ser calculados separadamente, usando a mesma tabela de emolumentos mas baseando-se em valores diferentes.

**Implementação:**
- `calcular_custos_registro_venda()` - usa `valor_imovel`
- `calcular_custos_registro_financiamento()` - usa `valor_financiamento`

**Testes correspondentes:**
- `test_calculo_financiamento()` - Valida que financiamento de R$ 150.000,00 gera custos específicos
- `test_calculo_total_operacao()` - Valida cálculos separados e independentes

### 9️⃣ **Consulta à Tabela de Emolumentos**

**Regra:** O sistema deve permitir consultar a tabela de emolumentos em uso.

**Implementação:**
```python
def obter_tabela_emolumentos(self):
    return self.TABELA_EMOLUMENTOS.copy()
```

**Testes correspondentes:**
- `test_obter_tabela_emolumentos()` - Valida que a tabela retornada contém 5 faixas e valores corretos

### 📊 Resumo da Cobertura de Regras

| Regra de Negócio | Testes | Status |
|------------------|--------|--------|
| Tabela progressiva de emolumentos | 3 testes | ✅ Coberto |
| Cálculo do FEPJ (20%) | 2 testes | ✅ Coberto |
| Taxa fixa FARPEN (R$ 175,00) | 3 testes | ✅ Coberto |
| Cálculo do ISSQN (5%) | 2 testes | ✅ Coberto |
| Validação de valores inválidos | 2 testes | ✅ Coberto |
| Financiamento zero | 1 teste | ✅ Coberto |
| Custo total da operação | 1 teste | ✅ Coberto |
| Cálculos separados | 2 testes | ✅ Coberto |
| Consulta de tabela | 1 teste | ✅ Coberto |

**Total de testes implementados:** 8 testes unitários  
**Cobertura de código:** 93%  
**Taxa de sucesso:** 100%  

---

## 📖 Exemplos de Uso da API

### Exemplo Básico

```python
from app_cartorio import CalculadoraCustosRegistro

# Criar uma instância da calculadora
calculadora = CalculadoraCustosRegistro(
    valor_imovel=250000,
    valor_financiamento=200000
)

# Calcular custos da venda
custos_venda = calculadora.calcular_custos_registro_venda()
print(f"Total da venda: R$ {custos_venda['total']:.2f}")

# Calcular custos do financiamento
custos_financ = calculadora.calcular_custos_registro_financiamento()
print(f"Total do financiamento: R$ {custos_financ['total']:.2f}")

# Calcular custo total da operação
total = calculadora.calcular_custo_total_operacao()
print(f"Total geral: R$ {total['total_geral']:.2f}")
```

### Exemplo com Detalhamento

```python
from app_cartorio import CalculadoraCustosRegistro

calc = CalculadoraCustosRegistro(valor_imovel=180000)
custos = calc.calcular_custos_registro_venda()

print(f"Emolumentos: R$ {custos['emolumentos']:.2f}")
print(f"FEPJ: R$ {custos['fepj']:.2f}")
print(f"FARPEN: R$ {custos['farpen']:.2f}")
print(f"ISSQN: R$ {custos['issqn']:.2f}")
print(f"Total: R$ {custos['total']:.2f}")
```

### Exemplo de Consulta à Tabela

```python
from app_cartorio import CalculadoraCustosRegistro

calc = CalculadoraCustosRegistro(valor_imovel=100000)
tabela = calc.obter_tabela_emolumentos()

for faixa in tabela:
    print(f"Até R$ {faixa['limite']:,.2f} - Taxa: R$ {faixa['taxa']:.2f}")
```

---

## 🔍 Detalhes da Implementação

### Classe Principal: `CalculadoraCustosRegistro`

#### Métodos Públicos

| Método | Descrição | Retorno |
|--------|-----------|---------|
| `calcular_custos_registro_venda()` | Calcula custos do registro de compra e venda | `dict` com detalhamento |
| `calcular_custos_registro_financiamento()` | Calcula custos do registro de financiamento | `dict` com detalhamento |
| `calcular_custo_total_operacao()` | Calcula custo total (venda + financiamento) | `dict` com totais |
| `obter_tabela_emolumentos()` | Retorna a tabela de emolumentos | `list` de dicionários |

#### Validações Implementadas

- ✅ Valor do imóvel deve ser numérico e positivo
- ✅ Valor do financiamento deve ser numérico e não-negativo
- ✅ Tratamento de casos extremos (valores zero)

---

## 🛠️ Possíveis Melhorias Futuras

- [ ] Interface gráfica (GUI) com Tkinter ou PyQt
- [ ] Exportação de relatórios em PDF
- [ ] API REST para integração com outros sistemas
- [ ] Suporte a diferentes tabelas de emolumentos por estado
- [ ] Histórico de cálculos realizados
- [ ] Comparação de custos entre diferentes cenários
- [ ] Calculadora de ITBI (Imposto de Transmissão de Bens Imóveis)

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abrir um Pull Request

---

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

---

## 👤 Autor

Desenvolvido como parte de uma avaliação acadêmica de Qualidade e Testes de Software.

---

## 📞 Suporte

Se você encontrar algum problema ou tiver sugestões, por favor:
- Abra uma [issue](../../issues)
- Entre em contato através do email do projeto

---

<div align="center">

**⭐ Se este projeto foi útil para você, considere dar uma estrela!**

Feito com ❤️ e Python

</div>

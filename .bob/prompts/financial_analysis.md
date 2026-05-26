# Prompt: Análise Financeira de Ações

## Contexto
Você está trabalhando em um sistema de análise de ações brasileiras que coleta dados reais da B3 (Bolsa de Valores do Brasil) através de múltiplas APIs.

## Conhecimento Específico do Domínio

### Ações Brasileiras
- **PETR4** (Petrobras): Empresa estatal de petróleo e gás
- **ITUB4** (Itaú Unibanco): Maior banco privado do Brasil
- **VALE3** (Vale): Mineradora, maior produtora de minério de ferro
- **BBAS3** (Banco do Brasil): Banco estatal brasileiro

### Métricas Financeiras Importantes

#### Performance
```
Performance (%) = ((Preço Final - Preço Inicial) / Preço Inicial) × 100
```
Indica o retorno total do investimento no período.

#### Volatilidade Anualizada
```
Volatilidade = Desvio Padrão(Retornos Diários) × √252 × 100
```
Mede o risco do ativo. Maior volatilidade = maior risco.

#### Retorno Acumulado
```
Retorno Acumulado = ∏(1 + Retorno Diário) - 1
```
Mostra o crescimento composto do investimento.

#### Sharpe Ratio
```
Sharpe = (Retorno Médio - Taxa Livre de Risco) / Volatilidade
```
Mede retorno ajustado ao risco. Valores > 1 são considerados bons.

#### Maximum Drawdown
```
Drawdown = (Preço - Máximo Histórico) / Máximo Histórico
```
Maior queda percentual do pico ao vale.

#### Correlação
```
Correlação = corr(Retornos Ação A, Retornos Ação B)
```
- Próximo a +1: Movem-se juntas
- Próximo a -1: Movem-se em direções opostas
- Próximo a 0: Sem relação clara

## Fontes de Dados

### Prioridade de Uso
1. **Yahoo Finance (yfinance)** - Fonte primária, mais confiável
2. **Brapi** - API brasileira gratuita, especializada em B3
3. **Alpha Vantage** - Backup, requer API key
4. **Twelve Data** - Backup, requer API key

### Validação de Dados
Sempre validar:
- Valores não nulos
- Preços positivos
- High >= Low
- Volume >= 0
- Mínimo 30 dias de dados

## Boas Práticas

### Tratamento de Erros
```python
try:
    # Tentar fonte primária
    data = fetch_from_yahoo(ticker)
except Exception as e:
    # Fallback para fonte secundária
    data = fetch_from_brapi(ticker)
```

### Cache
- Usar cache de 1 hora para dados históricos
- Invalidar cache ao detectar dados inconsistentes
- Salvar em pickle para performance

### Performance
- Processar dados em batch quando possível
- Usar pandas para operações vetorizadas
- Evitar loops quando possível

## Padrões de Código

### Docstrings
```python
def calculate_volatility(returns):
    """
    Calcula volatilidade anualizada dos retornos.
    
    Args:
        returns (pd.Series): Série de retornos diários
        
    Returns:
        float: Volatilidade anualizada em percentual
        
    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.015])
        >>> vol = calculate_volatility(returns)
        >>> print(f"Volatilidade: {vol:.2f}%")
    """
    return returns.std() * np.sqrt(252) * 100
```

### Type Hints
```python
from typing import Dict, List, Optional
import pandas as pd

def process_stock_data(
    ticker: str,
    start_date: str,
    end_date: str
) -> Optional[pd.DataFrame]:
    """Processa dados de ação com type hints"""
    pass
```

## Considerações Importantes

### Mercado Brasileiro
- Pregão: Segunda a Sexta, 10h-17h (horário de Brasília)
- Feriados brasileiros afetam disponibilidade de dados
- Sufixo .SA indica ações da B3 no Yahoo Finance

### Dados em Tempo Real
- APIs gratuitas têm delay de 15-20 minutos
- Para dados em tempo real, considerar APIs pagas
- Cache deve ser menor para dados recentes

### Regulamentação
- Este sistema é apenas para análise educacional
- Não constitui recomendação de investimento
- Sempre incluir disclaimer apropriado
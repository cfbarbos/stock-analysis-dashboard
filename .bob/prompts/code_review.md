# Prompt: Code Review para Sistemas Financeiros

## Checklist de Revisão

### 1. Validação de Dados Financeiros ✓
- [ ] Dados são validados antes do processamento
- [ ] Valores nulos são tratados adequadamente
- [ ] Preços são positivos (> 0)
- [ ] High >= Low em todos os registros
- [ ] Volume >= 0
- [ ] Datas estão em ordem cronológica

### 2. Tratamento de Erros ✓
- [ ] Try-except em chamadas de API
- [ ] Mensagens de erro descritivas
- [ ] Logging de erros implementado
- [ ] Fallback entre fontes de dados
- [ ] Timeout configurado em requests
- [ ] Retry logic quando apropriado

### 3. Performance e Cache ✓
- [ ] Cache implementado para dados históricos
- [ ] Timeout de cache apropriado (1 hora padrão)
- [ ] Operações vetorizadas (pandas/numpy)
- [ ] Evita loops desnecessários
- [ ] Queries otimizadas
- [ ] Lazy loading quando possível

### 4. Documentação ✓
- [ ] Docstrings em todas as funções públicas
- [ ] Type hints em parâmetros e retornos
- [ ] Fórmulas matemáticas documentadas
- [ ] Exemplos de uso incluídos
- [ ] Comentários em lógica complexa
- [ ] README atualizado

### 5. Segurança ✓
- [ ] API keys em variáveis de ambiente
- [ ] Validação de inputs do usuário
- [ ] Sanitização de dados
- [ ] Rate limiting considerado
- [ ] HTTPS em produção
- [ ] Disclaimers apropriados

### 6. Testes ✓
- [ ] Testes unitários para cálculos
- [ ] Testes de integração com APIs
- [ ] Testes com dados mock
- [ ] Cobertura >= 80%
- [ ] Edge cases testados
- [ ] Testes de performance

### 7. Padrões de Código ✓
- [ ] PEP 8 seguido
- [ ] Linhas <= 100 caracteres
- [ ] Naming conventions corretas
- [ ] Imports organizados
- [ ] Sem código duplicado
- [ ] Funções com responsabilidade única

### 8. Específico de Finanças ✓
- [ ] Fórmulas financeiras corretas
- [ ] Período de análise apropriado
- [ ] Considera dias úteis (252 dias/ano)
- [ ] Horários de pregão respeitados
- [ ] Feriados brasileiros considerados
- [ ] Sufixo .SA para ações B3

## Exemplos de Problemas Comuns

### ❌ Ruim
```python
def calc_vol(data):
    return data.std() * 252
```

### ✅ Bom
```python
def calculate_volatility(returns: pd.Series) -> float:
    """
    Calcula volatilidade anualizada dos retornos.
    
    Fórmula: σ_anual = σ_diária × √252
    
    Args:
        returns: Série de retornos diários
        
    Returns:
        Volatilidade anualizada em percentual
        
    Raises:
        ValueError: Se returns estiver vazio
    """
    if returns.empty:
        raise ValueError("Série de retornos vazia")
    
    return returns.std() * np.sqrt(252) * 100
```

### ❌ Ruim
```python
data = yf.download(ticker)
```

### ✅ Bom
```python
def fetch_stock_data(ticker: str) -> Optional[pd.DataFrame]:
    """Busca dados com fallback entre fontes"""
    try:
        # Tentar Yahoo Finance
        data = yf.download(ticker, progress=False)
        if validate_data(data):
            return data
    except Exception as e:
        logger.warning(f"Yahoo falhou: {e}")
    
    try:
        # Fallback para Brapi
        data = fetch_from_brapi(ticker)
        if validate_data(data):
            return data
    except Exception as e:
        logger.error(f"Todas as fontes falharam: {e}")
    
    return None
```

## Perguntas para Code Review

1. **Dados são confiáveis?**
   - Fonte validada?
   - Fallback implementado?
   - Cache apropriado?

2. **Cálculos estão corretos?**
   - Fórmula documentada?
   - Testada com dados conhecidos?
   - Edge cases considerados?

3. **Performance é adequada?**
   - Operações vetorizadas?
   - Cache efetivo?
   - Queries otimizadas?

4. **Código é mantível?**
   - Bem documentado?
   - Fácil de entender?
   - Modular e testável?

5. **Segurança está garantida?**
   - Secrets protegidos?
   - Inputs validados?
   - Rate limiting?
# 🤖 bob.md - Contexto para IA e Manutenção

> **Propósito**: Este arquivo fornece contexto que NÃO está no código, mas é essencial para Bob (IA) e desenvolvedores tomarem decisões inteligentes de manutenção e evolução.

---

## 🎯 Decisões de Design e Por Quês

### Por que Flask e não Django?
- **Simplicidade**: Projeto focado, não precisa de ORM complexo
- **Leveza**: Apenas API + visualização, sem admin panel
- **Flexibilidade**: Controle total sobre estrutura de dados
- **Performance**: Menos overhead para este caso de uso

### Por que múltiplas fontes de dados?
- **Confiabilidade**: Yahoo Finance pode falhar ou ter rate limits
- **Redundância**: Sistema de fallback automático garante disponibilidade
- **Qualidade**: Brapi é especializada em B3, melhor para ações brasileiras
- **Flexibilidade**: Fácil adicionar novas fontes sem quebrar o sistema

### Por que Plotly e não Chart.js?
- **Python-native**: Integração perfeita com pandas/numpy
- **Interatividade**: Hover, zoom, pan out-of-the-box
- **Qualidade**: Gráficos profissionais sem configuração complexa
- **Manutenção**: Menos JavaScript para manter

### Por que cache de 1 hora?
- **Trade-off**: Balanço entre dados frescos e performance
- **Realidade**: Dados da B3 têm delay de ~15min de qualquer forma
- **Custo**: Reduz chamadas às APIs (rate limits)
- **UX**: Carregamento instantâneo para usuários recorrentes

---

## 📐 Padrões e Convenções

### Estrutura de Código
```
data/       → Coleta e processamento de dados (fonte de verdade)
services/   → Lógica de negócio (análises e visualizações)
templates/  → Apresentação (apenas HTML)
static/     → Assets (CSS/JS mínimo)
```

### Nomenclatura
- **Arquivos**: `snake_case.py`
- **Classes**: `PascalCase` (ex: `StockDataCollector`)
- **Funções**: `snake_case()` (ex: `fetch_stock_data()`)
- **Constantes**: `UPPER_CASE` (ex: `STOCKS`)

### Onde Adicionar Coisas

**Nova ação**:
```python
# app.py, linha ~27
STOCKS = {
    'NOVA4': {'ticker': 'NOVA4.SA', 'name': 'Nova Empresa', 'color': '#HEX'}
}
```

**Novo gráfico**:
1. Criar método em `services/visualization.py`
2. Adicionar em `charts` dict (app.py linha ~64)
3. Incluir no template `templates/index.html`

**Nova métrica**:
1. Calcular em `data/processor.py` → método `process_data()`
2. Adicionar em `metrics` dict
3. Usar em análises (`services/analysis.py`)

**Nova fonte de dados**:
1. Criar método `_fetch_from_X()` em `data/collector.py`
2. Adicionar na lista `sources` (linha ~52)
3. Implementar validação

---

## ⚠️ Áreas Críticas (CUIDADO!)

### 1. Sistema de Fallback (collector.py)
```python
# A ORDEM importa! Não reorganizar sem testar
sources = [
    ('Yahoo Finance', self._fetch_from_yahoo),      # Mais confiável
    ('Brapi (B3)', self._fetch_from_brapi),         # Melhor para B3
    ('Alpha Vantage', self._fetch_from_alpha_vantage),
    ('Twelve Data', self._fetch_from_twelve_data),
]
```
**Por quê**: Yahoo é mais estável, Brapi é backup específico para B3

### 2. Validação de Dados (collector.py)
```python
validate_data(df, strict=True)  # SEMPRE strict=True em produção!
```
**Por quê**: Dados inválidos causam erros em cálculos financeiros

### 3. Cálculo de Volatilidade (processor.py)
```python
volatilidade = desvio_padrão(retornos) * √252 * 100
```
**Por quê**: 252 = dias úteis de negociação/ano (padrão financeiro)
**NÃO MUDAR** sem consultar especialista financeiro

### 4. Cache (app.py)
```python
CACHE_DEFAULT_TIMEOUT=3600  # 1 hora
```
**Cuidado**: Aumentar muito = dados desatualizados
**Cuidado**: Diminuir muito = rate limits nas APIs

---

## 🔧 Guias de Modificação

### Como adicionar uma nova ação

```python
# 1. Adicionar em STOCKS (app.py)
'BBDC4': {
    'ticker': 'BBDC4.SA',        # Sempre .SA para B3
    'name': 'Bradesco',          # Nome para exibição
    'color': '#CC092F'           # Cor única (hex)
}

# 2. Testar com dados reais
python app.py
# Verificar se aparece no dashboard

# 3. Validar métricas
# Comparar com Yahoo Finance manualmente
```

### Como adicionar um novo gráfico

```python
# 1. Criar método em services/visualization.py
def create_novo_chart(self, stocks_data, stocks_config):
    fig = go.Figure()
    # ... lógica do gráfico
    return fig.to_html(full_html=False, include_plotlyjs='cdn')

# 2. Adicionar em app.py (linha ~64)
charts = {
    'novo': chart_gen.create_novo_chart(stocks_data, STOCKS)
}

# 3. Incluir em templates/index.html
<div class="col-md-6 mb-4">
    <div class="card shadow-sm">
        <div class="card-body">
            {{ charts.novo | safe }}
        </div>
    </div>
</div>
```

### Como adicionar uma nova métrica

```python
# 1. Calcular em data/processor.py
def process_data(self, df):
    metrics = {
        'nova_metrica': self.calculate_nova_metrica(df)
    }

# 2. Criar método de cálculo
def calculate_nova_metrica(self, df):
    # Lógica aqui
    return resultado

# 3. Usar em services/analysis.py
def get_summary_statistics(self, stocks_data):
    summary[ticker] = {
        'nova_metrica': metrics['nova_metrica']
    }
```

---

## 🐛 Limitações e Trade-offs Conhecidos

### APIs Gratuitas
- **Yahoo Finance**: Sem rate limit oficial, mas pode bloquear temporariamente
- **Brapi**: Gratuito, mas menos histórico que Yahoo
- **Alpha Vantage**: 5 req/min, 500/dia (gratuito)
- **Twelve Data**: 8 req/min, 800/dia (gratuito)

**Impacto**: Em produção com muitos usuários, considerar APIs pagas

### Delay de Dados
- **Yahoo Finance**: ~15 minutos de delay
- **Brapi**: Dados de fechamento (D-1)

**Impacto**: NÃO é sistema real-time, avisar usuários

### Cache
- **Problema**: Dados podem estar desatualizados por até 1h
- **Solução**: Botão "Atualizar" (POST /api/refresh)
- **Trade-off**: Performance vs Frescor dos dados

### Período Fixo
- **Atual**: Último ano (365 dias)
- **Limitação**: Usuário não pode escolher período customizado
- **Futuro**: Adicionar filtros de data (ver Melhorias Futuras)

---

## 📚 Histórico de Problemas Resolvidos

### Bug: High < Low em alguns dados
**Problema**: Alguns dados vinham com High menor que Low  
**Causa**: Dados corrompidos de fontes externas  
**Solução**: Validação em `validate_data()` (linha 322)  
**Lição**: SEMPRE validar dados externos

### Issue: Yahoo Finance falhando frequentemente
**Problema**: Yahoo Finance instável, app quebrava  
**Causa**: Dependência de fonte única  
**Solução**: Sistema de fallback com múltiplas fontes  
**Lição**: Nunca depender de fonte única para dados críticos

### Performance: Carregamento lento (5-10s)
**Problema**: Cada requisição buscava dados novos  
**Causa**: Sem cache  
**Solução**: Flask-Caching com timeout de 1h  
**Lição**: Cache é essencial para APIs externas

### Bug: Correlação NaN
**Problema**: Matriz de correlação mostrava NaN  
**Causa**: Datas diferentes entre ações (feriados)  
**Solução**: Usar apenas datas comuns (inner join)  
**Lição**: Dados financeiros têm calendários diferentes

---

## 🚀 Melhorias Futuras (Roadmap)

### Curto Prazo (1-2 semanas)
- [ ] Adicionar BBDC4 (Bradesco) e MGLU3 (Magazine Luiza)
- [ ] Filtro de período customizado (usuário escolhe datas)
- [ ] Exportar dados em CSV
- [ ] Modo escuro

### Médio Prazo (1-2 meses)
- [ ] Análise técnica: RSI, MACD, Bandas de Bollinger
- [ ] Comparação com IBOVESPA
- [ ] Alertas de preço (email/webhook)
- [ ] API pública documentada (Swagger)

### Longo Prazo (3-6 meses)
- [ ] Autenticação de usuários (JWT)
- [ ] Portfolio tracking personalizado
- [ ] Previsões com Machine Learning (LSTM)
- [ ] Backtesting de estratégias

---

## 🔐 Notas de Segurança

### Implementado
- ✅ Validação de inputs (ticker, datas)
- ✅ Sanitização de dados
- ✅ Variáveis de ambiente para secrets
- ✅ Tratamento de exceções

### TODO para Produção
- [ ] HTTPS obrigatório (Let's Encrypt)
- [ ] Rate limiting (Flask-Limiter)
- [ ] Logs estruturados (JSON)
- [ ] Monitoramento (Sentry)
- [ ] Backup de cache

---

## 💡 Dicas para Bob (IA)

### Ao modificar código:
1. **SEMPRE** ler este arquivo primeiro
2. **NUNCA** alterar áreas críticas sem confirmar
3. **SEMPRE** validar dados após mudanças
4. **TESTAR** com dados reais antes de commitar

### Ao adicionar features:
1. Seguir padrões de nomenclatura
2. Adicionar validação apropriada
3. Atualizar este arquivo com decisões
4. Documentar limitações conhecidas

### Ao debugar:
1. Verificar histórico de problemas resolvidos
2. Validar dados em cada etapa
3. Testar sistema de fallback
4. Limpar cache se necessário

---

## 📞 Contatos e Recursos

### Documentação Externa
- [Yahoo Finance API](https://github.com/ranaroussi/yfinance)
- [Brapi Docs](https://brapi.dev/docs)
- [Plotly Python](https://plotly.com/python/)
- [Flask Docs](https://flask.palletsprojects.com/)

### Conceitos Financeiros
- [Volatilidade](https://www.investopedia.com/terms/v/volatility.asp)
- [Sharpe Ratio](https://www.investopedia.com/terms/s/sharperatio.asp)
- [Correlação](https://www.investopedia.com/terms/c/correlation.asp)

---

**Última atualização**: Maio 2026  
**Mantido por**: Bob (IA) + Desenvolvedores  
**Versão**: 1.0

---

> 💡 **Lembre-se**: Este arquivo é a "memória" do projeto. Sempre atualize quando tomar decisões importantes ou resolver problemas complexos.
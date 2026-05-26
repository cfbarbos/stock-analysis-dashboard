# 📁 Configuração .bob - Sistema de Análise de Ações

Este diretório contém configurações personalizadas do Bob para o projeto de análise de ações brasileiras.

## 📋 O que é o .bob?

O `.bob` é um diretório especial que permite personalizar o comportamento do assistente de IA Bob para seu projeto específico. Ele funciona como um "manual de instruções" que o Bob segue automaticamente ao trabalhar neste projeto.

## 🗂️ Estrutura

```
.bob/
├── config.json                    # Configurações gerais do projeto
├── modes/                         # Modos personalizados
│   └── financial_expert.json     # Modo especialista financeiro
├── prompts/                       # Prompts customizados
│   └── financial_analysis.md     # Conhecimento sobre análise financeira
└── README.md                      # Este arquivo
```

## 📄 Arquivos e Propósito

### 1. config.json
**Propósito**: Define configurações gerais do projeto

**Conteúdo**:
- Informações do projeto (nome, tipo, versão)
- Preferências de linguagem (português brasileiro)
- Padrões de código (PEP 8, type hints, docstrings)
- Estrutura tecnológica (Flask, Plotly, Bootstrap)
- Conhecimento do domínio (métricas financeiras, ações rastreadas)
- Instruções customizadas específicas do projeto

**Quando usar**: O Bob lê automaticamente ao iniciar trabalho no projeto

### 2. modes/financial_expert.json
**Propósito**: Cria um modo especializado para análise financeira

**Características**:
- Sistema prompt focado em finanças
- Conhecimento específico sobre B3 e mercado brasileiro
- Exemplos de código para cálculos financeiros
- Avisos sobre validação de dados e disclaimers

**Como usar**: 
```
Você pode pedir ao Bob para mudar para este modo:
"Bob, mude para o modo financial expert"
```

### 3. prompts/financial_analysis.md
**Propósito**: Documentação detalhada sobre análise financeira

**Conteúdo**:
- Informações sobre ações brasileiras (PETR4, ITUB4, VALE3, BBAS3)
- Fórmulas matemáticas para métricas financeiras
- Explicação de fontes de dados (yfinance, Brapi, etc.)
- Boas práticas de código
- Considerações sobre mercado brasileiro

**Quando usar**: Referência automática quando Bob trabalha com código financeiro

## 🎯 Benefícios desta Configuração

### 1. Consistência
- Bob sempre segue os mesmos padrões de código
- Documentação uniforme em português
- Validação rigorosa de dados financeiros

### 2. Conhecimento Especializado
- Bob entende métricas financeiras específicas
- Conhece as peculiaridades do mercado brasileiro
- Sabe trabalhar com múltiplas APIs de dados

### 3. Qualidade de Código
- Type hints obrigatórios
- Docstrings no estilo Google
- Tratamento de erros robusto
- Cache e fallback implementados

### 4. Produtividade
- Bob não precisa perguntar sobre padrões
- Gera código já otimizado para o projeto
- Inclui validações e tratamento de erros automaticamente

## 🚀 Como Usar

### Uso Automático
O Bob lê automaticamente estas configurações quando você trabalha no projeto. Não é necessário fazer nada especial.

### Modo Financial Expert
Para ativar o modo especializado:

```
"Bob, ative o modo financial expert"
```

Ou simplesmente:

```
"Bob, calcule a volatilidade da PETR4"
```

O Bob automaticamente usará o conhecimento financeiro configurado.

### Exemplos de Comandos

**Análise de Dados**:
```
"Bob, adicione validação de dados na função fetch_stock_data"
"Bob, implemente fallback para a API Brapi"
"Bob, calcule o Sharpe Ratio para todas as ações"
```

**Desenvolvimento**:
```
"Bob, crie uma nova função para calcular correlação"
"Bob, adicione cache na rota /api/stock"
"Bob, otimize o processamento de dados históricos"
```

**Documentação**:
```
"Bob, documente a fórmula de volatilidade no código"
"Bob, adicione exemplos de uso na docstring"
"Bob, crie um README para o módulo de análise"
```

## 🔧 Personalização

### Adicionar Nova Ação
Edite `config.json`:
```json
"stocks_tracked": ["PETR4", "ITUB4", "VALE3", "BBAS3", "MGLU3"]
```

### Adicionar Nova Métrica
Edite `prompts/financial_analysis.md` e adicione:
```markdown
#### Nome da Métrica
```
Fórmula = ...
```
Descrição e interpretação...
```

### Criar Novo Modo
Crie arquivo em `modes/seu_modo.json`:
```json
{
  "name": "Seu Modo",
  "slug": "seu-modo",
  "icon": "🎯",
  "description": "Descrição do modo",
  "system_prompt": "Instruções específicas..."
}
```

## 📚 Referências Rápidas

### Métricas Implementadas
- **Performance**: Retorno percentual do período
- **Volatilidade**: Risco anualizado (σ × √252)
- **Sharpe Ratio**: Retorno ajustado ao risco
- **Max Drawdown**: Maior queda do pico
- **Correlação**: Relação entre ações

### Fontes de Dados
1. **Yahoo Finance** (yfinance) - Primária
2. **Brapi** - Especializada em B3
3. **Alpha Vantage** - Backup (requer API key)
4. **Twelve Data** - Backup (requer API key)

### Padrões de Código
- **Style Guide**: PEP 8
- **Docstrings**: Google Style
- **Type Hints**: Obrigatório
- **Max Line Length**: 100 caracteres
- **Naming**: snake_case para funções/variáveis

## 🔒 Segurança e Disclaimers

Esta configuração garante que o Bob sempre:
- Valida dados antes de processar
- Implementa tratamento de erros robusto
- Inclui disclaimers sobre não ser recomendação de investimento
- Considera limitações de APIs gratuitas
- Respeita horários de pregão e feriados

## 🤝 Contribuindo

Para melhorar esta configuração:

1. Edite os arquivos em `.bob/`
2. Teste as mudanças
3. Documente novas funcionalidades
4. Compartilhe com a equipe

## 📞 Suporte

Se tiver dúvidas sobre a configuração:
- Consulte este README
- Veja exemplos em `modes/financial_expert.json`
- Leia a documentação em `prompts/financial_analysis.md`

---

**Criado**: Maio 2026  
**Versão**: 1.0.0  
**Projeto**: Sistema de Análise de Ações Brasileiras
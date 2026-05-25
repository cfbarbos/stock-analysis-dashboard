# 📊 Sistema de Análise de Ações Brasileiras

Sistema web desenvolvido em Python/Flask para análise e visualização da performance de ações da **Petrobras (PETR4)**, **Itaú (ITUB4)** e **Vale (VALE3)** com dados reais e atualizados.

## 🎯 Objetivo

Fornecer uma plataforma interativa para análise comparativa de ações brasileiras, com gráficos dinâmicos e métricas estatísticas detalhadas.

## ✨ Funcionalidades Principais

### 📈 Visualizações Gráficas
- **Evolução de Preços**: Linha temporal com preços de fechamento
- **Performance Comparativa**: Gráfico de barras com variação percentual
- **Retornos Acumulados**: Análise de retorno normalizado (base 100)
- **Volume de Negociação**: Comparação de volumes entre ações
- **Matriz de Correlação**: Heatmap mostrando correlação entre ativos
- **Volatilidade**: Análise de risco e variação

### 📊 Métricas Calculadas
- Performance total do período (%)
- Volatilidade anualizada
- Retorno médio diário
- Valores máximos e mínimos
- Volume médio de negociação
- Correlação entre ações
- Sharpe Ratio (opcional)
- Maximum Drawdown (opcional)

## 🏗️ Arquitetura

```
stock-analysis-app/
├── app.py                    # Aplicação Flask principal
├── requirements.txt          # Dependências
├── README.md                # Este arquivo
├── .env                     # Configurações (não versionado)
├── config/
│   └── settings.py          # Configurações da aplicação
├── data/
│   ├── collector.py         # Coleta de dados (yfinance)
│   ├── processor.py         # Processamento e cálculos
│   └── cache/              # Cache local de dados
├── services/
│   ├── analysis.py         # Análises estatísticas
│   └── visualization.py    # Geração de gráficos (Plotly)
├── static/
│   ├── css/style.css       # Estilos customizados
│   └── js/main.js          # Scripts JavaScript
└── templates/
    ├── base.html           # Template base
    └── index.html          # Dashboard principal
```

## 🔧 Stack Tecnológico

### Backend
- **Python 3.10+**
- **Flask 3.0** - Framework web
- **yfinance** - Coleta de dados do Yahoo Finance
- **pandas** - Manipulação de dados
- **numpy** - Cálculos numéricos

### Visualização
- **Plotly** - Gráficos interativos
- **Bootstrap 5** - Interface responsiva

### Utilitários
- **Flask-Caching** - Sistema de cache
- **python-dotenv** - Variáveis de ambiente

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.10 ou superior
- pip (gerenciador de pacotes Python)
- Conexão com internet (para coleta de dados)

### Passo a Passo

1. **Clone ou baixe o projeto**
```bash
cd stock-analysis-app
```

2. **Crie um ambiente virtual**
```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Configure as variáveis de ambiente**
```bash
# Crie o arquivo .env na raiz do projeto
cp .env.example .env

# Edite o .env com suas configurações
```

5. **Execute a aplicação**
```bash
python app.py
```

6. **Acesse no navegador**
```
http://localhost:5000
```

## 📋 Configuração

### Arquivo .env
```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=sua-chave-secreta-aqui
CACHE_TYPE=simple
CACHE_DEFAULT_TIMEOUT=3600
```

### Ações Analisadas
- **PETR4.SA** - Petrobras
- **ITUB4.SA** - Itaú Unibanco
- **VALE3.SA** - Vale

### Período de Análise
- **Período**: Último ano (365 dias)
- **Atualização**: Automática com dados mais recentes
- **Dados**: 100% reais da B3 (Bolsa de Valores do Brasil)

## 📊 Uso da Aplicação

### Dashboard Principal
Ao acessar a página inicial, você verá:

1. **Cards de Resumo**: Performance de cada ação
2. **Gráfico de Preços**: Evolução temporal dos preços
3. **Gráfico de Performance**: Comparação de variação percentual
4. **Gráfico de Retornos**: Retornos acumulados normalizados
5. **Gráfico de Volume**: Volume de negociação
6. **Matriz de Correlação**: Correlação entre as ações

### API Endpoints

#### Obter dados de uma ação específica
```
GET /api/stock/<ticker>

Exemplo: /api/stock/PETR4.SA
```

#### Atualizar cache
```
POST /api/refresh
```

## 🎨 Interface

### Paleta de Cores
- **Petrobras**: Verde (#00A859)
- **Itaú**: Laranja (#FF6600)
- **Vale**: Azul (#0066CC)

### Responsividade
- ✅ Desktop (> 992px)
- ✅ Tablet (576px - 992px)
- ✅ Mobile (< 576px)

## 🔍 Detalhes Técnicos

### Coleta de Dados
- **Fontes Primárias**:
  - Yahoo Finance (yfinance) - Global
  - Brapi - Especializada em ações brasileiras (B3)
- **Fontes de Backup**:
  - Alpha Vantage (opcional, requer API key)
  - Twelve Data (opcional, requer API key)
- **Sistema de Fallback**: Automático entre fontes
- **Frequência**: Dados diários
- **Cache**: 1 hora (configurável)
- **Validação**: Rigorosa em todos os dados
- **Dados**: 100% reais, sem simulações

📖 **Documentação completa**: Veja [`FONTES_DADOS.md`](FONTES_DADOS.md) para detalhes sobre todas as fontes de dados

### Cálculos Implementados

**Performance Total**
```python
performance = ((preço_final - preço_inicial) / preço_inicial) * 100
```

**Volatilidade Anualizada**
```python
volatilidade = desvio_padrão(retornos) * √252 * 100
```

**Retorno Acumulado**
```python
retorno_acumulado = ∏(1 + retorno_diário)
```

**Correlação**
```python
correlação = corr(retornos_ação1, retornos_ação2)
```

## 📈 Exemplos de Análise

### Interpretação dos Gráficos

**Gráfico de Preços**
- Mostra a evolução do preço de fechamento
- Permite identificar tendências de alta/baixa
- Hover mostra detalhes de cada ponto

**Performance Comparativa**
- Barras verdes: Performance positiva
- Barras vermelhas: Performance negativa
- Altura da barra: Magnitude da variação

**Matriz de Correlação**
- Valores próximos a 1: Alta correlação positiva
- Valores próximos a -1: Alta correlação negativa
- Valores próximos a 0: Baixa correlação

## 🛠️ Manutenção

### Atualizar Dados
Os dados são atualizados automaticamente quando o cache expira (padrão: 1 hora). Para forçar atualização:
```bash
curl -X POST http://localhost:5000/api/refresh
```

### Limpar Cache
```bash
rm -rf data/cache/*
```

### Logs
Os logs são exibidos no console durante a execução. Para salvar em arquivo:
```bash
python app.py > app.log 2>&1
```

## 🐛 Troubleshooting

### Erro: "No data found for ticker"
- Verifique a conexão com internet
- Confirme que o ticker está correto
- Tente novamente após alguns minutos

### Erro: "Module not found"
```bash
pip install -r requirements.txt --upgrade
```

### Gráficos não aparecem
- Limpe o cache do navegador
- Verifique se o Plotly CDN está acessível
- Tente em modo anônimo

### Performance lenta
- Aumente o timeout do cache
- Verifique a conexão com internet
- Reduza o período de análise

## 📚 Documentação Adicional

- [`FONTES_DADOS.md`](FONTES_DADOS.md) - **NOVO!** Documentação completa sobre fontes de dados
- [`PLANO_PROJETO.md`](PLANO_PROJETO.md) - Plano detalhado do projeto
- [`ARQUITETURA.md`](ARQUITETURA.md) - Arquitetura técnica completa
- [`EXEMPLOS_CODIGO.md`](EXEMPLOS_CODIGO.md) - Exemplos de código

## 🔒 Segurança

- ✅ Validação de inputs
- ✅ Sanitização de dados
- ✅ Variáveis de ambiente para dados sensíveis
- ✅ Rate limiting (recomendado para produção)
- ✅ HTTPS (recomendado para produção)

## 🚀 Deploy em Produção

### Opções de Deploy

**Heroku**
```bash
heroku create nome-do-app
git push heroku main
```

**AWS EC2**
- Use Gunicorn como servidor WSGI
- Configure Nginx como proxy reverso
- Habilite HTTPS com Let's Encrypt

**Docker**
```bash
docker build -t stock-analysis .
docker run -p 5000:5000 stock-analysis
```

## 📝 Melhorias Futuras

- [ ] Adicionar mais ações brasileiras
- [ ] Implementar filtros de período customizados
- [ ] Exportar relatórios em PDF
- [ ] Análise técnica avançada (RSI, MACD, Bandas de Bollinger)
- [ ] Comparação com índices (IBOVESPA, S&P 500)
- [ ] Alertas de preço por email
- [ ] Autenticação de usuários
- [ ] Portfolio tracking
- [ ] Previsões com Machine Learning

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

## 👤 Autor

Desenvolvido como projeto de análise de ações brasileiras.

## 📞 Suporte

Para dúvidas ou problemas:
- Abra uma issue no GitHub
- Consulte a documentação técnica
- Verifique os exemplos de código

## 🙏 Agradecimentos

- **yfinance** - Por fornecer acesso fácil aos dados do Yahoo Finance
- **Brapi** - Por fornecer API gratuita e confiável para dados da B3
- **Plotly** - Pela excelente biblioteca de visualização
- **Flask** - Pelo framework web simples e poderoso
- **Bootstrap** - Pela interface responsiva

---

**Nota**: Este sistema é para fins educacionais e de análise. Não constitui recomendação de investimento. Sempre consulte um profissional qualificado antes de tomar decisões financeiras.

**Última atualização**: Maio 2026
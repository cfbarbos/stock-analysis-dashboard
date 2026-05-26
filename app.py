from flask import Flask, render_template, jsonify, request
from flask_caching import Cache
from datetime import datetime
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Inicializar Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Configurar cache
cache = Cache(app, config={
    'CACHE_TYPE': 'simple',
    'CACHE_DEFAULT_TIMEOUT': 3600
})

# Importar módulos
from data.collector import StockDataCollector
from data.processor import StockDataProcessor
from services.analysis import StockAnalyzer
from services.visualization import ChartGenerator

# Configurações
STOCKS = {
    'PETR4': {'ticker': 'PETR4.SA', 'name': 'Petrobras', 'color': '#00A859'},
    'ITUB4': {'ticker': 'ITUB4.SA', 'name': 'Itaú', 'color': '#FF6600'},
    'VALE3': {'ticker': 'VALE3.SA', 'name': 'Vale', 'color': '#0066CC'},
    'BBAS3': {'ticker': 'BBAS3.SA', 'name': 'Banco do Brasil', 'color': '#FFDD00'}
}

# Usar dados do último ano (dados reais disponíveis)
from datetime import datetime, timedelta
END_DATE = datetime.now().strftime('%Y-%m-%d')
START_DATE = (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')

@app.route('/')
def index():
    """Página principal com dashboard"""
    try:
        # Coletar e processar dados
        collector = StockDataCollector()
        processor = StockDataProcessor()
        analyzer = StockAnalyzer()
        chart_gen = ChartGenerator()
        
        # Dados de todas as ações
        stocks_data = {}
        for key, stock in STOCKS.items():
            data = collector.fetch_stock_data(
                stock['ticker'], 
                START_DATE, 
                END_DATE
            )
            stocks_data[key] = processor.process_data(data)
        
        # Análises
        summary = analyzer.get_summary_statistics(stocks_data)
        comparison = analyzer.compare_stocks(stocks_data)
        
        # Gráficos
        charts = {
            'price': chart_gen.create_price_chart(stocks_data, STOCKS),
            'performance': chart_gen.create_performance_chart(comparison, STOCKS),
            'volume': chart_gen.create_volume_chart(stocks_data, STOCKS),
            'correlation': chart_gen.create_correlation_heatmap(stocks_data),
            'returns': chart_gen.create_returns_chart(stocks_data, STOCKS)
        }
        
        return render_template(
            'index.html',
            summary=summary,
            comparison=comparison,
            charts=charts,
            stocks=STOCKS
        )
        
    except Exception as e:
        return f"<h1>Erro ao carregar dados</h1><p>{str(e)}</p>", 500

@app.route('/api/stock/<ticker>')
@cache.cached(timeout=3600, query_string=True)
def get_stock_data(ticker):
    """API para dados de uma ação específica"""
    try:
        # Validar ticker
        valid_tickers = [s['ticker'] for s in STOCKS.values()]
        if ticker not in valid_tickers:
            return jsonify({'error': 'Ticker inválido'}), 400
        
        collector = StockDataCollector()
        processor = StockDataProcessor()
        
        data = collector.fetch_stock_data(ticker, START_DATE, END_DATE)
        processed = processor.process_data(data)
        
        return jsonify({
            'success': True,
            'ticker': ticker,
            'data': processed['metrics']
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/refresh', methods=['POST'])
def refresh_cache():
    """Limpar cache e recarregar dados"""
    try:
        cache.clear()
        return jsonify({'success': True, 'message': 'Cache limpo com sucesso'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/about')
def about():
    """Página sobre o projeto"""
    return """
    <html>
    <head>
        <title>Sobre - Análise de Ações</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body>
        <div class="container mt-5">
            <h1>Sobre o Projeto</h1>
            <p>Sistema de análise de ações brasileiras desenvolvido em Python/Flask.</p>
            <p><strong>Ações analisadas:</strong> Petrobras (PETR4), Itaú (ITUB4), Vale (VALE3), Banco do Brasil (BBAS3)</p>
            <p><strong>Período:</strong> 2025</p>
            <a href="/" class="btn btn-primary">Voltar ao Dashboard</a>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)

# Made with Bob

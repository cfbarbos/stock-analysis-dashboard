import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px

class ChartGenerator:
    """Gera visualizações com Plotly"""
    
    def __init__(self):
        self.template = 'plotly_white'
        self.height = 500
    
    def create_price_chart(self, stocks_data, stocks_config):
        """Gráfico de evolução de preços"""
        fig = go.Figure()
        
        for ticker, data in stocks_data.items():
            chart_data = data['chart_data']
            config = stocks_config[ticker]
            
            fig.add_trace(go.Scatter(
                x=chart_data['dates'],
                y=chart_data['close'],
                mode='lines',
                name=config['name'],
                line=dict(color=config['color'], width=2),
                hovertemplate='<b>%{fullData.name}</b><br>' +
                              'Data: %{x}<br>' +
                              'Preço: R$ %{y:.2f}<br>' +
                              '<extra></extra>'
            ))
        
        fig.update_layout(
            title='Evolução dos Preços de Fechamento - 2025',
            xaxis_title='Data',
            yaxis_title='Preço (R$)',
            template=self.template,
            height=self.height,
            hovermode='x unified',
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        return fig.to_html(full_html=False, include_plotlyjs='cdn')
    
    def create_performance_chart(self, comparison, stocks_config):
        """Gráfico de barras com performance"""
        tickers = list(comparison['performance'].keys())
        performances = list(comparison['performance'].values())
        colors = [stocks_config[t]['color'] for t in tickers]
        names = [stocks_config[t]['name'] for t in tickers]
        
        fig = go.Figure(data=[
            go.Bar(
                x=names,
                y=performances,
                marker_color=colors,
                text=[f'{p:.2f}%' for p in performances],
                textposition='outside',
                hovertemplate='<b>%{x}</b><br>' +
                              'Performance: %{y:.2f}%<br>' +
                              '<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title='Performance Comparativa - 2025',
            xaxis_title='Ação',
            yaxis_title='Variação (%)',
            template=self.template,
            height=self.height,
            showlegend=False
        )
        
        # Adicionar linha zero
        fig.add_hline(y=0, line_dash="dash", line_color="gray")
        
        return fig.to_html(full_html=False, include_plotlyjs='cdn')
    
    def create_volume_chart(self, stocks_data, stocks_config):
        """Gráfico de volume de negociação"""
        fig = go.Figure()
        
        for ticker, data in stocks_data.items():
            chart_data = data['chart_data']
            config = stocks_config[ticker]
            
            fig.add_trace(go.Bar(
                x=chart_data['dates'],
                y=chart_data['volume'],
                name=config['name'],
                marker_color=config['color'],
                opacity=0.7,
                hovertemplate='<b>%{fullData.name}</b><br>' +
                              'Data: %{x}<br>' +
                              'Volume: %{y:,.0f}<br>' +
                              '<extra></extra>'
            ))
        
        fig.update_layout(
            title='Volume de Negociação - 2025',
            xaxis_title='Data',
            yaxis_title='Volume',
            template=self.template,
            height=self.height,
            barmode='group',
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        return fig.to_html(full_html=False, include_plotlyjs='cdn')
    
    def create_correlation_heatmap(self, stocks_data):
        """Heatmap de correlação"""
        from data.processor import StockDataProcessor
        
        processor = StockDataProcessor()
        correlation = processor.calculate_correlation(stocks_data)
        
        fig = go.Figure(data=go.Heatmap(
            z=correlation.values,
            x=correlation.columns,
            y=correlation.index,
            colorscale='RdBu',
            zmid=0,
            text=correlation.values,
            texttemplate='%{text:.2f}',
            textfont={"size": 14},
            hovertemplate='%{y} vs %{x}<br>Correlação: %{z:.2f}<extra></extra>'
        ))
        
        fig.update_layout(
            title='Matriz de Correlação entre Ações',
            template=self.template,
            height=self.height
        )
        
        return fig.to_html(full_html=False, include_plotlyjs='cdn')
    
    def create_returns_chart(self, stocks_data, stocks_config):
        """Gráfico de retornos acumulados"""
        fig = go.Figure()
        
        for ticker, data in stocks_data.items():
            chart_data = data['chart_data']
            config = stocks_config[ticker]
            
            # Normalizar para começar em 100
            cumulative = [(r * 100) for r in chart_data['cumulative_returns']]
            
            fig.add_trace(go.Scatter(
                x=chart_data['dates'],
                y=cumulative,
                mode='lines',
                name=config['name'],
                line=dict(color=config['color'], width=2),
                fill='tonexty' if ticker != list(stocks_data.keys())[0] else None,
                hovertemplate='<b>%{fullData.name}</b><br>' +
                              'Data: %{x}<br>' +
                              'Retorno: %{y:.2f}<br>' +
                              '<extra></extra>'
            ))
        
        fig.update_layout(
            title='Retornos Acumulados - 2025 (Base 100)',
            xaxis_title='Data',
            yaxis_title='Retorno Acumulado',
            template=self.template,
            height=self.height,
            hovermode='x unified',
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        # Linha de referência em 100
        fig.add_hline(y=100, line_dash="dash", line_color="gray", 
                     annotation_text="Base 100")
        
        return fig.to_html(full_html=False, include_plotlyjs='cdn')

# Made with Bob

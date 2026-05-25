import pandas as pd
import numpy as np

class StockAnalyzer:
    """Realiza análises estatísticas de ações"""
    
    def get_summary_statistics(self, stocks_data):
        """
        Gera estatísticas resumidas de todas as ações
        
        Args:
            stocks_data: Dict com dados processados de cada ação
            
        Returns:
            Dict com estatísticas resumidas
        """
        summary = {}
        
        for ticker, data in stocks_data.items():
            metrics = data['metrics']
            summary[ticker] = {
                'performance': round(metrics['performance'], 2),
                'volatility': round(metrics['volatility'], 2),
                'avg_return': round(metrics['avg_return'], 4),
                'max_price': round(metrics['max_price'], 2),
                'min_price': round(metrics['min_price'], 2),
                'price_range': round(metrics['max_price'] - metrics['min_price'], 2),
                'avg_volume': int(metrics['avg_volume'])
            }
        
        # Identificar melhor e pior desempenho
        performances = {k: v['performance'] for k, v in summary.items()}
        summary['best_performer'] = max(performances, key=performances.get)
        summary['worst_performer'] = min(performances, key=performances.get)
        
        return summary
    
    def compare_stocks(self, stocks_data):
        """
        Compara performance entre ações
        
        Args:
            stocks_data: Dict com dados processados de cada ação
            
        Returns:
            Dict com comparações
        """
        comparison = {
            'performance': {},
            'volatility': {},
            'volume': {}
        }
        
        for ticker, data in stocks_data.items():
            metrics = data['metrics']
            comparison['performance'][ticker] = metrics['performance']
            comparison['volatility'][ticker] = metrics['volatility']
            comparison['volume'][ticker] = metrics['avg_volume']
        
        return comparison
    
    def calculate_risk_metrics(self, df):
        """Calcula métricas de risco"""
        returns = df['Close'].pct_change().dropna()
        
        return {
            'sharpe_ratio': self._sharpe_ratio(returns),
            'max_drawdown': self._max_drawdown(df['Close']),
            'var_95': np.percentile(returns, 5) * 100
        }
    
    def _sharpe_ratio(self, returns, risk_free_rate=0.1):
        """Calcula Sharpe Ratio"""
        excess_returns = returns - (risk_free_rate / 252)
        return np.sqrt(252) * excess_returns.mean() / returns.std()
    
    def _max_drawdown(self, prices):
        """Calcula drawdown máximo"""
        cummax = prices.cummax()
        drawdown = (prices - cummax) / cummax
        return drawdown.min() * 100

# Made with Bob

import pandas as pd
import numpy as np

class StockDataProcessor:
    """Processa e calcula métricas de dados de ações"""
    
    def process_data(self, df):
        """
        Processa dados brutos e calcula métricas
        
        Args:
            df: DataFrame com dados históricos
            
        Returns:
            Dict com dados processados e métricas
        """
        # Calcular retornos
        df['Returns'] = df['Close'].pct_change()
        df['Cumulative_Returns'] = (1 + df['Returns']).cumprod()
        
        # Métricas
        metrics = {
            'performance': self.calculate_performance(df),
            'volatility': self.calculate_volatility(df),
            'avg_return': df['Returns'].mean() * 100,
            'max_price': df['Close'].max(),
            'min_price': df['Close'].min(),
            'avg_volume': df['Volume'].mean(),
            'total_days': len(df),
            'start_price': df['Close'].iloc[0],
            'end_price': df['Close'].iloc[-1]
        }
        
        # Preparar dados para gráficos
        chart_data = {
            'dates': df.index.strftime('%Y-%m-%d').tolist(),
            'open': df['Open'].tolist(),
            'high': df['High'].tolist(),
            'low': df['Low'].tolist(),
            'close': df['Close'].tolist(),
            'volume': df['Volume'].tolist(),
            'returns': df['Returns'].fillna(0).tolist(),
            'cumulative_returns': df['Cumulative_Returns'].tolist()
        }
        
        return {
            'metrics': metrics,
            'chart_data': chart_data,
            'dataframe': df
        }
    
    def calculate_performance(self, df):
        """Calcula performance total do período"""
        start_price = df['Close'].iloc[0]
        end_price = df['Close'].iloc[-1]
        return ((end_price - start_price) / start_price) * 100
    
    def calculate_volatility(self, df):
        """Calcula volatilidade (desvio padrão dos retornos)"""
        returns = df['Close'].pct_change().dropna()
        return returns.std() * np.sqrt(252) * 100  # Anualizada
    
    def normalize_data(self, df, base=100):
        """Normaliza dados para comparação"""
        return (df / df.iloc[0]) * base
    
    def calculate_correlation(self, dataframes_dict):
        """
        Calcula correlação entre múltiplas ações
        
        Args:
            dataframes_dict: Dict com DataFrames de cada ação
            
        Returns:
            DataFrame com matriz de correlação
        """
        # Criar DataFrame com preços de fechamento
        prices = pd.DataFrame()
        for name, data in dataframes_dict.items():
            prices[name] = data['dataframe']['Close']
        
        # Calcular correlação
        correlation = prices.corr()
        return correlation

# Made with Bob

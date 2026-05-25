import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import pickle
import os
import requests
from time import sleep
import json

class StockDataCollector:
    """Coleta dados de ações de múltiplas fontes confiáveis"""
    
    def __init__(self, cache_dir='data/cache'):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
        
        # Configurar APIs alternativas
        self.alpha_vantage_key = os.getenv('ALPHA_VANTAGE_API_KEY', '')
        self.twelve_data_key = os.getenv('TWELVE_DATA_API_KEY', '')
        
    def fetch_stock_data(self, ticker, start_date, end_date, use_cache=True):
        """
        Busca dados históricos de uma ação usando múltiplas fontes
        
        Args:
            ticker: Código da ação (ex: 'PETR4.SA')
            start_date: Data inicial (formato: 'YYYY-MM-DD')
            end_date: Data final (formato: 'YYYY-MM-DD')
            use_cache: Se True, usa cache local
            
        Returns:
            DataFrame com dados históricos
            
        Raises:
            ValueError: Se nenhuma fonte conseguir retornar dados válidos
        """
        cache_file = os.path.join(
            self.cache_dir, 
            f"{ticker}_{start_date}_{end_date}.pkl"
        )
        
        # Verificar cache
        if use_cache and os.path.exists(cache_file):
            print(f"✓ Carregando {ticker} do cache...")
            cached_data = self.load_from_cache(cache_file)
            if self.validate_data(cached_data, strict=False):
                return cached_data
            else:
                print(f"⚠ Cache inválido para {ticker}, buscando dados novos...")
        
        # Tentar múltiplas fontes em ordem de prioridade
        sources = [
            ('Yahoo Finance', self._fetch_from_yahoo),
            ('Brapi (B3)', self._fetch_from_brapi),
            ('Alpha Vantage', self._fetch_from_alpha_vantage),
            ('Twelve Data', self._fetch_from_twelve_data),
        ]
        
        last_error = None
        for source_name, fetch_func in sources:
            try:
                print(f"→ Tentando buscar {ticker} via {source_name}...")
                df = fetch_func(ticker, start_date, end_date)
                
                if df is not None and not df.empty:
                    # Validar dados
                    if self.validate_data(df, strict=True):
                        print(f"✓ Dados obtidos com sucesso via {source_name}")
                        
                        # Salvar em cache
                        if use_cache:
                            self.save_to_cache(df, cache_file)
                        
                        return df
                    else:
                        print(f"✗ Dados de {source_name} falharam na validação")
                        
            except Exception as e:
                last_error = e
                print(f"✗ Erro ao buscar via {source_name}: {str(e)}")
                continue
        
        # Se todas as fontes falharam
        error_msg = f"Não foi possível obter dados válidos para {ticker} de nenhuma fonte disponível."
        if last_error:
            error_msg += f" Último erro: {str(last_error)}"
        raise ValueError(error_msg)
    
    def _fetch_from_yahoo(self, ticker, start_date, end_date):
        """Busca dados do Yahoo Finance"""
        try:
            stock = yf.Ticker(ticker)
            df = stock.history(start=start_date, end=end_date, auto_adjust=False)
            
            if df.empty:
                raise ValueError(f"Yahoo Finance não retornou dados para {ticker}")
            
            # Garantir que temos as colunas necessárias
            if 'Adj Close' in df.columns:
                df = df.drop('Adj Close', axis=1)
            if 'Dividends' in df.columns:
                df = df.drop('Dividends', axis=1)
            if 'Stock Splits' in df.columns:
                df = df.drop('Stock Splits', axis=1)
            
            return df
        except Exception as e:
            raise ValueError(f"Erro no Yahoo Finance: {str(e)}")
    
    def _fetch_from_alpha_vantage(self, ticker, start_date, end_date):
        """Busca dados da Alpha Vantage API"""
        if not self.alpha_vantage_key:
            raise ValueError("Alpha Vantage API key não configurada")
        
        # Converter ticker brasileiro para formato Alpha Vantage
        # Remove .SA e adiciona prefixo para ações brasileiras
    
    def _fetch_from_brapi(self, ticker, start_date, end_date):
        """Busca dados da Brapi (API brasileira gratuita para B3)"""
        # Converter ticker (remover .SA)
        symbol = ticker.replace('.SA', '')
        
        # Calcular range apropriado baseado no período solicitado
        start_dt = pd.to_datetime(start_date)
        end_dt = pd.to_datetime(end_date)
        days_diff = (end_dt - start_dt).days
        
        # Brapi suporta: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max
        if days_diff <= 5:
            range_param = '5d'
        elif days_diff <= 30:
            range_param = '1mo'
        elif days_diff <= 90:
            range_param = '3mo'
        elif days_diff <= 180:
            range_param = '6mo'
        elif days_diff <= 365:
            range_param = '1y'
        elif days_diff <= 730:
            range_param = '2y'
        elif days_diff <= 1825:
            range_param = '5y'
        else:
            range_param = 'max'
        
        url = f'https://brapi.dev/api/quote/{symbol}'
        params = {
            'range': range_param,
            'interval': '1d',
            'fundamental': 'false'
        }
        
        try:
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            if 'results' not in data or not data['results']:
                raise ValueError("Brapi não retornou dados")
            
            result = data['results'][0]
            historical = result.get('historicalDataPrice', [])
            
            if not historical:
                raise ValueError("Sem dados históricos na Brapi")
            
            # Converter para DataFrame
            df = pd.DataFrame(historical)
            df['date'] = pd.to_datetime(df['date'], unit='s')
            df.set_index('date', inplace=True)
            df = df.sort_index()
            
            # Renomear colunas para padrão
            df = df.rename(columns={
                'open': 'Open',
                'high': 'High',
                'low': 'Low',
                'close': 'Close',
                'volume': 'Volume'
            })
            
            # Filtrar por período (com tolerância)
            df_filtered = df[(df.index >= start_date) & (df.index <= end_date)]
            
            # Se não houver dados no período exato, usar o que está disponível
            if df_filtered.empty and not df.empty:
                print(f"⚠ Brapi: Usando dados disponíveis (período solicitado não disponível)")
                return df[['Open', 'High', 'Low', 'Close', 'Volume']]
            elif df_filtered.empty:
                raise ValueError("Nenhum dado disponível na Brapi")
            
            return df_filtered[['Open', 'High', 'Low', 'Close', 'Volume']]
            
        except requests.exceptions.RequestException as e:
            raise ValueError(f"Erro de conexão com Brapi: {str(e)}")
        except (KeyError, IndexError) as e:
            raise ValueError(f"Erro ao processar dados da Brapi: {str(e)}")
        symbol = ticker.replace('.SA', '')
        
        url = 'https://www.alphavantage.co/query'
        params = {
            'function': 'TIME_SERIES_DAILY',
            'symbol': f'SAO:{symbol}',  # Prefixo para B3
            'outputsize': 'full',
            'apikey': self.alpha_vantage_key
        }
        
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        if 'Error Message' in data:
            raise ValueError(f"Alpha Vantage error: {data['Error Message']}")
        
        if 'Note' in data:
            raise ValueError("Alpha Vantage API rate limit reached")
        
        time_series = data.get('Time Series (Daily)', {})
        if not time_series:
            raise ValueError("Nenhum dado retornado pela Alpha Vantage")
        
        # Converter para DataFrame
        df = pd.DataFrame.from_dict(time_series, orient='index')
        df.index = pd.to_datetime(df.index)
        df = df.sort_index()
        
        # Renomear colunas
        df.columns = ['Open', 'High', 'Low', 'Close', 'Volume']
        df = df.astype(float)
        
        # Filtrar por período
        df = df[(df.index >= start_date) & (df.index <= end_date)]
        
        return df
    
    def _fetch_from_twelve_data(self, ticker, start_date, end_date):
        """Busca dados da Twelve Data API"""
        if not self.twelve_data_key:
            raise ValueError("Twelve Data API key não configurada")
        
        # Converter ticker brasileiro
        symbol = ticker.replace('.SA', '')
        
        url = 'https://api.twelvedata.com/time_series'
        params = {
            'symbol': f'{symbol}:B3',  # Formato para B3
            'interval': '1day',
            'start_date': start_date,
            'end_date': end_date,
            'apikey': self.twelve_data_key,
            'format': 'JSON'
        }
        
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        if 'status' in data and data['status'] == 'error':
            raise ValueError(f"Twelve Data error: {data.get('message', 'Unknown error')}")
        
        values = data.get('values', [])
        if not values:
            raise ValueError("Nenhum dado retornado pela Twelve Data")
        
        # Converter para DataFrame
        df = pd.DataFrame(values)
        df['datetime'] = pd.to_datetime(df['datetime'])
        df.set_index('datetime', inplace=True)
        df = df.sort_index()
        
        # Renomear e converter colunas
        df = df.rename(columns={
            'open': 'Open',
            'high': 'High',
            'low': 'Low',
            'close': 'Close',
            'volume': 'Volume'
        })
        
        df = df[['Open', 'High', 'Low', 'Close', 'Volume']].astype(float)
        
        return df
    
    def validate_data(self, df, strict=True):
        """
        Valida dados recebidos
        
        Args:
            df: DataFrame com dados
            strict: Se True, aplica validações mais rigorosas
            
        Returns:
            bool: True se dados são válidos
        """
        if df is None or df.empty:
            print("✗ Validação falhou: DataFrame vazio")
            return False
        
        # Verificar colunas obrigatórias
        required_columns = ['Open', 'High', 'Low', 'Close', 'Volume']
        for col in required_columns:
            if col not in df.columns:
                print(f"✗ Validação falhou: Coluna {col} não encontrada")
                return False
        
        # Verificar valores nulos
        null_counts = df[required_columns].isnull().sum()
        if null_counts.any():
            if strict:
                print(f"✗ Validação falhou: Valores nulos encontrados: {null_counts[null_counts > 0].to_dict()}")
                return False
            else:
                print(f"⚠ Aviso: Valores nulos encontrados: {null_counts[null_counts > 0].to_dict()}")
        
        # Verificar valores negativos
        for col in ['Open', 'High', 'Low', 'Close']:
            if (df[col] <= 0).any():
                print(f"✗ Validação falhou: Valores negativos ou zero em {col}")
                return False
        
        # Verificar consistência High >= Low
        if (df['High'] < df['Low']).any():
            print("✗ Validação falhou: High menor que Low")
            return False
        
        # Verificar quantidade mínima de dados
        min_rows = 30 if strict else 1
        if len(df) < min_rows:
            print(f"✗ Validação falhou: Apenas {len(df)} linhas (mínimo: {min_rows})")
            return False
        
        print(f"✓ Validação passou: {len(df)} linhas de dados válidos")
        return True
    
    def save_to_cache(self, data, filepath):
        """Salva dados em cache"""
        try:
            with open(filepath, 'wb') as f:
                pickle.dump(data, f)
            print(f"✓ Dados salvos em cache: {filepath}")
        except Exception as e:
            print(f"⚠ Erro ao salvar cache: {str(e)}")
    
    def load_from_cache(self, filepath):
        """Carrega dados do cache"""
        try:
            with open(filepath, 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            print(f"⚠ Erro ao carregar cache: {str(e)}")
            return None
    
    def clear_cache(self, ticker=None):
        """
        Limpa cache de dados
        
        Args:
            ticker: Se especificado, limpa apenas cache deste ticker
        """
        if ticker:
            pattern = f"{ticker}_*.pkl"
            files = [f for f in os.listdir(self.cache_dir) if f.startswith(ticker)]
        else:
            files = [f for f in os.listdir(self.cache_dir) if f.endswith('.pkl')]
        
        for file in files:
            filepath = os.path.join(self.cache_dir, file)
            try:
                os.remove(filepath)
                print(f"✓ Cache removido: {file}")
            except Exception as e:
                print(f"⚠ Erro ao remover {file}: {str(e)}")

# Made with Bob

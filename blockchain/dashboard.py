"""
Dashboard con reportes usando IA para análisis de datos de blockchain
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import json
import os
from typing import Dict, List, Any
import warnings
warnings.filterwarnings('ignore')

# Configurar estilo de gráficos
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")


class BlockchainDashboard:
    """Dashboard para análisis de datos de blockchain con reportes de IA"""
    
    def __init__(self, data_dir: str = "data_output"):
        self.data_dir = data_dir
        self.transactions_df = None
        self.market_data_df = None
        self.portfolios_df = None
        self.blockchain_df = None
        self.load_data()
    
    def load_data(self):
        """Carga todos los datos desde los archivos CSV"""
        try:
            # Cargar transacciones
            self.transactions_df = pd.read_csv(os.path.join(self.data_dir, "transactions.csv"))
            if 'datetime' in self.transactions_df.columns:
                self.transactions_df['datetime'] = pd.to_datetime(self.transactions_df['datetime'])
            else:
                self.transactions_df['datetime'] = pd.to_datetime(self.transactions_df['timestamp'], unit='s')
            
            # Cargar datos de mercado
            self.market_data_df = pd.read_csv(os.path.join(self.data_dir, "market_data.csv"))
            if 'datetime' in self.market_data_df.columns:
                self.market_data_df['datetime'] = pd.to_datetime(self.market_data_df['datetime'])
            else:
                self.market_data_df['datetime'] = pd.to_datetime(self.market_data_df['timestamp'], unit='s')
            
            # Cargar portafolios
            self.portfolios_df = pd.read_csv(os.path.join(self.data_dir, "portfolios.csv"))
            
            # Cargar datos de blockchain
            self.blockchain_df = pd.read_csv(os.path.join(self.data_dir, "blockchain_data.csv"))
            
            print("Datos cargados exitosamente")
            
        except Exception as e:
            print(f"Error al cargar datos: {e}")
    
    def generate_ai_insights(self) -> Dict[str, Any]:
        """Genera insights usando análisis de IA simulado"""
        insights = {
            'timestamp': datetime.now().isoformat(),
            'total_transactions': len(self.transactions_df),
            'total_volume_usd': self.transactions_df['usd_value'].sum(),
            'average_transaction_value': self.transactions_df['usd_value'].mean(),
            'most_active_crypto': self.transactions_df['crypto_type'].value_counts().index[0],
            'price_volatility_analysis': self._analyze_volatility(),
            'transaction_patterns': self._analyze_transaction_patterns(),
            'market_trends': self._analyze_market_trends(),
            'risk_assessment': self._assess_risk(),
            'investment_recommendations': self._generate_investment_recommendations()
        }
        return insights
    
    def _analyze_volatility(self) -> Dict[str, Any]:
        """Analiza la volatilidad de las criptomonedas"""
        volatility_data = {}
        
        for crypto in self.market_data_df['crypto_type'].unique():
            crypto_data = self.market_data_df[self.market_data_df['crypto_type'] == crypto]
            prices = crypto_data['price'].values
            
            # Calcular volatilidad (desviación estándar de los retornos)
            returns = np.diff(prices) / prices[:-1]
            volatility = np.std(returns) * np.sqrt(24 * 365)  # Volatilidad anualizada
            
            volatility_data[crypto] = {
                'volatility': round(volatility * 100, 2),
                'price_range': {
                    'min': round(prices.min(), 2),
                    'max': round(prices.max(), 2)
                },
                'current_price': round(prices[-1], 2)
            }
        
        return volatility_data
    
    def _analyze_transaction_patterns(self) -> Dict[str, Any]:
        """Analiza patrones en las transacciones"""
        # Asegurar que datetime esté en formato correcto
        if 'datetime' in self.transactions_df.columns:
            self.transactions_df['datetime'] = pd.to_datetime(self.transactions_df['datetime'])
            # Análisis por hora del día
            self.transactions_df['hour'] = self.transactions_df['datetime'].dt.hour
            hourly_volume = self.transactions_df.groupby('hour')['usd_value'].sum()
            
            # Análisis por día de la semana
            self.transactions_df['day_of_week'] = self.transactions_df['datetime'].dt.day_name()
            daily_volume = self.transactions_df.groupby('day_of_week')['usd_value'].sum()
        else:
            # Si no hay columna datetime, usar timestamp
            self.transactions_df['datetime'] = pd.to_datetime(self.transactions_df['timestamp'], unit='s')
            self.transactions_df['hour'] = self.transactions_df['datetime'].dt.hour
            hourly_volume = self.transactions_df.groupby('hour')['usd_value'].sum()
            
            self.transactions_df['day_of_week'] = self.transactions_df['datetime'].dt.day_name()
            daily_volume = self.transactions_df.groupby('day_of_week')['usd_value'].sum()
        
        # Análisis de tamaño de transacciones
        transaction_sizes = self.transactions_df['usd_value']
        
        return {
            'peak_hour': int(hourly_volume.idxmax()),
            'peak_day': daily_volume.idxmax(),
            'average_transaction_size': round(transaction_sizes.mean(), 2),
            'median_transaction_size': round(transaction_sizes.median(), 2),
            'large_transactions_count': len(transaction_sizes[transaction_sizes > transaction_sizes.quantile(0.95)]),
            'hourly_distribution': hourly_volume.to_dict(),
            'daily_distribution': daily_volume.to_dict()
        }
    
    def _analyze_market_trends(self) -> Dict[str, Any]:
        """Analiza tendencias del mercado"""
        trends = {}
        
        for crypto in self.market_data_df['crypto_type'].unique():
            crypto_data = self.market_data_df[self.market_data_df['crypto_type'] == crypto]
            prices = crypto_data['price'].values
            
            # Calcular tendencia (pendiente de regresión lineal)
            x = np.arange(len(prices))
            slope = np.polyfit(x, prices, 1)[0]
            
            # Calcular RSI simulado
            rsi = self._calculate_rsi(prices)
            
            trends[crypto] = {
                'trend_direction': 'bullish' if slope > 0 else 'bearish',
                'trend_strength': round(abs(slope), 4),
                'rsi': round(rsi, 2),
                'price_change_24h': round(crypto_data['change_24h'].iloc[-1], 2),
                'volume_24h': round(crypto_data['volume_24h'].iloc[-1], 2)
            }
        
        return trends
    
    def _calculate_rsi(self, prices: np.ndarray, period: int = 14) -> float:
        """Calcula el RSI (Relative Strength Index)"""
        if len(prices) < period + 1:
            return 50.0
        
        deltas = np.diff(prices)
        gains = np.where(deltas > 0, deltas, 0)
        losses = np.where(deltas < 0, -deltas, 0)
        
        avg_gains = np.mean(gains[-period:])
        avg_losses = np.mean(losses[-period:])
        
        if avg_losses == 0:
            return 100.0
        
        rs = avg_gains / avg_losses
        rsi = 100 - (100 / (1 + rs))
        
        return rsi
    
    def _assess_risk(self) -> Dict[str, Any]:
        """Evalúa el riesgo del mercado"""
        # Calcular VaR (Value at Risk) simulado
        returns = self.transactions_df['usd_value'].pct_change().dropna()
        var_95 = np.percentile(returns, 5)
        var_99 = np.percentile(returns, 1)
        
        # Análisis de concentración
        crypto_concentration = self.transactions_df['crypto_type'].value_counts(normalize=True)
        hhi = (crypto_concentration ** 2).sum()  # Herfindahl-Hirschman Index
        
        return {
            'var_95': round(var_95 * 100, 2),
            'var_99': round(var_99 * 100, 2),
            'market_concentration': round(hhi, 4),
            'risk_level': 'high' if hhi > 0.25 else 'medium' if hhi > 0.15 else 'low',
            'diversification_score': round(1 - hhi, 4)
        }
    
    def _generate_investment_recommendations(self) -> List[Dict[str, Any]]:
        """Genera recomendaciones de inversión basadas en IA"""
        recommendations = []
        
        # Analizar cada criptomoneda
        for crypto in self.market_data_df['crypto_type'].unique():
            crypto_data = self.market_data_df[self.market_data_df['crypto_type'] == crypto]
            prices = crypto_data['price'].values
            
            # Calcular métricas
            returns = np.diff(prices) / prices[:-1]
            volatility = np.std(returns)
            avg_return = np.mean(returns)
            sharpe_ratio = avg_return / volatility if volatility > 0 else 0
            
            # Generar recomendación
            if sharpe_ratio > 0.5 and volatility < 0.1:
                recommendation = 'BUY'
                confidence = 'high'
            elif sharpe_ratio > 0.2:
                recommendation = 'HOLD'
                confidence = 'medium'
            else:
                recommendation = 'SELL'
                confidence = 'low'
            
            recommendations.append({
                'crypto': crypto,
                'recommendation': recommendation,
                'confidence': confidence,
                'sharpe_ratio': round(sharpe_ratio, 4),
                'volatility': round(volatility * 100, 2),
                'expected_return': round(avg_return * 100, 2)
            })
        
        return sorted(recommendations, key=lambda x: x['sharpe_ratio'], reverse=True)
    
    def create_report_1_transaction_analysis(self):
        """Reporte 1: Análisis de Transacciones"""
        print("Generando Reporte 1: Análisis de Transacciones...")
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Reporte 1: Análisis de Transacciones', fontsize=16, fontweight='bold')
        
        # Gráfico 1: Volumen por criptomoneda
        crypto_volume = self.transactions_df.groupby('crypto_type')['usd_value'].sum().sort_values(ascending=False)
        axes[0, 0].bar(crypto_volume.index, crypto_volume.values)
        axes[0, 0].set_title('Volumen de Transacciones por Criptomoneda')
        axes[0, 0].set_ylabel('Volumen (USD)')
        axes[0, 0].tick_params(axis='x', rotation=45)
        
        # Gráfico 2: Distribución de tamaños de transacciones
        axes[0, 1].hist(self.transactions_df['usd_value'], bins=50, alpha=0.7, edgecolor='black')
        axes[0, 1].set_title('Distribución de Tamaños de Transacciones')
        axes[0, 1].set_xlabel('Valor (USD)')
        axes[0, 1].set_ylabel('Frecuencia')
        
        # Gráfico 3: Actividad por hora del día
        if 'hour' not in self.transactions_df.columns:
            self.transactions_df['datetime'] = pd.to_datetime(self.transactions_df['datetime'])
            self.transactions_df['hour'] = self.transactions_df['datetime'].dt.hour
        
        hourly_activity = self.transactions_df.groupby('hour').size()
        axes[1, 0].plot(hourly_activity.index, hourly_activity.values, marker='o')
        axes[1, 0].set_title('Actividad de Transacciones por Hora')
        axes[1, 0].set_xlabel('Hora del Día')
        axes[1, 0].set_ylabel('Número de Transacciones')
        axes[1, 0].grid(True, alpha=0.3)
        
        # Gráfico 4: Top 10 wallets más activos
        top_wallets = self.transactions_df['sender'].value_counts().head(10)
        axes[1, 1].barh(range(len(top_wallets)), top_wallets.values)
        axes[1, 1].set_yticks(range(len(top_wallets)))
        axes[1, 1].set_yticklabels([f"Wallet {i+1}" for i in range(len(top_wallets))])
        axes[1, 1].set_title('Top 10 Wallets Más Activos')
        axes[1, 1].set_xlabel('Número de Transacciones')
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.data_dir, 'reporte_1_transacciones.png'), dpi=300, bbox_inches='tight')
        plt.show()
        
        print("Reporte 1 guardado como 'reporte_1_transacciones.png'")
    
    def create_report_2_market_analysis(self):
        """Reporte 2: Análisis de Mercado"""
        print("Generando Reporte 2: Análisis de Mercado...")
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Reporte 2: Análisis de Mercado', fontsize=16, fontweight='bold')
        
        # Gráfico 1: Evolución de precios de las principales criptomonedas
        top_cryptos = ['BTC', 'ETH', 'ADA', 'DOT', 'LINK']
        for crypto in top_cryptos:
            crypto_data = self.market_data_df[self.market_data_df['crypto_type'] == crypto]
            if not crypto_data.empty:
                axes[0, 0].plot(crypto_data['datetime'], crypto_data['price'], label=crypto, linewidth=2)
        
        axes[0, 0].set_title('Evolución de Precios - Principales Criptomonedas')
        axes[0, 0].set_ylabel('Precio (USD)')
        axes[0, 0].legend()
        axes[0, 0].tick_params(axis='x', rotation=45)
        axes[0, 0].grid(True, alpha=0.3)
        
        # Gráfico 2: Volatilidad por criptomoneda
        volatility_data = []
        crypto_names = []
        for crypto in self.market_data_df['crypto_type'].unique():
            crypto_data = self.market_data_df[self.market_data_df['crypto_type'] == crypto]
            prices = crypto_data['price'].values
            returns = np.diff(prices) / prices[:-1]
            volatility = np.std(returns) * 100
            volatility_data.append(volatility)
            crypto_names.append(crypto)
        
        axes[0, 1].bar(crypto_names, volatility_data)
        axes[0, 1].set_title('Volatilidad por Criptomoneda')
        axes[0, 1].set_ylabel('Volatilidad (%)')
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # Gráfico 3: Capitalización de mercado
        market_cap_data = self.market_data_df.groupby('crypto_type')['market_cap'].mean().sort_values(ascending=False)
        axes[1, 0].bar(market_cap_data.index, market_cap_data.values)
        axes[1, 0].set_title('Capitalización de Mercado Promedio')
        axes[1, 0].set_ylabel('Capitalización (USD)')
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Gráfico 4: Correlación entre criptomonedas
        price_pivot = self.market_data_df.pivot(index='datetime', columns='crypto_type', values='price')
        correlation_matrix = price_pivot.corr()
        
        im = axes[1, 1].imshow(correlation_matrix, cmap='coolwarm', aspect='auto')
        axes[1, 1].set_title('Matriz de Correlación de Precios')
        axes[1, 1].set_xticks(range(len(correlation_matrix.columns)))
        axes[1, 1].set_yticks(range(len(correlation_matrix.index)))
        axes[1, 1].set_xticklabels(correlation_matrix.columns, rotation=45)
        axes[1, 1].set_yticklabels(correlation_matrix.index)
        
        # Añadir valores de correlación
        for i in range(len(correlation_matrix.index)):
            for j in range(len(correlation_matrix.columns)):
                text = axes[1, 1].text(j, i, f'{correlation_matrix.iloc[i, j]:.2f}',
                                     ha="center", va="center", color="black", fontsize=8)
        
        plt.colorbar(im, ax=axes[1, 1])
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.data_dir, 'reporte_2_mercado.png'), dpi=300, bbox_inches='tight')
        plt.show()
        
        print("Reporte 2 guardado como 'reporte_2_mercado.png'")
    
    def create_report_3_investment_analysis(self):
        """Reporte 3: Análisis de Inversiones"""
        print("Generando Reporte 3: Análisis de Inversiones...")
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Reporte 3: Análisis de Inversiones', fontsize=16, fontweight='bold')
        
        # Gráfico 1: Distribución de portafolios por valor total
        portfolio_values = []
        for portfolio in self.portfolios_df['holdings']:
            try:
                holdings = eval(portfolio)  # Convertir string a dict
                total_value = sum(holding['value_usd'] for holding in holdings.values())
                portfolio_values.append(total_value)
            except:
                continue
        
        axes[0, 0].hist(portfolio_values, bins=30, alpha=0.7, edgecolor='black')
        axes[0, 0].set_title('Distribución de Valores de Portafolio')
        axes[0, 0].set_xlabel('Valor Total (USD)')
        axes[0, 0].set_ylabel('Frecuencia')
        
        # Gráfico 2: Rendimiento promedio por criptomoneda
        crypto_performance = {}
        for crypto in self.market_data_df['crypto_type'].unique():
            crypto_data = self.market_data_df[self.market_data_df['crypto_type'] == crypto]
            if not crypto_data.empty:
                prices = crypto_data['price'].values
                total_return = ((prices[-1] - prices[0]) / prices[0]) * 100
                crypto_performance[crypto] = total_return
        
        cryptos = list(crypto_performance.keys())
        returns = list(crypto_performance.values())
        
        colors = ['green' if r > 0 else 'red' for r in returns]
        axes[0, 1].bar(cryptos, returns, color=colors, alpha=0.7)
        axes[0, 1].set_title('Rendimiento Total por Criptomoneda')
        axes[0, 1].set_ylabel('Rendimiento (%)')
        axes[0, 1].tick_params(axis='x', rotation=45)
        axes[0, 1].axhline(y=0, color='black', linestyle='-', alpha=0.3)
        
        # Gráfico 3: Análisis de riesgo-rendimiento
        risk_return_data = []
        crypto_names = []
        
        for crypto in self.market_data_df['crypto_type'].unique():
            crypto_data = self.market_data_df[self.market_data_df['crypto_type'] == crypto]
            if not crypto_data.empty:
                prices = crypto_data['price'].values
                returns = np.diff(prices) / prices[:-1]
                risk = np.std(returns) * 100
                return_avg = np.mean(returns) * 100
                risk_return_data.append((risk, return_avg))
                crypto_names.append(crypto)
        
        if risk_return_data:
            risks, returns = zip(*risk_return_data)
            scatter = axes[1, 0].scatter(risks, returns, s=100, alpha=0.7)
            
            # Añadir etiquetas
            for i, crypto in enumerate(crypto_names):
                axes[1, 0].annotate(crypto, (risks[i], returns[i]), 
                                  xytext=(5, 5), textcoords='offset points', fontsize=8)
            
            axes[1, 0].set_title('Análisis Riesgo-Rendimiento')
            axes[1, 0].set_xlabel('Riesgo (Volatilidad %)')
            axes[1, 0].set_ylabel('Rendimiento Promedio (%)')
            axes[1, 0].grid(True, alpha=0.3)
        
        # Gráfico 4: Recomendaciones de inversión
        insights = self.generate_ai_insights()
        recommendations = insights['investment_recommendations']
        
        rec_counts = {}
        for rec in recommendations:
            recommendation = rec['recommendation']
            rec_counts[recommendation] = rec_counts.get(recommendation, 0) + 1
        
        axes[1, 1].pie(rec_counts.values(), labels=rec_counts.keys(), autopct='%1.1f%%', startangle=90)
        axes[1, 1].set_title('Distribución de Recomendaciones de IA')
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.data_dir, 'reporte_3_inversiones.png'), dpi=300, bbox_inches='tight')
        plt.show()
        
        print("Reporte 3 guardado como 'reporte_3_inversiones.png'")
    
    def generate_all_reports(self):
        """Genera todos los reportes del dashboard"""
        print("=== INICIANDO GENERACIÓN DE REPORTES ===")
        
        # Generar reportes
        self.create_report_1_transaction_analysis()
        self.create_report_2_market_analysis()
        self.create_report_3_investment_analysis()
        
        # Generar insights de IA
        insights = self.generate_ai_insights()
        
        # Guardar insights
        insights_file = os.path.join(self.data_dir, 'ai_insights.json')
        with open(insights_file, 'w', encoding='utf-8') as f:
            json.dump(insights, f, indent=2, ensure_ascii=False)
        
        print(f"Insights de IA guardados en {insights_file}")
        print("=== GENERACIÓN DE REPORTES COMPLETADA ===")
        
        # Mostrar resumen de insights
        self.print_insights_summary(insights)
    
    def print_insights_summary(self, insights: Dict[str, Any]):
        """Imprime un resumen de los insights generados"""
        print("\n=== RESUMEN DE INSIGHTS DE IA ===")
        print(f"Total de transacciones analizadas: {insights['total_transactions']:,}")
        print(f"Volumen total en USD: ${insights['total_volume_usd']:,.2f}")
        print(f"Valor promedio por transacción: ${insights['average_transaction_value']:,.2f}")
        print(f"Criptomoneda más activa: {insights['most_active_crypto']}")
        print(f"Hora pico de actividad: {insights['transaction_patterns']['peak_hour']}:00")
        print(f"Día pico de actividad: {insights['transaction_patterns']['peak_day']}")
        
        print("\n=== RECOMENDACIONES DE INVERSIÓN (Top 5) ===")
        for i, rec in enumerate(insights['investment_recommendations'][:5]):
            print(f"{i+1}. {rec['crypto']}: {rec['recommendation']} "
                  f"(Confianza: {rec['confidence']}, Sharpe: {rec['sharpe_ratio']})")
        
        print("\n=== ANÁLISIS DE RIESGO ===")
        risk = insights['risk_assessment']
        print(f"Nivel de riesgo: {risk['risk_level'].upper()}")
        print(f"VaR 95%: {risk['var_95']}%")
        print(f"Puntuación de diversificación: {risk['diversification_score']}")


if __name__ == "__main__":
    # Crear dashboard
    dashboard = BlockchainDashboard()
    dashboard.generate_all_reports()

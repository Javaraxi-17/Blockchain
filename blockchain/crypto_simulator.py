"""
Simulador de criptomonedas para generar datos de inversión
"""

import random
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any
import json


class CryptoSimulator:
    """Simulador de mercado de criptomonedas"""
    
    def __init__(self):
        self.crypto_types = [
            "BTC", "ETH", "ADA", "DOT", "LINK", "UNI", "AAVE", "COMP",
            "MKR", "SNX", "YFI", "SUSHI", "CRV", "1INCH", "ALPHA"
        ]
        
        # Precios base de las criptomonedas (en USD)
        self.base_prices = {
            "BTC": 45000.0,
            "ETH": 3000.0,
            "ADA": 1.2,
            "DOT": 25.0,
            "LINK": 15.0,
            "UNI": 20.0,
            "AAVE": 300.0,
            "COMP": 400.0,
            "MKR": 2000.0,
            "SNX": 8.0,
            "YFI": 30000.0,
            "SUSHI": 5.0,
            "CRV": 2.0,
            "1INCH": 3.0,
            "ALPHA": 0.8
        }
        
        self.current_prices = self.base_prices.copy()
        self.price_history = {crypto: [] for crypto in self.crypto_types}
        
        # Direcciones de wallet simuladas
        self.wallet_addresses = self._generate_wallet_addresses(1000)
        
    def _generate_wallet_addresses(self, count: int) -> List[str]:
        """Genera direcciones de wallet simuladas"""
        addresses = []
        for i in range(count):
            # Simular formato de dirección Bitcoin
            address = f"1{''.join(random.choices('ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz123456789', k=33))}"
            addresses.append(address)
        return addresses
    
    def update_prices(self):
        """Actualiza los precios de las criptomonedas con volatilidad realista"""
        for crypto in self.crypto_types:
            # Volatilidad diferente para cada cripto
            volatility = {
                "BTC": 0.02,  # 2% de volatilidad
                "ETH": 0.03,  # 3% de volatilidad
                "ADA": 0.05,  # 5% de volatilidad
                "DOT": 0.04,  # 4% de volatilidad
                "LINK": 0.06,  # 6% de volatilidad
                "UNI": 0.07,  # 7% de volatilidad
                "AAVE": 0.08,  # 8% de volatilidad
                "COMP": 0.08,  # 8% de volatilidad
                "MKR": 0.06,  # 6% de volatilidad
                "SNX": 0.09,  # 9% de volatilidad
                "YFI": 0.10,  # 10% de volatilidad
                "SUSHI": 0.12,  # 12% de volatilidad
                "CRV": 0.11,  # 11% de volatilidad
                "1INCH": 0.13,  # 13% de volatilidad
                "ALPHA": 0.15   # 15% de volatilidad
            }
            
            # Calcular cambio de precio
            change_percent = random.gauss(0, volatility[crypto])
            price_change = self.current_prices[crypto] * change_percent
            new_price = self.current_prices[crypto] + price_change
            
            # Asegurar que el precio no sea negativo
            self.current_prices[crypto] = max(new_price, 0.01)
            
            # Guardar en historial
            self.price_history[crypto].append({
                'timestamp': time.time(),
                'price': self.current_prices[crypto],
                'change_percent': change_percent * 100
            })
    
    def generate_transaction(self) -> Dict[str, Any]:
        """Genera una transacción aleatoria"""
        sender = random.choice(self.wallet_addresses)
        receiver = random.choice(self.wallet_addresses)
        
        # Asegurar que sender y receiver sean diferentes
        while sender == receiver:
            receiver = random.choice(self.wallet_addresses)
        
        crypto_type = random.choice(self.crypto_types)
        current_price = self.current_prices[crypto_type]
        
        # Generar cantidad aleatoria (0.001 a 10 unidades)
        amount = round(random.uniform(0.001, 10.0), 6)
        
        # Calcular valor en USD
        usd_value = amount * current_price
        
        return {
            'sender': sender,
            'receiver': receiver,
            'amount': amount,
            'crypto_type': crypto_type,
            'usd_value': round(usd_value, 2),
            'price_at_transaction': round(current_price, 2),
            'timestamp': time.time(),
            'datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def generate_market_data(self, days: int = 30) -> List[Dict[str, Any]]:
        """Genera datos de mercado para un período específico"""
        market_data = []
        start_time = time.time() - (days * 24 * 60 * 60)
        
        # Generar datos cada 5 minutos
        interval = 5 * 60  # 5 minutos en segundos
        current_time = start_time
        
        while current_time < time.time():
            # Actualizar precios
            self.update_prices()
            
            # Generar datos de mercado
            for crypto in self.crypto_types:
                market_data.append({
                    'timestamp': current_time,
                    'datetime': datetime.fromtimestamp(current_time).strftime('%Y-%m-%d %H:%M:%S'),
                    'crypto_type': crypto,
                    'price': round(self.current_prices[crypto], 2),
                    'volume_24h': round(random.uniform(1000000, 100000000), 2),
                    'market_cap': round(self.current_prices[crypto] * random.uniform(1000000, 50000000), 2),
                    'change_24h': round(random.uniform(-20, 20), 2)
                })
            
            current_time += interval
        
        return market_data
    
    def generate_investment_portfolio(self, wallet_address: str) -> Dict[str, Any]:
        """Genera un portafolio de inversión para una dirección"""
        portfolio = {
            'wallet_address': wallet_address,
            'total_value_usd': 0,
            'holdings': {},
            'performance': {
                'total_return': 0,
                'daily_return': 0,
                'weekly_return': 0,
                'monthly_return': 0
            }
        }
        
        # Generar holdings aleatorios
        for crypto in random.sample(self.crypto_types, random.randint(3, 8)):
            amount = round(random.uniform(0.1, 100.0), 6)
            current_price = self.current_prices[crypto]
            value_usd = amount * current_price
            
            portfolio['holdings'][crypto] = {
                'amount': amount,
                'current_price': round(current_price, 2),
                'value_usd': round(value_usd, 2),
                'allocation_percent': 0  # Se calculará después
            }
            
            portfolio['total_value_usd'] += value_usd
        
        # Calcular porcentajes de asignación
        for crypto in portfolio['holdings']:
            value = portfolio['holdings'][crypto]['value_usd']
            portfolio['holdings'][crypto]['allocation_percent'] = round(
                (value / portfolio['total_value_usd']) * 100, 2
            )
        
        # Generar rendimientos aleatorios
        portfolio['performance']['total_return'] = round(random.uniform(-50, 200), 2)
        portfolio['performance']['daily_return'] = round(random.uniform(-10, 10), 2)
        portfolio['performance']['weekly_return'] = round(random.uniform(-30, 30), 2)
        portfolio['performance']['monthly_return'] = round(random.uniform(-60, 60), 2)
        
        return portfolio

"""
Generador de datos masivos para el sistema de blockchain
"""

import csv
import json
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any
import os
import random
from blockchain_core import Blockchain, Transaction
from crypto_simulator import CryptoSimulator


class DataGenerator:
    """Generador de datos masivos para el sistema de blockchain"""
    
    def __init__(self):
        self.blockchain = Blockchain(difficulty=2)  # Dificultad menor para generar más bloques
        self.crypto_simulator = CryptoSimulator()
        self.output_dir = "data_output"
        self._create_output_directory()
    
    def _create_output_directory(self):
        """Crea el directorio de salida si no existe"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def generate_transactions(self, count: int = 80000) -> List[Dict[str, Any]]:
        """Genera un número específico de transacciones"""
        print(f"Generando {count} transacciones...")
        
        transactions = []
        batch_size = 1000  # Procesar en lotes para mejor rendimiento
        
        for i in range(0, count, batch_size):
            current_batch = min(batch_size, count - i)
            
            # Generar transacciones del lote
            for j in range(current_batch):
                transaction_data = self.crypto_simulator.generate_transaction()
                
                # Crear transacción en la blockchain
                transaction = Transaction(
                    sender=transaction_data['sender'],
                    receiver=transaction_data['receiver'],
                    amount=transaction_data['amount'],
                    crypto_type=transaction_data['crypto_type']
                )
                
                self.blockchain.add_transaction(transaction)
                
                # Añadir datos adicionales para el CSV
                transaction_data.update({
                    'transaction_id': transaction.transaction_id,
                    'block_index': len(self.blockchain.chain),
                    'status': 'pending'
                })
                
                transactions.append(transaction_data)
            
            # Minar bloque cada 1000 transacciones
            if (i + current_batch) % 1000 == 0:
                mining_address = random.choice(self.crypto_simulator.wallet_addresses)
                self.blockchain.mine_pending_transactions(mining_address)
                print(f"Procesadas {i + current_batch} transacciones...")
        
        # Minar transacciones restantes
        if self.blockchain.pending_transactions:
            mining_address = random.choice(self.crypto_simulator.wallet_addresses)
            self.blockchain.mine_pending_transactions(mining_address)
        
        print(f"Generación completada. Total de bloques: {len(self.blockchain.chain)}")
        return transactions
    
    def generate_market_data(self, days: int = 30) -> List[Dict[str, Any]]:
        """Genera datos de mercado históricos"""
        print(f"Generando datos de mercado para {days} días...")
        return self.crypto_simulator.generate_market_data(days)
    
    def generate_portfolio_data(self, count: int = 1000) -> List[Dict[str, Any]]:
        """Genera datos de portafolios de inversión"""
        print(f"Generando {count} portafolios de inversión...")
        
        portfolios = []
        for i in range(count):
            wallet_address = random.choice(self.crypto_simulator.wallet_addresses)
            portfolio = self.crypto_simulator.generate_investment_portfolio(wallet_address)
            portfolios.append(portfolio)
        
        return portfolios
    
    def generate_blockchain_data(self) -> List[Dict[str, Any]]:
        """Genera datos completos de la blockchain"""
        print("Generando datos de blockchain...")
        return self.blockchain.get_chain_data()
    
    def export_to_csv(self, data: List[Dict[str, Any]], filename: str):
        """Exporta datos a archivo CSV"""
        if not data:
            print(f"No hay datos para exportar a {filename}")
            return
        
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = data[0].keys()
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for row in data:
                writer.writerow(row)
        
        print(f"Datos exportados a {filepath} ({len(data)} registros)")
    
    def generate_all_data(self):
        """Genera todos los datos del sistema"""
        print("=== INICIANDO GENERACIÓN DE DATOS MASIVOS ===")
        start_time = time.time()
        
        # 1. Generar transacciones (80,000+)
        transactions = self.generate_transactions(80000)
        self.export_to_csv(transactions, "transactions.csv")
        
        # 2. Generar datos de mercado (30 días)
        market_data = self.generate_market_data(30)
        self.export_to_csv(market_data, "market_data.csv")
        
        # 3. Generar portafolios de inversión
        portfolios = self.generate_portfolio_data(1000)
        self.export_to_csv(portfolios, "portfolios.csv")
        
        # 4. Generar datos de blockchain
        blockchain_data = self.generate_blockchain_data()
        self.export_to_csv(blockchain_data, "blockchain_data.csv")
        
        # 5. Generar resumen de estadísticas
        self.generate_statistics_summary()
        
        end_time = time.time()
        print(f"=== GENERACIÓN COMPLETADA EN {end_time - start_time:.2f} SEGUNDOS ===")
        
        # Mostrar estadísticas finales
        self.print_final_statistics()
    
    def generate_statistics_summary(self):
        """Genera un resumen de estadísticas del sistema"""
        stats = {
            'generation_timestamp': datetime.now().isoformat(),
            'total_transactions': len(self.blockchain.chain) * 1000,  # Aproximado
            'total_blocks': len(self.blockchain.chain),
            'blockchain_valid': self.blockchain.is_chain_valid(),
            'crypto_types': len(self.crypto_simulator.crypto_types),
            'wallet_addresses': len(self.crypto_simulator.wallet_addresses),
            'total_market_data_points': len(self.crypto_simulator.generate_market_data(1)),
            'average_transactions_per_block': 1000,
            'mining_difficulty': self.blockchain.difficulty
        }
        
        # Exportar estadísticas
        stats_file = os.path.join(self.output_dir, "system_statistics.json")
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(stats, f, indent=2, ensure_ascii=False)
        
        print(f"Estadísticas del sistema exportadas a {stats_file}")
    
    def print_final_statistics(self):
        """Imprime estadísticas finales del sistema"""
        print("\n=== ESTADÍSTICAS FINALES ===")
        print(f"Total de bloques generados: {len(self.blockchain.chain)}")
        print(f"Total de transacciones: {self.blockchain.get_transaction_count()}")
        print(f"Blockchain válida: {self.blockchain.is_chain_valid()}")
        print(f"Tipos de criptomonedas: {len(self.crypto_simulator.crypto_types)}")
        print(f"Direcciones de wallet: {len(self.crypto_simulator.wallet_addresses)}")
        print(f"Archivos CSV generados en: {self.output_dir}/")
        print("Archivos generados:")
        print("  - transactions.csv (transacciones)")
        print("  - market_data.csv (datos de mercado)")
        print("  - portfolios.csv (portafolios de inversión)")
        print("  - blockchain_data.csv (datos de blockchain)")
        print("  - system_statistics.json (estadísticas del sistema)")


if __name__ == "__main__":
    # Ejecutar generador de datos
    generator = DataGenerator()
    generator.generate_all_data()

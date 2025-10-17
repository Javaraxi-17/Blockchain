"""
Núcleo del sistema de blockchain para transacciones de criptomonedas
"""

import hashlib
import json
import time
from datetime import datetime
from typing import List, Dict, Any
import random


class Transaction:
    """Clase para representar una transacción de criptomoneda"""
    
    def __init__(self, sender: str, receiver: str, amount: float, 
                 crypto_type: str, timestamp: float = None):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.crypto_type = crypto_type
        self.timestamp = timestamp or time.time()
        self.transaction_id = self._generate_id()
    
    def _generate_id(self) -> str:
        """Genera un ID único para la transacción"""
        data = f"{self.sender}{self.receiver}{self.amount}{self.crypto_type}{self.timestamp}"
        return hashlib.sha256(data.encode()).hexdigest()[:16]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte la transacción a diccionario"""
        return {
            'transaction_id': self.transaction_id,
            'sender': self.sender,
            'receiver': self.receiver,
            'amount': self.amount,
            'crypto_type': self.crypto_type,
            'timestamp': self.timestamp,
            'datetime': datetime.fromtimestamp(self.timestamp).strftime('%Y-%m-%d %H:%M:%S')
        }


class Block:
    """Clase para representar un bloque en la blockchain"""
    
    def __init__(self, index: int, transactions: List[Transaction], 
                 previous_hash: str, timestamp: float = None):
        self.index = index
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.timestamp = timestamp or time.time()
        self.nonce = 0
        self.hash = self._calculate_hash()
    
    def _calculate_hash(self) -> str:
        """Calcula el hash del bloque"""
        block_string = json.dumps({
            'index': self.index,
            'transactions': [tx.to_dict() for tx in self.transactions],
            'previous_hash': self.previous_hash,
            'timestamp': self.timestamp,
            'nonce': self.nonce
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, difficulty: int = 4):
        """Mina el bloque con proof of work"""
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self._calculate_hash()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el bloque a diccionario"""
        return {
            'index': self.index,
            'transactions': [tx.to_dict() for tx in self.transactions],
            'previous_hash': self.previous_hash,
            'timestamp': self.timestamp,
            'nonce': self.nonce,
            'hash': self.hash,
            'datetime': datetime.fromtimestamp(self.timestamp).strftime('%Y-%m-%d %H:%M:%S')
        }


class Blockchain:
    """Clase principal de la blockchain"""
    
    def __init__(self, difficulty: int = 4):
        self.chain: List[Block] = []
        self.difficulty = difficulty
        self.pending_transactions: List[Transaction] = []
        self.mining_reward = 10.0
        self._create_genesis_block()
    
    def _create_genesis_block(self):
        """Crea el bloque génesis"""
        genesis_transaction = Transaction(
            sender="Genesis",
            receiver="System",
            amount=0,
            crypto_type="BTC"
        )
        genesis_block = Block(0, [genesis_transaction], "0")
        self.chain.append(genesis_block)
    
    def add_transaction(self, transaction: Transaction):
        """Añade una transacción a la cola de pendientes"""
        self.pending_transactions.append(transaction)
    
    def mine_pending_transactions(self, mining_reward_address: str):
        """Mina las transacciones pendientes"""
        if not self.pending_transactions:
            return None
        
        # Añadir recompensa de minería
        reward_transaction = Transaction(
            sender="System",
            receiver=mining_reward_address,
            amount=self.mining_reward,
            crypto_type="BTC"
        )
        
        # Crear nuevo bloque
        block = Block(
            index=len(self.chain),
            transactions=self.pending_transactions + [reward_transaction],
            previous_hash=self.chain[-1].hash
        )
        
        # Minar el bloque
        block.mine_block(self.difficulty)
        
        # Añadir a la cadena
        self.chain.append(block)
        
        # Limpiar transacciones pendientes
        self.pending_transactions = []
        
        return block
    
    def get_balance(self, address: str) -> Dict[str, float]:
        """Calcula el balance de una dirección para cada criptomoneda"""
        balance = {}
        
        for block in self.chain:
            for transaction in block.transactions:
                # Restar del sender
                if transaction.sender != "System" and transaction.sender != "Genesis":
                    if transaction.crypto_type not in balance:
                        balance[transaction.crypto_type] = 0
                    balance[transaction.crypto_type] -= transaction.amount
                
                # Sumar al receiver
                if transaction.receiver != "System":
                    if transaction.crypto_type not in balance:
                        balance[transaction.crypto_type] = 0
                    balance[transaction.crypto_type] += transaction.amount
        
        return balance
    
    def is_chain_valid(self) -> bool:
        """Verifica si la cadena es válida"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Verificar hash del bloque actual
            if current_block.hash != current_block._calculate_hash():
                return False
            
            # Verificar conexión con bloque anterior
            if current_block.previous_hash != previous_block.hash:
                return False
        
        return True
    
    def get_chain_data(self) -> List[Dict[str, Any]]:
        """Obtiene todos los datos de la cadena para exportación"""
        return [block.to_dict() for block in self.chain]
    
    def get_transaction_count(self) -> int:
        """Obtiene el número total de transacciones"""
        total = 0
        for block in self.chain:
            total += len(block.transactions)
        return total

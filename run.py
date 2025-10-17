"""
Script principal para ejecutar el sistema de blockchain de criptomonedas
"""

import os
import sys
import time
from datetime import datetime

# Añadir el directorio blockchain al path
sys.path.append(os.path.join(os.path.dirname(__file__), 'blockchain'))

from blockchain.data_generator import DataGenerator
from blockchain.dashboard import BlockchainDashboard


def main():
    """Función principal del sistema"""
    print("=" * 60)
    print("SISTEMA DE BLOCKCHAIN PARA CRIPTOMONEDAS")
    print("=" * 60)
    print(f"Iniciado el: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    try:
        # Paso 1: Generar datos masivos
        print("PASO 1: Generando datos masivos...")
        print("-" * 40)
        
        generator = DataGenerator()
        generator.generate_all_data()
        
        print("\nDatos generados exitosamente!")
        print()
        
        # Paso 2: Crear dashboard con reportes
        print("PASO 2: Generando dashboard y reportes...")
        print("-" * 40)
        
        dashboard = BlockchainDashboard()
        dashboard.generate_all_reports()
        
        print("\nDashboard generado exitosamente!")
        print()
        
        # Paso 3: Mostrar resumen final
        print("RESUMEN FINAL")
        print("=" * 60)
        print("Sistema de blockchain implementado")
        print("Mas de 80,000 transacciones generadas")
        print("Datos exportados a archivos CSV")
        print("Dashboard con 3 reportes generados")
        print("Analisis de IA completado")
        print()
        print("Archivos generados en la carpeta 'data_output/':")
        print("   - transactions.csv - Transacciones de criptomonedas")
        print("   - market_data.csv - Datos de mercado historicos")
        print("   - portfolios.csv - Portafolios de inversion")
        print("   - blockchain_data.csv - Datos de la blockchain")
        print("   - system_statistics.json - Estadisticas del sistema")
        print("   - ai_insights.json - Insights generados por IA")
        print("   - reporte_1_transacciones.png - Analisis de transacciones")
        print("   - reporte_2_mercado.png - Analisis de mercado")
        print("   - reporte_3_inversiones.png - Analisis de inversiones")
        print()
        print("El sistema esta listo para uso!")
        
    except Exception as e:
        print(f"\nError durante la ejecucion: {e}")
        print("Por favor, verifica que todas las dependencias esten instaladas.")
        return 1
    
    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)

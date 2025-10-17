"""
Script para ejecutar solo el dashboard con los datos ya generados
"""

import os
import sys
from datetime import datetime

# Añadir el directorio blockchain al path
sys.path.append(os.path.join(os.path.dirname(__file__), 'blockchain'))

from blockchain.dashboard import BlockchainDashboard


def main():
    """Función principal para ejecutar el dashboard"""
    print("=" * 60)
    print("DASHBOARD DE BLOCKCHAIN PARA CRIPTOMONEDAS")
    print("=" * 60)
    print(f"Iniciado el: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    try:
        # Verificar que los datos existan
        data_dir = "data_output"
        required_files = [
            "transactions.csv",
            "market_data.csv", 
            "portfolios.csv",
            "blockchain_data.csv"
        ]
        
        missing_files = []
        for file in required_files:
            if not os.path.exists(os.path.join(data_dir, file)):
                missing_files.append(file)
        
        if missing_files:
            print(f"Error: Faltan los siguientes archivos de datos: {missing_files}")
            print("Por favor, ejecuta primero 'python run.py' para generar los datos.")
            return 1
        
        print("Archivos de datos encontrados. Iniciando dashboard...")
        print()
        
        # Crear dashboard
        dashboard = BlockchainDashboard()
        
        # Generar todos los reportes
        dashboard.generate_all_reports()
        
        print("\nDashboard generado exitosamente!")
        print()
        print("Archivos de reportes generados:")
        print("  - reporte_1_transacciones.png")
        print("  - reporte_2_mercado.png") 
        print("  - reporte_3_inversiones.png")
        print("  - ai_insights.json")
        
    except Exception as e:
        print(f"\nError durante la ejecucion: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)


# Sistema de Blockchain para Criptomonedas

## 🚀 Descripción

Este proyecto implementa un sistema completo de blockchain para simulación de inversiones en criptomonedas, incluyendo:

- **Blockchain personalizada** con proof-of-work
- **Simulador de mercado** de criptomonedas
- **Generador de datos masivos** (80,000+ registros)
- **Dashboard con reportes** usando análisis de IA
- **Exportación a CSV** de todos los datos

## 📊 Características

### Modelo de Información
- Simulador de inversión en criptomonedas
- 15 tipos de criptomonedas diferentes (BTC, ETH, ADA, etc.)
- 1,000 direcciones de wallet simuladas
- Transacciones con volatilidad realista

### Blockchain
- Sistema de bloques con proof-of-work
- Validación de transacciones
- Cálculo de balances por dirección
- Verificación de integridad de la cadena

### Generación de Datos
- **80,000+ transacciones** generadas automáticamente
- Datos de mercado históricos (30 días)
- Portafolios de inversión simulados
- Estadísticas del sistema

### Dashboard con IA
- **Reporte 1**: Análisis de transacciones
- **Reporte 2**: Análisis de mercado
- **Reporte 3**: Análisis de inversiones
- Insights generados por IA
- Recomendaciones de inversión

## 🛠️ Instalación

1. **Clonar el repositorio**:
```bash
git clone <repository-url>
cd BlockChain
```

2. **Instalar dependencias**:
```bash
pip install -r requirements.txt
```

3. **Ejecutar el sistema**:
```bash
python run.py
```

## 📁 Estructura del Proyecto

```
BlockChain/
├── blockchain/
│   ├── __init__.py
│   ├── blockchain_core.py      # Núcleo de la blockchain
│   ├── crypto_simulator.py     # Simulador de criptomonedas
│   ├── data_generator.py       # Generador de datos masivos
│   └── dashboard.py            # Dashboard con reportes
├── data_output/                # Archivos CSV y reportes generados
├── run.py                      # Script principal
├── requirements.txt            # Dependencias
└── README.md                   # Este archivo
```

## 🚀 Uso

### Ejecución Completa
```bash
python run.py
```

Este comando:
1. Genera 80,000+ transacciones
2. Crea datos de mercado históricos
3. Genera portafolios de inversión
4. Exporta todo a archivos CSV
5. Crea dashboard con 3 reportes
6. Genera insights de IA

### Archivos Generados

En la carpeta `data_output/` encontrarás:

- **transactions.csv**: Todas las transacciones generadas
- **market_data.csv**: Datos de mercado históricos
- **portfolios.csv**: Portafolios de inversión
- **blockchain_data.csv**: Datos de la blockchain
- **system_statistics.json**: Estadísticas del sistema
- **ai_insights.json**: Insights generados por IA
- **reporte_1_transacciones.png**: Análisis de transacciones
- **reporte_2_mercado.png**: Análisis de mercado
- **reporte_3_inversiones.png**: Análisis de inversiones

## 📊 Reportes del Dashboard

### Reporte 1: Análisis de Transacciones
- Volumen por criptomoneda
- Distribución de tamaños de transacciones
- Actividad por hora del día
- Top 10 wallets más activos

### Reporte 2: Análisis de Mercado
- Evolución de precios
- Volatilidad por criptomoneda
- Capitalización de mercado
- Matriz de correlación

### Reporte 3: Análisis de Inversiones
- Distribución de portafolios
- Rendimiento por criptomoneda
- Análisis riesgo-rendimiento
- Recomendaciones de IA

## 🤖 Análisis de IA

El sistema incluye análisis de IA que proporciona:

- **Análisis de volatilidad** de criptomonedas
- **Patrones de transacciones** por hora y día
- **Tendencias de mercado** con RSI
- **Evaluación de riesgo** con VaR
- **Recomendaciones de inversión** basadas en Sharpe ratio

## 🔧 Configuración

### Personalizar Generación de Datos
Edita `blockchain/data_generator.py`:
```python
# Cambiar número de transacciones
transactions = self.generate_transactions(100000)  # 100,000 transacciones

# Cambiar período de datos de mercado
market_data = self.generate_market_data(60)  # 60 días
```

### Personalizar Criptomonedas
Edita `blockchain/crypto_simulator.py`:
```python
self.crypto_types = [
    "BTC", "ETH", "ADA", "DOT", "LINK",
    # Añadir más criptomonedas aquí
]
```

## 📈 Ejemplo de Uso

```python
from blockchain.data_generator import DataGenerator
from blockchain.dashboard import BlockchainDashboard

# Generar datos
generator = DataGenerator()
generator.generate_all_data()

# Crear dashboard
dashboard = BlockchainDashboard()
dashboard.generate_all_reports()
```

## 🎯 Características Técnicas

- **Blockchain**: Proof-of-work con dificultad ajustable
- **Criptomonedas**: 15 tipos con volatilidad realista
- **Transacciones**: 80,000+ registros generados
- **Análisis**: 3 reportes con visualizaciones
- **IA**: Insights y recomendaciones automáticas
- **Exportación**: CSV para análisis externo

## 📝 Notas

- El sistema genera datos simulados para propósitos educativos
- Los precios y volatilidades son aproximaciones realistas
- El análisis de IA utiliza algoritmos estadísticos básicos
- Todos los datos se exportan en formato CSV estándar

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

---

**Desarrollado con ❤️ para el análisis de blockchain y criptomonedas**

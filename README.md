# Función de Utilidad - Estrategia Climática

Implementación de la función de utilidad para simulación de estrategias climáticas descentralizadas basada en Equilibrio de Nash.

## 🧮 Ecuaciones

### Función de Utilidad
```
U_i(s_i, s_-i) = α[B_i + B_-i] - β[C_i + C_-i] - γ[R_i]
```

### Función de Beneficio
```
B_i = (1 - E_i/E_max) + Coop_i
```
Donde: B_i = δ(1 - E_i/E_max) + θ·Coop_i con δ=1, θ=1

### Función de Costo
```
C_i = 1 - T_i/T_max
```
Donde: C_i = λ(1 - T_i/T_max) con λ=1

**Donde:**
- `E_i`: Emisiones de la ciudad i
- `R_i`: Índice de riesgo climático
- `T_i`: Preparación tecnológica (tech readiness)
- `Coop_i`: Indicador de cooperación (1 = coopera, 0 = no coopera)
- `α, β, γ`: Pesos normalizados (= 1.0)

## 📁 Estructura del Proyecto

```
├── climate_utility.py      # Clase con funciones de utilidad
├── utility_function.py     # Ejemplo de uso
└── README.md              # Documentación
```

## 🚀 Uso

### Instalación
```bash
# No requiere dependencias externas, solo Python 3.x
python3 --version
```

### Ejemplo Básico

```python
from climate_utility import ClimateUtilityFunction

# Definir ciudades (datos de Tabla 4)
ciudad1 = {'E': 0.9, 'R': 0.6, 'T': 0.8, 'Coop': 1}
ciudad2 = {'E': 0.7, 'R': 0.4, 'T': 0.6, 'Coop': 1}

# Valores máximos para normalización
E_max = 0.9
T_max = 0.8

# Crear función de utilidad
U = ClimateUtilityFunction()

# Calcular utilidad
utilidad = U.utility(ciudad1, ciudad2, E_max, T_max)
print(f"Utilidad: {utilidad:.4f}")
```

### Ejecutar Ejemplo Completo

```bash
python3 utility_function.py
```

**Salida esperada:**
```
============================================================
UTILIDAD: Ciudad 1 vs Ciudad 2
============================================================
                     Coopera              No Coopera          
------------------------------------------------------------
Beneficio B₁                     1.0000               0.0000
Beneficio B₂                     1.2222               1.2222
Costo C₁                         0.0000               0.0000
Costo C₂                         0.2500               0.2500
Riesgo R₁                        0.6000               0.6000
Riesgo R₂                        0.4000               0.4000
------------------------------------------------------------
UTILIDAD TOTAL                   0.9722              -0.0278
Ganancia Cooperar                                     1.0000
============================================================
```

## 📊 Datos de Ejemplo (Tabla 4)

| Ciudad | E_i | R_i | T_i |
|--------|-----|-----|-----|
| 1      | 0.9 | 0.6 | 0.8 |
| 2      | 0.7 | 0.4 | 0.6 |
| 3      | 0.4 | 0.8 | 0.3 |

## 🔍 Métodos Principales

### `ClimateUtilityFunction`

- **`benefit(E, E_max, coopera)`**: Calcula el beneficio
- **`cost(T, T_max)`**: Calcula el costo de implementación
- **`utility(city, others, E_max, T_max)`**: Calcula la utilidad total

## 📈 Interpretación de Resultados

- **Utilidad positiva**: La estrategia es beneficiosa
- **Utilidad negativa**: La estrategia no es óptima
- **Cooperación > No Cooperación**: Cooperar aumenta la utilidad en 1.0000 unidades

## 🎯 Equilibrio de Nash

Una estrategia alcanza el Equilibrio de Nash cuando ninguna ciudad puede mejorar su utilidad cambiando unilateralmente su estrategia.

**Condición:**
```
U_i(s_i*, s_-i*) ≥ U_i(s_i, s_-i*)  ∀s_i ∈ Σ_i
```

## 📝 Notas

- Los pesos α, β, γ están normalizados a 1.0 para simplificar
- E_max y T_max se usan para normalizar valores entre ciudades
- El modelo asume que todas las variables están en el rango [0, 1]

## 📚 Referencias

Basado en el documento "Decentralized Climate Strategy Simulation" - Algorithm 1: Nash Equilibrium in Smart City Climate Strategy.

---

**Autor**: Proyecto de Teoría de Juegos  
**Fecha**: Enero 2026

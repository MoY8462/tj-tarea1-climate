class ClimateUtilityFunction:
    """Función de utilidad para estrategias climáticas"""
    
    def __init__(self):
        # Pesos normalizados (todos = 1.0)
        self.alpha = 1.0
        self.beta = 1.0
        self.gamma = 1.0
    
    def benefit(self, E, E_max, coopera):
        """B = (1 - E/E_max) + coopera"""
        return (1 - E / E_max) + coopera
    
    def cost(self, T, T_max):
        """C = 1 - T/T_max"""
        return 1 - T / T_max
    
    def utility(self, city, others, E_max, T_max):
        """U = αB_i(s_i, s_-i) - βC_i(s_i, s_-i) - γ[R_i]"""
        B_i = self.benefit(city['E'], E_max, city['Coop'])
        B_otros = self.benefit(others['E'], E_max, others['Coop'])
        
        C_i = self.cost(city['T'], T_max)
        C_otros = self.cost(others['T'], T_max)
        
        beneficio = self.alpha * (B_i + B_otros)
        costo = self.beta * (C_i + C_otros)
        riesgo = self.gamma * city['R']  # Solo R_i según ecuación (2)
        
        return beneficio - costo - riesgo

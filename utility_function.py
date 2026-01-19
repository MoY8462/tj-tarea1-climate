from climate_utility import ClimateUtilityFunction


if __name__ == "__main__":
    # Datos de la Tabla 4
    ciudad1 = {'E': 0.9, 'R': 0.6, 'T': 0.8, 'Coop': 1}
    ciudad2 = {'E': 0.7, 'R': 0.4, 'T': 0.6, 'Coop': 1}
    
    E_max = 0.9
    T_max = 0.8
    
    # Crear función de utilidad
    U = ClimateUtilityFunction()
    
    # Calcular utilidad con y sin cooperación
    u_coop = U.utility(ciudad1, ciudad2, E_max, T_max)
    
    ciudad1_sin_coop = ciudad1.copy()
    ciudad1_sin_coop['Coop'] = 0
    u_sin_coop = U.utility(ciudad1_sin_coop, ciudad2, E_max, T_max)
    
    # Calcular componentes
    B1_coop = U.benefit(ciudad1['E'], E_max, 1)
    B1_sin = U.benefit(ciudad1['E'], E_max, 0)
    B2 = U.benefit(ciudad2['E'], E_max, ciudad2['Coop'])
    
    C1 = U.cost(ciudad1['T'], T_max)
    C2 = U.cost(ciudad2['T'], T_max)
    
    # Mostrar resultados
    print("\n" + "="*60)
    print("UTILIDAD: Ciudad 1 vs Ciudad 2")
    print("="*60)
    print(f"{'':20} {'Coopera':<20} {'No Coopera':<20}")
    print("-"*60)
    print(f"{'Beneficio B₁':<20} {B1_coop:>18.4f} {B1_sin:>20.4f}")
    print(f"{'Beneficio B₂':<20} {B2:>18.4f} {B2:>20.4f}")
    print(f"{'Costo C₁':<20} {C1:>18.4f} {C1:>20.4f}")
    print(f"{'Costo C₂':<20} {C2:>18.4f} {C2:>20.4f}")
    print(f"{'Riesgo R₁':<20} {ciudad1['R']:>18.4f} {ciudad1['R']:>20.4f}")
    print(f"{'Riesgo R₂':<20} {ciudad2['R']:>18.4f} {ciudad2['R']:>20.4f}")
    print("-"*60)
    print(f"{'UTILIDAD TOTAL':<20} {u_coop:>18.4f} {u_sin_coop:>20.4f}")
    print(f"{'Ganancia Cooperar':<20} {'':<18} {u_coop - u_sin_coop:>20.4f}")
    print("="*60 + "\n")

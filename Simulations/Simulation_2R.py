import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# ---------- BIMBOLOS  ----------
th1, th2 = sp.symbols('th1 th2', real=True)
L1_sym, L2_sym = sp.symbols('L1 L2', positive=True)

def Rz(theta):
    c, s = sp.cos(theta), sp.sin(theta)
    return sp.Matrix([[c, -s, 0, 0],
                      [s,  c, 0, 0],
                      [0,  0, 1, 0],
                      [0,  0, 0, 1]])

def Tx(L):
    return sp.Matrix([[1, 0, 0, L],
                      [0, 1, 0, 0],
                      [0, 0, 1, 0],
                      [0, 0, 0, 1]])

# Matrizes e Posições
# 1. Calcula a matriz de transformação do primeiro elo (da base até o "cotovelo")
# Rz(th1) rotaciona o sistema no ângulo da junta 1
# Tx(L1_sym) translada o sistema ao longo do braço de comprimento L1
A01 = Rz(th1) * Tx(L1_sym)         

# 2. Calcula a transformação acumulada da base até a "mão" (efetuador)
# Multiplicamos a matriz anterior (A01) pela transformação do segundo elo.
# Isso "empilha" as transformações: Rotaciona th2 e translada L2 a partir de onde o primeiro elo parou.
A02 = A01 * Rz(th2) * Tx(L2_sym)  

# 3. Extrai as coordenadas cartesianas (X, Y) do ponto final
# A matriz A02 é 4x4. A quarta coluna (índice 3) contém a translação [x, y, z, 1].
# [:2, 3] pega apenas as duas primeiras linhas (x e y) dessa quarta coluna.
p2 = A02[:2, 3] # Posição final (x, y)

# Parâmetros Reais -  Braço do bixo
L1_val = 0.08
L2_val = 0.04

# Funções numéricas
calc_p1 = sp.lambdify((th1, L1_sym), A01[:2, 3], "numpy")
calc_p2 = sp.lambdify((th1, th2, L1_sym, L2_sym), p2, "numpy")

# ---------- Funções de Cinemática ----------

def direta(th1_deg, th2_deg):
    t1, t2 = np.deg2rad(th1_deg), np.deg2rad(th2_deg)

    j1 = np.array(calc_p1(t1, L1_val), dtype=float).flatten()
    j2 = np.array(calc_p2(t1, t2, L1_val, L2_val), dtype=float).flatten()

    return (0, j1[0], j2[0]), (0, j1[1], j2[1])

def inversa(x, y):
    dist_sq = x**2 + y**2
    dist = np.sqrt(dist_sq)
    if dist > (L1_val + L2_val) or dist < abs(L1_val - L2_val):
        return None
    cos_th2 = (dist_sq - L1_val**2 - L2_val**2) / (2 * L1_val * L2_val)
    cos_th2 = np.clip(cos_th2, -1, 1)
    th2_rad = np.arccos(cos_th2)
    th1_rad = np.atan2(y, x) - np.atan2(L2_val * np.sin(th2_rad), L1_val + L2_val * cos_th2)
    return np.rad2deg(th1_rad), np.rad2deg(th2_rad)

# ---------- Nova Função: Espaço de Trabalho ----------

def plotar_workspace():
    # 1. Gerar nuvem de pontos (Amostragem)
    n = 100
    t1_range = np.linspace(0, 2*np.pi, n)
    t2_range = np.linspace(-np.pi, np.pi, n)
    T1, T2 = np.meshgrid(t1_range, t2_range)
    
    # Calculando X e Y para toda a malha usando a função do SymPy
    X_cloud = calc_p2(T1, T2, L1_val, L2_val)[0]
    Y_cloud = calc_p2(T1, T2, L1_val, L2_val)[1]

    plt.figure(figsize=(7, 7))
    # Plot da nuvem de pontos
    plt.scatter(X_cloud, Y_cloud, s=1, color='cyan', alpha=0.3, label="Pontos Alcançáveis")
    
    # 2. Fronteiras Teóricas (Círculos)
    theta_circle = np.linspace(0, 2*np.pi, 200)
    r_max = L1_val + L2_val
    r_min = abs(L1_val - L2_val)
    
    plt.plot(r_max * np.cos(theta_circle), r_max * np.sin(theta_circle), 'r--', label=f"R_max ({r_max}m)")
    if r_min > 0:
        plt.plot(r_min * np.cos(theta_circle), r_min * np.sin(theta_circle), 'k--', label=f"R_min ({r_min}m)")

    plt.gca().set_aspect('equal')
    plt.title("Área de Trabalho do Robô 2R")
    plt.xlabel("X (m)"); plt.ylabel("Y (m)")
    plt.legend()
    plt.grid(True, linestyle=":")
    plt.show()

def plotar_robo(xs, ys, t1, t2):
    plt.figure(figsize=(6, 6))
    plt.plot([xs[0], xs[1]], [ys[0], ys[1]], 'bo-', lw=5, label='Elo 1')
    plt.plot([xs[1], xs[2]], [ys[1], ys[2]], 'o-', color='orange', lw=5, label='Elo 2')
    lim = L1_val + L2_val + 0.1
    plt.xlim(-lim, lim); plt.ylim(-lim, lim)
    plt.gca().set_aspect('equal')
    plt.grid(True, linestyle=':')
    plt.title(f"θ1={t1:.1f}°, θ2={t2:.1f}°")
    plt.show()

# ---------- Menu Principal ----------

def menu():
    print("\n" + "="*35)
    print("      MENU CINEMÁTICA ROBÔ 2R")
    print("="*35)
    print("[1] Cinemática Direta (Ângulos -> X, Y)")
    print("[2] Cinemática Inversa (X, Y -> Ângulos)")
    print("[3] Mostrar Área de Trabalho (Workspace)")
    print("[S] Sair")
    
    opcao = input("\nEscolha: ").lower()

    if opcao == '1':
        a1, a2 = float(input("θ1 (graus): ")), float(input("θ2 (graus): "))
        xs, ys = direta(a1, a2)
        print(f"\nPosição Final: X={xs[2]:.3f}, Y={ys[2]:.3f}")
        plotar_robo(xs, ys, a1, a2)
    elif opcao == '2':
        px, py = float(input("Alvo X: ")), float(input("Alvo Y: "))
        res = inversa(px, py)
        if res:
            th1, th2 = res
            print(f"\nSolução: θ1={th1:.2f}°, θ2={th2:.2f}°")
            xs, ys = direta(th1, th2)
            plotar_robo(xs, ys, th1, th2)
        else:
            print("\n[!] Ponto inacessível!")
    elif opcao == '3':
        plotar_workspace()
    elif opcao == 's':
        return False
    return True

if __name__ == "__main__":
    while menu(): pass
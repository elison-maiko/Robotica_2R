import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# ---------- SÍMBOLOS ----------
th1, th2, th3 = sp.symbols('th1 th2 th3', real=True)
L1_sym, L2_sym, L3_sym = sp.symbols('L1 L2 L3', positive=True)

# ---------- MATRIZES ----------
def Rz(theta):
    c, s = sp.cos(theta), sp.sin(theta)
    return sp.Matrix([
        [c, -s, 0, 0],
        [s,  c, 0, 0],
        [0,  0, 1, 0],
        [0,  0, 0, 1]
    ])

def Tx(L):
    return sp.Matrix([
        [1, 0, 0, L],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])

# ---------- TRANSFORMAÇÕES ----------
A01 = Rz(th1) * Tx(L1_sym)
A02 = A01 * Rz(th2) * Tx(L2_sym)
A03 = A02 * Rz(th3) * Tx(L3_sym)

# ---------- POSIÇÕES ----------
p1 = A01[:2, 3]
p2 = A02[:2, 3]
p3 = A03[:2, 3]  # efetuador

# ---------- PARÂMETROS REAIS ----------
L1_val = 0.8
L2_val = 0.4
L3_val = 0.2

# ---------- FUNÇÕES NUMÉRICAS ----------
calc_p1 = sp.lambdify((th1, L1_sym), p1, "numpy")
calc_p2 = sp.lambdify((th1, th2, L1_sym, L2_sym), p2, "numpy")
calc_p3 = sp.lambdify((th1, th2, th3, L1_sym, L2_sym, L3_sym), p3, "numpy")

# ---------- CINEMÁTICA DIRETA ----------
def direta(th1_deg, th2_deg, th3_deg):
    t1, t2, t3 = np.deg2rad([th1_deg, th2_deg, th3_deg])

    j1 = np.array(calc_p1(t1, L1_val), dtype=float).flatten()
    j2 = np.array(calc_p2(t1, t2, L1_val, L2_val), dtype=float).flatten()
    j3 = np.array(calc_p3(t1, t2, t3, L1_val, L2_val, L3_val), dtype=float).flatten()

    return (0, j1[0], j2[0], j3[0]), (0, j1[1], j2[1], j3[1])

# ---------- WORKSPACE ----------
def plotar_workspace():
    n = 150

    t1 = np.linspace(0, 2*np.pi, n)
    t2 = np.linspace(-np.pi, np.pi, n)
    t3_values = np.linspace(-np.pi, np.pi, 8)

    X, Y = [], []

    for t3 in t3_values:
        for a in t1:
            for b in t2:
                p = calc_p3(a, b, t3, L1_val, L2_val, L3_val)
                p = np.array(p, dtype=float).flatten()
                X.append(p[0])
                Y.append(p[1])

    plt.figure(figsize=(7,7))
    plt.scatter(X, Y, s=1, alpha=0.3, label="Pontos alcançáveis")

    # ---------- LIMITES ----------
    theta = np.linspace(0, 2*np.pi, 200)

    r_max = L1_val + L2_val + L3_val
    r_min = max(0, abs(L1_val - L2_val - L3_val))

    # círculo externo
    plt.plot(r_max*np.cos(theta), r_max*np.sin(theta),
             'r--', label=f"R_max ({r_max:.2f})")

    # círculo interno
    if r_min > 0:
        plt.plot(r_min*np.cos(theta), r_min*np.sin(theta),
                 'k--', label=f"R_min ({r_min:.2f})")

    plt.gca().set_aspect('equal')
    plt.title("Espaço de trabalho do robô 3R")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.grid(True, linestyle=':')
    plt.show()

# ---------- PLOT ROBÔ ----------
def plotar_robo(xs, ys, t1, t2, t3):
    plt.figure(figsize=(6, 6))

    plt.plot([xs[0], xs[1]], [ys[0], ys[1]], 'bo-', lw=5, label='Elo 1')
    plt.plot([xs[1], xs[2]], [ys[1], ys[2]], 'o-', color='orange', lw=5, label='Elo 2')
    plt.plot([xs[2], xs[3]], [ys[2], ys[3]], 'go-', lw=5, label='Elo 3')

    lim = L1_val + L2_val + L3_val + 0.1
    plt.xlim(-lim, lim)
    plt.ylim(-lim, lim)

    plt.gca().set_aspect('equal')
    plt.grid(True, linestyle=':')

    plt.title(f"θ1={t1:.1f}°, θ2={t2:.1f}°, θ3={t3:.1f}°")
    plt.legend()
    plt.show()

# ---------- MENU ----------
def menu():
    print("\n" + "="*35)
    print("      MENU CINEMÁTICA ROBÔ 3R")
    print("="*35)
    print("[1] Cinemática Direta")
    print("[2] Workspace")
    print("[S] Sair")

    op = input("\nEscolha: ").lower()

    if op == '1':
        a1 = float(input("θ1: "))
        a2 = float(input("θ2: "))
        a3 = float(input("θ3: "))

        xs, ys = direta(a1, a2, a3)

        print(f"\nPosição final: X={xs[3]:.3f}, Y={ys[3]:.3f}")
        plotar_robo(xs, ys, a1, a2, a3)

    elif op == '2':
        plotar_workspace()

    elif op == 's':
        return False

    return True

# ---------- LOOP ----------
if __name__ == "__main__":
    while menu():
        pass
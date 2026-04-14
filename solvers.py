"""
solvers.py
Implementación de métodos iterativos para sistemas lineales:
- Gauss-Seidel
- SOR (Successive Over-Relaxation)
- Gradiente Conjugado (CG)

Resuelve:
1) Ejemplo introductorio 3x3 (solución exacta x=1, y=2, z=3)
2) Caso real: aleta de enfriamiento con 5 nodos
"""

import numpy as np

# ------------------------------------------------------------
# 1. MÉTODO DE GAUSS-SEIDEL
# ------------------------------------------------------------
def gauss_seidel(A, b, x0=None, tol=1e-8, max_iter=500):
    """
    Resuelve Ax = b mediante Gauss-Seidel.
    Devuelve: (solución, número de iteraciones, historial de errores)
    """
    n = len(b)
    x = x0.copy() if x0 is not None else np.zeros(n)
    errores = []
    for it in range(max_iter):
        x_new = x.copy()
        for i in range(n):
            s1 = np.dot(A[i, :i], x_new[:i])
            s2 = np.dot(A[i, i+1:], x[i+1:])
            x_new[i] = (b[i] - s1 - s2) / A[i, i]
        err = np.linalg.norm(x_new - x, np.inf)
        errores.append(err)
        x = x_new
        if err < tol:
            return x, it+1, errores
    return x, max_iter, errores

# ------------------------------------------------------------
# 2. MÉTODO SOR
# ------------------------------------------------------------
def sor(A, b, omega, x0=None, tol=1e-8, max_iter=500):
    """
    SOR con factor de relajación omega.
    """
    n = len(b)
    x = x0.copy() if x0 is not None else np.zeros(n)
    errores = []
    for it in range(max_iter):
        x_new = x.copy()
        for i in range(n):
            s1 = np.dot(A[i, :i], x_new[:i])
            s2 = np.dot(A[i, i+1:], x[i+1:])
            gs = (b[i] - s1 - s2) / A[i, i]
            x_new[i] = (1 - omega) * x[i] + omega * gs
        err = np.linalg.norm(x_new - x, np.inf)
        errores.append(err)
        x = x_new
        if err < tol:
            return x, it+1, errores
    return x, max_iter, errores

# ------------------------------------------------------------
# 3. GRADIENTE CONJUGADO (solo para matrices SPD)
# ------------------------------------------------------------
def conjugate_gradient(A, b, x0=None, tol=1e-8, max_iter=None):
    """
    Gradiente Conjugado para matrices simétricas definidas positivas.
    """
    n = len(b)
    if max_iter is None:
        max_iter = n
    x = x0.copy() if x0 is not None else np.zeros(n)
    r = b - A @ x
    p = r.copy()
    rsold = r @ r
    errores = []
    for it in range(max_iter):
        Ap = A @ p
        alpha = rsold / (p @ Ap)
        x = x + alpha * p
        r = r - alpha * Ap
        rsnew = r @ r
        err = np.sqrt(rsnew)
        errores.append(err)
        if err < tol:
            return x, it+1, errores
        beta = rsnew / rsold
        p = r + beta * p
        rsold = rsnew
    return x, max_iter, errores

# ------------------------------------------------------------
# FUNCIÓN PARA IMPRIMIR RESULTADOS
# ------------------------------------------------------------
def print_result(method_name, solution, iterations, errors, exact_solution=None):
    print(f"\n{'='*60}")
    print(f"Método: {method_name}")
    print(f"Iteraciones: {iterations}")
    print(f"Solución aproximada:")
    for i, val in enumerate(solution):
        print(f"  x{i+1} = {val:.10f}")
    if exact_solution is not None:
        err_max = np.max(np.abs(solution - exact_solution))
        print(f"Error máximo respecto a solución exacta: {err_max:.2e}")
    print(f"Último error (cambio entre iteraciones): {errors[-1]:.2e}")
    print(f"Norma del residuo final: {np.linalg.norm(solution - exact_solution) if exact_solution is not None else 'N/A'}")
    print('='*60)

# ------------------------------------------------------------
# EJEMPLO INTRODUCTORIO (3x3)
# ------------------------------------------------------------
def ejemplo_3x3():
    print("\n" + "█"*70)
    print("  EJEMPLO INTRODUCTORIO: Sistema 3x3 (solución exacta: x=1, y=2, z=3)")
    print("█"*70)

    A = np.array([[4, -1, 0],
                  [-1, 4, -1],
                  [0, -1, 4]], dtype=float)
    b = np.array([2, 4, 10], dtype=float)
    exact = np.array([1, 2, 3])

    # Gauss-Seidel
    sol_gs, it_gs, err_gs = gauss_seidel(A, b)
    print_result("Gauss-Seidel", sol_gs, it_gs, err_gs, exact)

    # SOR con ω = 1.2
    sol_sor, it_sor, err_sor = sor(A, b, omega=1.2)
    print_result("SOR (ω=1.2)", sol_sor, it_sor, err_sor, exact)

    # Gradiente Conjugado
    sol_cg, it_cg, err_cg = conjugate_gradient(A, b)
    print_result("Gradiente Conjugado", sol_cg, it_cg, err_cg, exact)

# ------------------------------------------------------------
# CASO REAL: ALETA DE ENFRIAMIENTO (5 nodos)
# ------------------------------------------------------------
def caso_real_5x5():
    print("\n" + "█"*70)
    print("  CASO REAL: Distribución de temperatura en aleta (5 nodos)")
    print("  Solución exacta: T1=86.66666667, T2=73.33333333, T3=60.0, T4=46.66666667, T5=33.33333333")
    print("█"*70)

    A = np.array([[2, -1, 0, 0, 0],
                  [-1, 2, -1, 0, 0],
                  [0, -1, 2, -1, 0],
                  [0, 0, -1, 2, -1],
                  [0, 0, 0, -1, 2]], dtype=float)
    b = np.array([100, 0, 0, 0, 20], dtype=float)
    exact = np.array([86.66666667, 73.33333333, 60.0, 46.66666667, 33.33333333])

    # Gauss-Seidel
    sol_gs, it_gs, err_gs = gauss_seidel(A, b, tol=1e-8)
    print_result("Gauss-Seidel", sol_gs, it_gs, err_gs, exact)

    # SOR con ω = 1.5 (valor razonable para sistemas tridiagonales)
    sol_sor, it_sor, err_sor = sor(A, b, omega=1.5)
    print_result("SOR (ω=1.5)", sol_sor, it_sor, err_sor, exact)

    # Gradiente Conjugado
    sol_cg, it_cg, err_cg = conjugate_gradient(A, b)
    print_result("Gradiente Conjugado", sol_cg, it_cg, err_cg, exact)

# ------------------------------------------------------------
# MAIN
# ------------------------------------------------------------
if __name__ == "__main__":
    ejemplo_3x3()
    caso_real_5x5()
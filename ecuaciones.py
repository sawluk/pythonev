from sympy import symbols, Eq, solve

x = symbols('x')

ecuacion = Eq(3*x - 7, 11)

solucion = solve(ecuacion)
print("Solución:", solucion)

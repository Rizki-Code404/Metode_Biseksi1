def f(x):
    return x ** 3 - x - 2

def bisection(a, b, tol=1e-6, max_iter=100):
    if f(a) * f(b) >= 0:
        print("Syarat f(a)*f(b)<0 tidak terpenuhi")
        return None
    
    for i in range(max_iter):
        c = (a + b) / 2
        fc = f(c)
        print(f"Iterasi {i + 1}: a={a}, b={b}, c={c}, f(c)={fc}")

        if fc == 0 or abs(b - a) < tol:
            return c
        
        if f(a) * fc < 0:
            b = c
        else:
            a = c
    return (a + b) / 2
    
akar = bisection(1, 2)
print("\nAkar persamaan adalah:", akar)

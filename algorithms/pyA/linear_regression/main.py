

"""
Linear regression what is it? 

Jej zadaniem jest przewidywanie wartości zmiennej na podstawie jednej lub wielu cech

Model próbuje znaleźć prostą która mozliwie dobrze przechodzi przez zbiór danych. 
Prostą określa się równaniem liniowym: y = a * x + b, gdzie a to współczynnik kierunkowy, a b to wyraz wolny.

y_hat = a*x + b
gdzie
y_hat - przewidywana wartość zmiennej zależnej
a - współczynnik kierunkowy (nachylenie prostej)
b - wyraz wolny (punkt przecięcia z osią y)
x - wartość zmiennej niezależnej, cecha

Co przewiduje regresja liniowa? → wartość liczbową.
Co oznaczają w i b? → parametry modelu.
Co oznacza ŷ? → przewidywanie modelu.
Po co jest MSE? → mierzy błąd modelu.
Na czym polega trening? → na znalezieniu takich parametrów, żeby loss był możliwie mały.

"""

from drawC import plot_data

def linear_regression(x, y):
    """
    Funkcja implementująca regresję liniową.

    :param x: Lista lub tablica wartości zmiennej niezależnej.
    :param y: Lista lub tablica wartości zmiennej zależnej.
    :return: Współczynnik kierunkowy (a) i wyraz wolny (b).
    """
    n = len(x)
    if n != len(y):
        raise ValueError("Długości list x i y muszą być takie same.")

    # Obliczanie średnich
    mean_x = sum(x) / n
    mean_y = sum(y) / n

    # Obliczanie współczynnika kierunkowego (a)
    numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
    denominator = sum((x[i] - mean_x) ** 2 for i in range(n))
    
    if denominator == 0:
        raise ValueError("Nie można obliczyć współczynnika kierunkowego, ponieważ wszystkie wartości x są takie same.")

    a = numerator / denominator

    # Obliczanie wyrazu wolnego (b)
    b = mean_y - a * mean_x

    return a, b
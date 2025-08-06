import math

class calculadora ():
    def somar (a,b):
        return a + b

    def subtrair (a,b):
        return a - b
    
    def multiplicar (a,b):
        return a * b
    
    def dividir (a,b):
        return a / b
    
class calculadora_trigonometrica ():
    def seno(x):
        return math.sin(x)
    
    def coseo(x):
        return math.cos(x)
    
    def tangente(x):
        return math.tan(x)

class calculadora_exponencial ():


    def log(x):
        return math.log(x)
    
    def log10(x):
        return math.log10(x)
    
    def log2(x):
        return math.log2(x)
    
    def rais_quadrada(x):
        return math.sqrt(x)

class calculadora_basic ():
    def truncate(x):
        return math.trunc(x)
    
    def fatorial(x):
        return math.factorial(x)

class calculadora_constantes():
    def constante():
        Pi = math.pi
        EULER = math.e
        doispi = math.tau
        infinito = math.inf
        NAN = math.nan

class calculadora_verificacao():
    def ver_finito(x):
        return math.isfinite(x)
    
    def ver_nan(x):
        return math.isnan(x)

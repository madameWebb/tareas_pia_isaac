# Exercicio 1 (2 puntos)
# O algoritmo de Euclides consiste en dividir o número maior polo menor e
# substituír os dous números polo divisor (o menor dos primeiros) e o resto da
# división. Este proceso repítese ata que o resto sexa cero. O último divisor será o
# MCD.
# Basease na seguinte propiedade: mcd(a, b)=mcd(a-b,b). Así, si se vai sustraindo
# o número menor do número maior, cada vez os pares de números que quedan se
# van facendo máis pequenos hata que un dos números é 0, e mcd(a,0)=a.
# Crea unha función en Python chamada maximo_comun_divisor que permita
# calcular o máximo común divisor (MCD) de dous números enteiros positivos
# utilizando o algoritmo de Euclides.
# • Introduce type hints e obtén un pantallazo comprobando que o código
# valida correctamente
# • Crea test en pytest e fai as seguintes comprobacións (en test separados)
# – mcd(48,36) = 12
# – mcd(20,15) = 5
# – mcd(100,33) = 1

def maximo_comun_divisor(a: int, b: int) -> int | None:
    if a < 0 or b <0:
        return None
    else:    
        if a % b != 0:
            c: int = a % b
            return maximo_comun_divisor(b, c)
        elif a % b == 0:
            return b

if __name__ == "__main__":
    print(f"MCD(48,36) = {maximo_comun_divisor(48, 36)}")
    print(f"MCD(20,15) = {maximo_comun_divisor(20, 15)}")
    print(f"MCD(100,33) = {maximo_comun_divisor(100, 33)}")
    print(f"MCD(100,-33) = {maximo_comun_divisor(100, -33)}")
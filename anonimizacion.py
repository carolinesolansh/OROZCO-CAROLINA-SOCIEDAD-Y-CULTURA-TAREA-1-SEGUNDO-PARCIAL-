"""Actividad Autónoma 5 - Anonimización de datos (todos los datos son ficticios)."""
import hashlib
import hmac
import secrets
from collections import Counter

# 1. Datos originales: nombre, correo, edad, ciudad, compra
datos = [
    ("Ana Pérez",   "ana@correo.com",   22, "Quito",     "Libros"),
    ("Luis Mora",   "luis@correo.com",  27, "Ambato",    "Ropa"),
    ("Carla Ruiz",  "carla@correo.com", 24, "Guayaquil", "Tecnología"),
    ("José Vera",   "jose@correo.com",  29, "Manta",     "Libros"),
    ("María León",  "maria@correo.com", 34, "Cuenca",    "Tecnología"),
    ("Pedro Cruz",  "pedro@correo.com", 38, "Loja",      "Ropa"),
    ("Sofía Paz",   "sofia@correo.com", 31, "Guayaquil", "Libros"),
    ("Diego Ortiz", "diego@correo.com", 36, "Manta",     "Tecnología"),
]

CLAVE = secrets.token_bytes(32)  # clave secreta: no se publica


def seudonimo(correo):
    """Seudonimización: cambia el correo por un código (HMAC-SHA256)."""
    return hmac.new(CLAVE, correo.encode(), hashlib.sha256).hexdigest()[:8]


def rango_edad(edad):
    """Generalización: la edad exacta pasa a un rango de 10 años."""
    inicio = edad // 10 * 10
    return f"{inicio}-{inicio + 9}"


def region(ciudad):
    """Generalización: la ciudad pasa a una región."""
    return "Costa" if ciudad in ("Guayaquil", "Manta") else "Sierra"


# 2. Supresión del nombre y correo + seudonimización + generalización
anonimos = [(seudonimo(correo), rango_edad(edad), region(ciudad), compra)
            for _, correo, edad, ciudad, compra in datos]

print(f"{'ID':<10}{'Edad':<8}{'Región':<8}Compra")
for fila in anonimos:
    print(f"{fila[0]:<10}{fila[1]:<8}{fila[2]:<8}{fila[3]}")

# 3. k-anonimato: tamaño del grupo más pequeño con la misma edad y región
grupos = Counter((edad, reg) for _, edad, reg, _ in anonimos)
print(f"\nk-anonimato: k = {min(grupos.values())}")

# 4. Privacidad diferencial: se publica un conteo con ruido de Laplace
EPSILON = 1.0  # menor epsilon = más ruido = más privacidad
azar = secrets.SystemRandom()
real = sum(1 for fila in anonimos if fila[3] == "Tecnología")
ruido = azar.expovariate(EPSILON) - azar.expovariate(EPSILON)
# El valor real se muestra solo como evidencia académica
print(f"Compras de Tecnología -> real: {real} | publicado: {real + ruido:.2f}")

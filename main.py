# Paso 1: peso facturable
def calc_peso_volumetrico(largo, ancho, alto):
    return (largo * ancho * alto) / 5000


def calc_peso_facturable(peso_real, peso_volumetrico):
    if peso_real > peso_volumetrico:
        return peso_real
    if peso_volumetrico >= peso_real:
        return peso_volumetrico


# Paso 2: costo base segun servicio
costos_base = {
    "estandar": 500,
    "express": 1200,
    "mismo_dia": 2500,
    "retiro_en_sucursal": 350
}


# Paso 3: recargo por peso
def recargo_por_peso(peso):
    if peso <= 1:
        return 0
    if peso > 1 and peso <= 5:
        return (peso - 1) * 200
    if peso > 5:
        return 800 + (peso - 5) * 350


# Paso 4: multiplicador por destino
multiplicadores = {
    "caba": 1,
    "gba": 1.3,
    "interior": 1.8,
    "patagonia": 2.2
}


class Envio:
    def __init__(self, servicio, destino, peso_real, largo, ancho, alto):
        self.servicio = servicio
        self.destino = destino
        self.peso_real = peso_real
        self.largo = largo
        self.ancho = ancho
        self.alto = alto

    def costo_envio(self):
        peso_volumetrico = calc_peso_volumetrico(
            self.largo, self.ancho, self.alto)
        peso_facturable = calc_peso_facturable(
            self.peso_real, peso_volumetrico)
        costo_base = costos_base[self.servicio]
        recargo = recargo_por_peso(peso_facturable)
        multiplicador = multiplicadores[self.destino]
        return (costo_base + recargo) * multiplicador


def main():
    # Caso 1: libro liviano, estandar, a CABA -> $500
    caso1 = Envio("estandar", "caba", 0.5, 20, 15, 5)
    print("Caso 1 (esperado $500):", caso1.costo_envio())

    # Caso 2: caja voluminosa, express, al interior -> $16.200
    caso2 = Envio("express", "interior", 3, 50, 50, 50)
    print("Caso 2 (esperado $16.200):", caso2.costo_envio())


if __name__ == "__main__":
    main()

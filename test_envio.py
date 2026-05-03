def test_caso_1():
    from main import Envio
    envio = Envio("estandar", "caba", 0.5, 20, 15, 5)
    assert envio.costo_envio() == 500


def test_caso_2():
    from main import Envio
    envio = Envio("express", "interior", 3, 50, 50, 50)
    assert envio.costo_envio() == 16200

import unittest

# Función simple que simula lógica de negocio (ej. calcular descuento)
def calcular_precio_final(precio, descuento):
    if descuento < 0 or descuento > 100:
        raise ValueError("El descuento debe estar entre 0 y 100")
    return precio - (precio * (descuento / 100))

# Pruebas unitarias automatizadas (QA)
class TestCalculadora(unittest.TestCase):
    def test_descuento_valido(self):
        self.assertEqual(calcular_precio_final(100, 20), 80)

    def test_sin_descuento(self):
        self.assertEqual(calcular_precio_final(50, 0), 50)

    def test_descuento_invalido(self):
        with self.assertRaises(ValueError):
            calcular_precio_final(100, 150)

if __name__ == '__main__':
    unittest.main()

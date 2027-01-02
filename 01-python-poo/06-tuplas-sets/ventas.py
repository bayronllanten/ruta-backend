ventas = [
    ("Chocolate", "dulces", 2),
    ("Bebida", "bebidas", 1),
    ("Chicle", "dulces", 5),
    ("Chocolate", "dulces", 1),
]
categorias = set()
total = 0
unidades = {}
for producto, categoria, cantidad in ventas:
    if producto not in unidades:
        unidades[producto] = cantidad
    else:
        unidades[producto] += cantidad
    print(f'{producto} | {categoria} | {cantidad}')
    categorias.add(categoria)
    total += cantidad

print(categorias)
print(total)
print(unidades)

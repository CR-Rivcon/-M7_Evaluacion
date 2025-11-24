# -*- coding: utf-8 -*-
"""
Script para poblar la base de datos con datos de prueba
Ejecutar con: python manage.py shell < poblar_datos.py
"""

from app_productos.models import Categoria, Etiqueta, Producto, DetalleProducto

print("Iniciando poblacion de datos...")

# Limpiar datos existentes (opcional)
print("Limpiando datos anteriores...")
DetalleProducto.objects.all().delete()
Producto.objects.all().delete()
Etiqueta.objects.all().delete()
Categoria.objects.all().delete()

# Crear categorias
print("Creando categorias...")
categorias = [
    Categoria.objects.create(nombre="Electrónica", descripcion="Dispositivos electrónicos y tecnología"),
    Categoria.objects.create(nombre="Ropa", descripcion="Prendas de vestir y accesorios"),
    Categoria.objects.create(nombre="Alimentos", descripcion="Productos alimenticios y bebidas"),
    Categoria.objects.create(nombre="Hogar", descripcion="Artículos para el hogar y decoración"),
    Categoria.objects.create(nombre="Deportes", descripcion="Equipamiento deportivo y fitness"),
]
print(f"   {len(categorias)} categorias creadas")

# Crear etiquetas
print("Creando etiquetas...")
etiquetas = [
    Etiqueta.objects.create(nombre="Nuevo"),
    Etiqueta.objects.create(nombre="Oferta"),
    Etiqueta.objects.create(nombre="Destacado"),
    Etiqueta.objects.create(nombre="Recomendado"),
    Etiqueta.objects.create(nombre="Agotándose"),
    Etiqueta.objects.create(nombre="Popular"),
]
print(f"   {len(etiquetas)} etiquetas creadas")

# Crear productos
print("Creando productos...")

productos_data = [
    # Electrónica
    {
        "nombre": "Laptop HP ProBook",
        "descripcion": "Laptop profesional con procesador Intel Core i5, 8GB RAM, 256GB SSD",
        "precio": 899.99,
        "categoria": categorias[0],
        "etiquetas": [etiquetas[0], etiquetas[3]],
        "detalles": {"peso": 1.8, "largo": 35.0, "ancho": 24.0, "alto": 2.0, "material": "Aluminio", "color": "Gris"}
    },
    {
        "nombre": "Mouse Logitech MX Master 3",
        "descripcion": "Mouse ergonómico inalámbrico con sensor de alta precisión",
        "precio": 99.99,
        "categoria": categorias[0],
        "etiquetas": [etiquetas[2], etiquetas[5]],
        "detalles": {"peso": 0.14, "largo": 12.5, "ancho": 8.4, "alto": 5.1, "material": "Plástico", "color": "Negro"}
    },
    {
        "nombre": "Teclado Mecánico RGB",
        "descripcion": "Teclado mecánico gaming con iluminación RGB personalizable",
        "precio": 129.99,
        "categoria": categorias[0],
        "etiquetas": [etiquetas[0], etiquetas[5]],
        "detalles": {"peso": 0.9, "largo": 44.0, "ancho": 13.0, "alto": 3.5, "material": "Aluminio", "color": "Negro"}
    },
    
    # Ropa
    {
        "nombre": "Camiseta Nike Dri-FIT",
        "descripcion": "Camiseta deportiva de secado rápido, ideal para entrenamientos",
        "precio": 29.99,
        "categoria": categorias[1],
        "etiquetas": [etiquetas[1], etiquetas[3]],
        "detalles": {"peso": 0.15, "material": "Poliéster", "color": "Azul"}
    },
    {
        "nombre": "Jeans Levi's 501",
        "descripcion": "Jeans clásicos de corte recto, 100% algodón",
        "precio": 79.99,
        "categoria": categorias[1],
        "etiquetas": [etiquetas[2], etiquetas[5]],
        "detalles": {"peso": 0.6, "material": "Algodón", "color": "Azul oscuro"}
    },
    
    # Alimentos
    {
        "nombre": "Café Orgánico Premium",
        "descripcion": "Café 100% arábica de origen único, tostado medio",
        "precio": 14.99,
        "categoria": categorias[2],
        "etiquetas": [etiquetas[0], etiquetas[3]],
        "detalles": {"peso": 0.5, "material": "Café en grano", "color": "Marrón"}
    },
    {
        "nombre": "Aceite de Oliva Extra Virgen",
        "descripcion": "Aceite de oliva prensado en frío, primera extracción",
        "precio": 24.99,
        "categoria": categorias[2],
        "etiquetas": [etiquetas[2], etiquetas[3]],
        "detalles": {"peso": 1.0, "largo": 8.0, "ancho": 8.0, "alto": 25.0, "material": "Vidrio", "color": "Verde"}
    },
    
    # Hogar
    {
        "nombre": "Lámpara LED Inteligente",
        "descripcion": "Lámpara con control por app, colores RGB ajustables",
        "precio": 39.99,
        "categoria": categorias[3],
        "etiquetas": [etiquetas[0], etiquetas[2]],
        "detalles": {"peso": 0.3, "largo": 12.0, "ancho": 12.0, "alto": 18.0, "material": "Plástico", "color": "Blanco"}
    },
    {
        "nombre": "Cojín Decorativo",
        "descripcion": "Cojín de algodón con relleno de plumas, diseño moderno",
        "precio": 19.99,
        "categoria": categorias[3],
        "etiquetas": [etiquetas[1], etiquetas[4]],
        "detalles": {"peso": 0.4, "largo": 45.0, "ancho": 45.0, "alto": 15.0, "material": "Algodón", "color": "Gris"}
    },
    
    # Deportes
    {
        "nombre": "Pelota de Fútbol Adidas",
        "descripcion": "Pelota oficial de fútbol, tamaño 5",
        "precio": 34.99,
        "categoria": categorias[4],
        "etiquetas": [etiquetas[3], etiquetas[5]],
        "detalles": {"peso": 0.42, "largo": 22.0, "ancho": 22.0, "alto": 22.0, "material": "Cuero sintético", "color": "Blanco/Negro"}
    },
    {
        "nombre": "Pesas Ajustables 20kg",
        "descripcion": "Set de pesas ajustables con discos intercambiables",
        "precio": 89.99,
        "categoria": categorias[4],
        "etiquetas": [etiquetas[0], etiquetas[2]],
        "detalles": {"peso": 20.0, "largo": 35.0, "ancho": 15.0, "alto": 15.0, "material": "Hierro", "color": "Negro"}
    },
]

for prod_data in productos_data:
    # Crear producto
    detalles_data = prod_data.pop("detalles", {})
    etiquetas_list = prod_data.pop("etiquetas", [])
    
    producto = Producto.objects.create(**prod_data)
    
    # Agregar etiquetas
    producto.etiquetas.set(etiquetas_list)
    
    # Crear detalles si existen
    if detalles_data:
        DetalleProducto.objects.create(producto=producto, **detalles_data)
    
    print(f"   {producto.nombre}")

print(f"\nPoblacion completada exitosamente!")
print(f"Resumen:")
print(f"   - Categorias: {Categoria.objects.count()}")
print(f"   - Etiquetas: {Etiqueta.objects.count()}")
print(f"   - Productos: {Producto.objects.count()}")
print(f"   - Detalles: {DetalleProducto.objects.count()}")
print(f"\nVisita http://localhost:8000/ para ver el sistema")

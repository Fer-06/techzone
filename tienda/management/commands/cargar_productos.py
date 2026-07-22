from django.core.management.base import BaseCommand
from tienda.models import Categoria, Producto

PRODUCTOS = {
    "xiaomi": {
        "slug": "xiaomi",
        "nombre": "Xiaomi 14 Pro",
        "precio": "S/ 3,499",
        "badge": "NUEVO LANZAMIENTO",
        "descripcion": "Smartphone flagship premium diseñado para ofrecer rendimiento extremo, fotografía profesional y una experiencia ultra fluida.",
        "imagen": "img/cel.png",
        "categoria": "Teléfono",
        "features": [
            "⚡ Snapdragon 8 Gen 3",
            "📸 Cámara Leica 50MP",
            "🔋 HyperCharge 120W",
            "🖥️ AMOLED LTPO 120Hz",
        ],
        "especificaciones": [
            "⚡ Procesador Snapdragon 8 Gen 3",
            "🧠 12GB RAM LPDDR5X",
            "💾 512GB almacenamiento UFS 4.0",
            "📸 Triple cámara Leica 50MP",
            "🎥 Grabación 8K Ultra HD",
            "🖥️ Pantalla AMOLED LTPO 120Hz",
            "🔋 Batería 5000mAh",
            "⚡ HyperCharge 120W",
        ],
    },
    "xiaomi-17-negro": {
        "slug": "xiaomi-17-negro",
        "nombre": "Xiaomi 17 Negro",
        "precio": "S/ 4,999",
        "badge": "NUEVO LANZAMIENTO",
        "descripcion": "Smartphone premium con diseño elegante, cámara avanzada y rendimiento de alto nivel para los usuarios más exigentes.",
        "imagen": "img/cel.png",
        "categoria": "Teléfono",
        "features": [
            "⚡ Procesador de última generación",
            "📸 Cámara triple de alto rendimiento",
            "🖥️ Pantalla AMOLED 120Hz",
            "🔋 Batería de larga duración",
        ],
        "especificaciones": [
            "⚡ Procesador Snapdragon Elite",
            "🧠 12GB RAM LPDDR5X",
            "💾 512GB almacenamiento UFS 4.1",
            "📸 Triple cámara 50MP",
            "🎥 Grabación 8K",
            "🖥️ Pantalla AMOLED 120Hz",
            "🔋 Batería 5000mAh",
            "⚡ Carga rápida 120W",
        ],
    },
    "xiaomi-15t-pro": {
        "slug": "xiaomi-15t-pro",
        "nombre": "Xiaomi 15T Pro",
        "precio": "S/ 4,199",
        "badge": "NUEVO",
        "descripcion": "Smartphone con pantalla AMOLED de 6.83 pulgadas, rendimiento potente y cámara avanzada para fotografía y video.",
        "imagen": "img/telefono8.jpg",
        "categoria": "Teléfono",
        "features": [
            "⚡ MediaTek Dimensity 9400+",
            "📸 Cámara avanzada",
            "🖥️ Pantalla de 144Hz",
            "🔋 Batería de 5500 mAh",
        ],
        "especificaciones": [
            "⚡ Procesador MediaTek Dimensity 9400+",
            "📸 Cámara de alta resolución",
            "🖥️ Pantalla AMOLED de 144Hz",
            "🔋 Batería de 5500 mAh",
            "📶 5G y WiFi 7",
            "💾 RAM de 12GB",
        ],
    },
    "redmi-note-15-pro": {
        "slug": "redmi-note-15-pro",
        "nombre": "Redmi Note 15 Pro",
        "precio": "S/ 2,199",
        "badge": "POPULAR",
        "descripcion": "Teléfono equilibrado con gran rendimiento, pantalla AMOLED y batería duradera para uso diario.",
        "imagen": "img/telefono2.jpg",
        "categoria": "Teléfono",
        "features": [
            "📱 Pantalla AMOLED 120Hz",
            "🔋 Batería de 6580 mAh",
            "📸 Sensor principal de 200 MP",
            "⚡ Procesador Dimensity 7400",
        ],
        "especificaciones": [
            "📱 Pantalla AMOLED 120Hz",
            "🔋 Batería de 6580 mAh",
            "📸 Sensor principal de 200 MP",
            "⚡ Procesador MediaTek Dimensity 7400-Ultra",
            "💾 8GB RAM",
        ],
    },
    "laptop": {
        "slug": "laptop",
        "nombre": "Laptop Gamer RTX 4060",
        "precio": "S/ 4,999",
        "badge": "GAMING PRO",
        "descripcion": "Potencia extrema para gaming competitivo, streaming y edición profesional.",
        "imagen": "img/laptop.png",
        "categoria": "Laptop",
        "features": [
            "🎮 RTX 4060 8GB",
            "⚡ Core i9",
            "🧠 16GB RAM",
            "💾 SSD NVMe 1TB",
        ],
        "especificaciones": [
            "🎮 NVIDIA RTX 4060 8GB",
            "⚡ Intel Core i9 14th Gen",
            "🧠 16GB RAM DDR5",
            "💾 SSD NVMe 1TB",
            "🖥️ Pantalla 15.6\" Full HD 144Hz",
            "❄️ Refrigeración avanzada",
        ],
    },
    "smartwatch": {
        "slug": "smartwatch",
        "nombre": "Smartwatch Pro",
        "precio": "S/ 599",
        "badge": "PREMIUM",
        "descripcion": "Reloj inteligente premium con monitoreo avanzado de salud y diseño futurista.",
        "imagen": "img/smartwacht.png",
        "categoria": "Smartwatch",
        "features": [
            "🖥️ Pantalla AMOLED HD",
            "❤️ Monitor cardíaco",
            "🏃 100 modos deportivos",
            "🔋 14 días de batería",
        ],
        "especificaciones": [
            "🖥️ Pantalla AMOLED HD",
            "❤️ Monitor cardíaco inteligente",
            "💤 Sensor de sueño avanzado",
            "🏃 Más de 100 modos deportivos",
            "🔋 Hasta 14 días de batería",
        ],
    },
    "audifonos": {
        "slug": "audifonos",
        "nombre": "Audífonos Bluetooth",
        "precio": "S/ 299",
        "badge": "HOT SALE",
        "descripcion": "Sonido envolvente premium con cancelación activa de ruido y máxima comodidad.",
        "imagen": "img/audifonos.png",
        "categoria": "Audio",
        "features": [
            "🎵 Audio HD Estéreo",
            "🔇 Cancelación de ruido",
            "🔋 30 horas de batería",
            "📶 Bluetooth 5.3",
        ],
        "especificaciones": [
            "🎵 Audio HD Estéreo",
            "🔇 Cancelación activa de ruido",
            "🔋 Hasta 30 horas de batería",
            "📶 Bluetooth 5.3",
            "🎤 Micrófono dual HD",
        ],
    },
    "spiderman-2": {
        "slug": "spiderman-2",
        "nombre": "Spider-Man 2",
        "precio": "S/ 249",
        "badge": "NOVEDAD",
        "descripcion": "Juego de acción y aventura con Peter Parker y Miles Morales en una nueva historia llena de acción.",
        "imagen": "img/videojuego2.jpg",
        "categoria": "Consola",
        "features": [
            "🎮 Acción en tercera persona",
            "🕷️ Dos Spider-Man",
            "🌆 Nueva York abierta",
            "🧠 Historia cinematográfica",
        ],
        "especificaciones": [
            "🎮 Juego exclusivo de nueva generación",
            "🕷️ Dos personajes jugables",
            "🌆 Mundo abierto",
            "🧠 Historia envolvente",
        ],
    },
    "nintendo-switch": {
        "slug": "nintendo-switch",
        "nombre": "Nintendo Switch",
        "precio": "S/ 1,399",
        "badge": "CLÁSICO",
        "descripcion": "Consola híbrida para jugar en casa o en movimiento con gran variedad de títulos.",
        "imagen": "img/consola1.jpg",
        "categoria": "Consola",
        "features": [
            "🎮 Modo portátil",
            "🏠 Modo TV",
            "🔋 Batería eficiente",
            "🎯 Juegos clásicos",
        ],
        "especificaciones": [
            "🎮 Modo portátil y dock",
            "🔋 Batería de larga duración",
            "📦 32GB de almacenamiento",
            "🧠 4GB RAM",
        ],
    },
    "playstation-5": {
        "slug": "playstation-5",
        "nombre": "PlayStation 5",
        "precio": "S/ 2,199",
        "badge": "TOP GAMING",
        "descripcion": "Consola de última generación con SSD ultrarrápido, gráficos de alto nivel y títulos exclusivos.",
        "imagen": "img/consola4.jpg",
        "categoria": "Consola",
        "features": [
            "⚡ SSD ultra rápido",
            "🎮 Juegos exclusivos",
            "📺 4K HDR",
            "🕹️ DualSense",
        ],
        "especificaciones": [
            "⚡ 1TB SSD",
            "🎮 DualSense haptics",
            "📺 Resolución 4K",
            "🧠 SSD ultrarrápido",
        ],
    },
}


class Command(BaseCommand):
    help = "Carga los productos y categorías a la base de datos"

    def handle(self, *args, **kwargs):
        # Crear categorías
        categorias_unicas = set()
        for producto in PRODUCTOS.values():
            categorias_unicas.add(producto["categoria"])

        for nombre_categoria in categorias_unicas:
            slug_categoria = nombre_categoria.lower().replace(" ", "-")
            categoria, created = Categoria.objects.get_or_create(
                nombre=nombre_categoria, defaults={"slug": slug_categoria}
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f"Categoría creada: {nombre_categoria}")
                )

        # Crear productos
        for key, datos_producto in PRODUCTOS.items():
            categoria = Categoria.objects.get(nombre=datos_producto["categoria"])
            producto, created = Producto.objects.update_or_create(
                slug=datos_producto["slug"],
                defaults={
                    "nombre": datos_producto["nombre"],
                    "precio": datos_producto["precio"],
                    "badge": datos_producto["badge"],
                    "descripcion": datos_producto["descripcion"],
                    "imagen": datos_producto["imagen"],
                    "categoria": categoria,
                    "features": datos_producto["features"],
                    "especificaciones": datos_producto["especificaciones"],
                },
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f"Producto creado: {producto.nombre}")
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f"Producto actualizado: {producto.nombre}")
                )

        self.stdout.write(self.style.SUCCESS("Datos cargados exitosamente!"))

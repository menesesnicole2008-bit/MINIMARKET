# Inventario y control de vencimiento de productos
mesactual = 12
añoactual = 2026

historial_productos = []

continuar = "si"
while continuar == "si":
    print("\n--- NUEVO REGISTRO ---")
    comida = input("¿Qué compraste el día de hoy?: ")
    opcion = int(input("Escribe 1 si tu producto tiene marca registrada y 2 si no: "))

    if opcion == 1:
        marca = input("Ingresa qué marca es: ").strip().capitalize()
        mesproducto = int(input("Por favor, ayúdame con el mes de vencimiento (1-12): "))
        añoproducto = int(input("Por favor, ayúdame con el año de vencimiento: "))

        if mesproducto < mesactual:
            anios = (añoproducto - añoactual) - 1
            meses = (mesproducto + 12) - mesactual
        else:
            anios = añoproducto - añoactual
            meses = mesproducto - mesactual

        print(f"Faltan {anios} años y {meses} meses para que caduque.")

        if marca == "Pronaca":
            print(f"La marca {marca}: Sus líneas marinadas, empanizadas o embutidos (Plumrose) tienen alto sodio, nitritos y aditivos; sin embargo, su cadena de frío estricta, buena disponibilidad de cortes frescos sin marinar, huevos limpios y arroz/granos de calidad uniforme.")
        elif marca == "Vita":
            print(f"La marca {marca}: Sus yogures saborizados, leches chocolatadas y postres tienen alto contenido de azúcar; sin embargo, lácteos frescos con pasteurización confiable, buena fuente de proteína y calcio.")
        elif marca == "Favorita":
            print(f"La marca {marca}: Varias de sus mezclas económicas usan aceite de palma refinado (alto en grasas saturadas); sin embargo, amplia variedad de aceites vegetales (girasol, soya, oliva).")
        elif marca == "Nestlé" or marca == "Nestle":
            print(f"La marca {marca}: Sus caldos en cubo, sopas de sobre y sazonadores contienen altísimo sodio, glutamato monosódico y grasas hidrogenadas; sus leches condensadas son pura azúcar; sin embargo, sus harinas simples y avena pura son ingredientes prácticos, económicos.")
        elif marca == "Kelloggs":
            print(f"La marca {marca}: Sus versiones instantáneas con sabores (manzana canela, fresa) y cereales de caja contienen mucha azúcar añadida y harinas refinadas.")
        elif marca == "Toscana":
            print(f"La marca {marca}: Las versiones blancas tienen poca fibra y alto índice glucémico si se comen solas o en porciones grandes; sin embargo, pastas elaboradas únicamente con sémola de trigo duro y agua, sin grasas, colesterol ni conservantes artificiales.")
        elif marca == "Real":
            print(f"La marca {marca}: Muchas presentaciones vienen en aceites vegetales refinados de baja calidad o con exceso de sodio; los grandes depredadores como el atún pueden acumular; sin embargo, excelente fuente de proteína limpia y Omega-3 que dura años.")
        elif marca == "Santalucia":
            print(f"La marca {marca}: Son harinas altamente refinadas (sin el salvado ni el germen del trigo); sin embargo, harinas finas y consistentes que funcionan muy bien para repostería, masas caseras y apanados controlados.")
        elif marca == "Supermaxi":
            print(f"La marca {marca}: Sus líneas de (aliños completos) o sazonadores preparados contienen sal como primer ingrediente; sin embargo, de Especieria, sus especias puras (comino, orégano, cúrcuma, ajo en polvo) permiten cocinar con mucho sabor sin añadir grasas ni calorías.")
        elif marca == "La original":
            print(f"La marca {marca}: En sus productos procesados de marca propia (galletas, salsas, enlatados) la calidad nutricional es igual de baja que en las marcas comerciales tradicionales.")
        else:
            print("La marca ingresada no se encuentra registrada.")

        historial_productos.append(f"{comida} ({marca}) - Vence en {anios} años y {meses} meses")

    elif opcion == 2:
        print("""
Escoge dentro de este grupo de alimentos cuál fruta/verdura acabas de comprar y escribe qué número es:
OPCIÓN 1: Aguacate (maduro), papaya (madura), durazno, ciruela, albaricoque, plátano maduro, tomate riñón, vainita, arveja fresca, choclo.
OPCIÓN 2: Guineo, manzana, pera, mandarina, mango, kiwi, melón, sandía, plátano verde, pimiento (rojo, verde, amarillo), pepino, berenjena, rábano.
OPCIÓN 3: Naranja, limón, toronja, lima, piña, granadilla, maracuyá, babaco, membrillo, cebolla paiteña (roja), cebolla perla (blanca), ajo, zanahoria, remolacha, jengibre, cúrcuma.
OPCIÓN 4: Coco seco, tamarindo, papa (chola, Gabriela, etc.), camote, melloco, oca, yuca, zapallo, calabaza.
""")
        sinvencimiento = int(input("Escoge dentro de este grupo de alimentos cuál fruta/verdura acabas de comprar OPCIÓN 1 - 2 - 3 - 4: "))

        if sinvencimiento == 1:
            tiempo = "3 a 4 días - Son los más delicados fuera de la nevera."
        elif sinvencimiento == 2:
            tiempo = "5 a 7 días (1 semana) - Separa el guineo, la manzana y el tomate del resto si no quieres que aceleren la maduración de los demás."
        elif sinvencimiento == 3:
            tiempo = "2 a 3 semanas - Nunca los guardes en fundas plásticas cerradas; la humedad acumulada produce moho rápido."
        elif sinvencimiento == 4:
            tiempo = "1 a 2 meses - Guárdalos en total oscuridad y lejos de las cebollas (las cebollas hacen que las papas broten antes de tiempo)."
        else:
            tiempo = "Opción incorrecta. Debes escoger entre 1 y 4."

        print(tiempo)
        if sinvencimiento in (1, 2, 3, 4):
            historial_productos.append(f"{comida} (Fresco) - Duración: {tiempo.split(' - ')[0]}")

    else:
        print("Opción incorrecta. Debes escoger 1 o 2.")

    
    continuar = input("\n¿Deseas registrar otro producto? (si / no): ").strip().lower()

print("\n=== RESUMEN DE TU INVENTARIO REGISTRADO ===")
for i, item in enumerate(historial_productos, start=1):
    print(f"{i}. {item}")

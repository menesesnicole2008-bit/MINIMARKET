# Inventario y control de vencimiento de productos

mesactual = 12
añoactual = 2026

comida = input("¿Qué compraste el día de hoy?: ")

opcion = int(input("Escribe 1 si tu producto tiene marca registrada y 2 si no: "))

if opcion == 1:

    marca = input("Ingresa qué marca es: ")

    mesproducto = int(input("Por favor, ingresa el mes de vencimiento (1-12): "))

    añoproducto = int(input("Por favor, ingresa el año de vencimiento: "))

    if mesproducto < mesactual:
        anios = (añoproducto - añoactual) - 1
        meses = (mesproducto + 12) - mesactual
    else:
        anios = añoproducto - añoactual
        meses = mesproducto - mesactual

    print("Faltan", anios, "años y", meses, "meses para que caduque")

    if marca == "Pronaca":
        print("La marca", marca, "Sus líneas marinadas, empanizadas o embutidos (Plumrose) tienen alto sodio, nitritos y aditivos. Sin embargo, tiene buena cadena de frío, cortes frescos, huevos limpios y arroz de calidad uniforme.")

    elif marca == "Vita":
        print("La marca", marca, "Sus yogures saborizados, leches chocolatadas y postres tienen alto contenido de azúcar. Sin embargo, ofrece lácteos frescos, proteína y calcio.")

    elif marca == "Favorita":
        print("La marca", marca, "Varias de sus mezclas económicas usan aceite de palma refinado, alto en grasas saturadas. Sin embargo, ofrece aceites vegetales como girasol, soya y oliva.")

    elif marca == "Nestlé":
        print("La marca", marca, "Sus caldos en cubo, sopas de sobre y sazonadores contienen alto sodio y aditivos. Sin embargo, sus harinas simples y avena pura son ingredientes prácticos y económicos.")

    elif marca == "Kelloggs":
        print("La marca", marca, "Sus versiones instantáneas con sabores y cereales de caja contienen mucha azúcar añadida y harinas refinadas.")

    elif marca == "Toscana":
        print("La marca", marca, "Las versiones blancas tienen poca fibra y alto índice glucémico. Sin embargo, sus pastas elaboradas únicamente con sémola de trigo duro y agua no contienen grasas ni colesterol.")

    elif marca == "Real":
        print("La marca", marca, "Muchas presentaciones vienen en aceites vegetales refinados o con exceso de sodio. Sin embargo, el atún es una excelente fuente de proteína y Omega-3.")

    elif marca == "Santalucia":
        print("La marca", marca, "Son harinas altamente refinadas. Sin embargo, sus harinas finas y consistentes funcionan muy bien para repostería, masas caseras y apanados.")

    elif marca == "Supermaxi":
        print("La marca", marca, "Sus aliños completos o sazonadores preparados contienen sal. Sin embargo, sus especias puras permiten cocinar con mucho sabor.")

    elif marca == "La original":
        print("La marca", marca, "Sus productos procesados de marca propia, como galletas, salsas y enlatados, pueden tener una calidad nutricional baja.")

    else:
        print("La marca ingresada no se encuentra registrada.")

elif opcion == 2:

    print("""
Escoge dentro de este grupo de alimentos cuál fruta o verdura acabas de comprar:

OPCIÓN 1:
Aguacate maduro, papaya madura, durazno, ciruela, albaricoque,
plátano maduro, tomate riñón, vainita, arveja fresca, choclo.

OPCIÓN 2:
Guineo, manzana, pera, mandarina, mango, kiwi, melón, sandía,
plátano verde, pimiento, pepino, berenjena, rábano.

OPCIÓN 3:
Naranja, limón, toronja, lima, piña, granadilla, maracuyá,
babaco, membrillo, cebolla paiteña, cebolla perla, ajo,
zanahoria, remolacha, jengibre, cúrcuma.

OPCIÓN 4:
Coco seco, tamarindo, papa, camote, melloco, oca,
yuca, zapallo, calabaza.
""")

    sinvencimiento = int(input(
        "Escoge el grupo de alimentos OPCIÓN 1 - 2 - 3 - 4: "
    ))

    if sinvencimiento == 1:
        print("3 a 4 días - Son los más delicados fuera de la nevera.")

    elif sinvencimiento == 2:
        print("5 a 7 días (1 semana) - Separa el guineo, la manzana y el tomate del resto para evitar que aceleren la maduración.")

    elif sinvencimiento == 3:
        print("2 a 3 semanas - Nunca los guardes en fundas plásticas cerradas; la humedad acumulada produce moho rápidamente.")

    elif sinvencimiento == 4:
        print("1 a 2 meses - Guárdalos en total oscuridad y lejos de las cebollas.")

    else:
        print("Opción incorrecta. Debes escoger entre 1 y 4.")

else:
    print("Opción incorrecta. Debes escoger 1 o 2.")

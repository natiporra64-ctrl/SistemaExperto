# -*- coding: utf-8 -*-
"""
Sistema Experto de Voleibol usando CLIPSPY
"""

import clips

def inicializar_sistema():
    env = clips.Environment()
    env.clear()
    
    reglas = [
        "(defrule reglaRotacion (zaguero)(atacar) => (assert(falta)))",
        "(defrule reglaToques (toques ?n) (test (> ?n 3)) => (assert(falta)))",
        "(defrule reglaRed (red) => (assert(falta)))",
        "(defrule reglaDoble (doble) (not (bloqueo)) => (assert(falta)))",
        "(defrule reglaInvasion (invasion) => (assert(falta)))"
    ]
    
    for regla in reglas:
        env.build(regla)
    
    print("✅ Reglas cargadas correctamente")
    return env

sistemaExperto = inicializar_sistema()

def evaluar_situacion(hechos):
    sistemaExperto.reset()
    
    print(f"\n🔍 Analizando: {hechos}")
    
    # Insertar hechos
    for hecho in hechos:
        sistemaExperto.assert_string(f"({hecho})")
    
    sistemaExperto.run()
    
    faltas = []
    hechos_normales = []
    
    for fact in sistemaExperto.facts():
        fact_str = str(fact)
        if "falta" in fact_str:
            faltas.append(fact_str)
        else:
            hechos_normales.append(fact_str)
    
    if faltas:
        print(f"\n🚨 {len(faltas)} FALTA(S) DETECTADA(S):")
        explicar_faltas(hechos)
        print("❌ RESULTADO: JUGADA NO VÁLIDA")
        return False
    else:
        print("\n✅ RESULTADO: JUGADA VÁLIDA")
        return True

def explicar_faltas(hechos):
    """Explica las faltas detectadas"""
    if "zaguero" in hechos and "atacar" in hechos:
        print("  • Zaguero no puede atacar")
    
    for hecho in hechos:
        if "toques" in hecho:
            num = int(''.join(filter(str.isdigit, hecho)))
            if num > 3:
                print(f"  • {num} toques exceden el máximo de 3")
        elif hecho == "red":
            print("  • Contacto con la red prohibido")
        elif hecho == "doble" and "bloqueo" not in hechos:
            print("  • Doble toque no permitido")
        elif hecho == "invasion":
            print("  • Invasión de campo contrario")

def mostrar_menu():
    print("\n" + "="*50)
    print("🏐 SISTEMA EXPERTO DE VOLEIBOL")
    print("="*50)
    print("1. Evaluar jugada personalizada")
    print("2. Ver reglas del sistema")
    print("3. Salir")
    print("-"*50)

def evaluar_personalizada():
    print("\n📋 EVALUAR JUGADA PERSONALIZADA")
    hechos = []
    
    # Posición
    print("\n1️⃣ Posición: 1.Delantero 2.Zaguero")
    pos = input("Selecciona (1-2): ")
    hechos.append("delantero" if pos == "1" else "zaguero")
    
    # Acción
    print("\n2️⃣ Acción: 1.Atacar 2.Defender 3.Bloquear")
    accion = input("Selecciona (1-3): ")
    if accion == "1": hechos.append("atacar")
    elif accion == "3": hechos.append("bloqueo")
    
    # Toques
    print("\n3️⃣ Número de toques (0-5):")
    try:
        toques = int(input("Toques: "))
        hechos.append(f"toques {toques}")
    except:
        hechos.append("toques 1")
    
    # Situaciones especiales
    print("\n4️⃣ Especiales: 1.Red 2.Doble 3.Invasión 4.Ninguna")
    esp = input("Selecciona (1-4): ")
    if esp == "1": hechos.append("red")
    elif esp == "2": hechos.append("doble")
    elif esp == "3": hechos.append("invasion")
    
    evaluar_situacion(hechos)

def ver_reglas():
    print("\n📖 REGLAS DEL SISTEMA")
    print("="*40)
    
    print("Reglas CLIPS cargadas:")
    for i, regla in enumerate(sistemaExperto.rules(), 1):
        print(f"  {i}. {regla}")
    
    print(f"\nExplicación:")
    reglas = [
        "reglaRotacion: Zaguero no puede atacar",
        "reglaToques: Máximo 3 toques por equipo",
        "reglaRed: No tocar la red",
        "reglaDoble: No doble toque (excepto tras bloqueo)",
        "reglaInvasion: No invadir campo contrario"
    ]
    
    for regla in reglas:
        print(f"  • {regla}")

def main():
    print("🏐 Iniciando Sistema Experto de Voleibol...")
    
    while True:
        try:
            mostrar_menu()
            opcion = input("Selecciona (1-3): ").strip()
            
            if opcion == "1":
                evaluar_personalizada()
            elif opcion == "2":
                ver_reglas()
            elif opcion == "3":
                print("\n👋 ¡Gracias por usar el Sistema Experto!")
                break
            else:
                print("❌ Opción no válida")
            
            if opcion in ["1", "2"]:
                input("\n✅ ENTER para continuar...")
                
        except KeyboardInterrupt:
            print("\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Script de demostración del convertidor FLAC a ALAC
Muestra cómo usar el convertidor con los archivos existentes
"""

import os
import sys
from pathlib import Path

# Agregar el directorio actual al path para importar el convertidor
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flac_to_alac_converter import FlacToAlacConverter

def demo_conversion():
    """Demostración del convertidor"""
    print("=" * 60)
    print("   DEMO - Convertidor FLAC a ALAC")
    print("=" * 60)
    print()
    
    # Crear instancia del convertidor
    converter = FlacToAlacConverter()
    
    # Verificar archivos FLAC disponibles
    flac_files = converter.get_flac_files()
    
    if not flac_files:
        print("❌ No se encontraron archivos FLAC en 'Archivos_Flac'")
        print()
        print("Para probar el convertidor:")
        print("1. Coloca algunos archivos .flac en la carpeta 'Archivos_Flac'")
        print("2. Ejecuta este script nuevamente")
        return
    
    print(f"✅ Encontrados {len(flac_files)} archivos FLAC:")
    for i, file in enumerate(flac_files, 1):
        size_mb = file.stat().st_size / (1024 * 1024)
        print(f"   {i:2d}. {file.name} ({size_mb:.1f} MB)")
    
    print()
    
    # Preguntar al usuario qué hacer
    print("Opciones:")
    print("1. Convertir todos los archivos")
    print("2. Convertir solo el primer archivo (demo)")
    print("3. Salir")
    print()
    
    try:
        choice = input("Selecciona una opción (1-3): ").strip()
        
        if choice == "1":
            print("\n🚀 Iniciando conversión de todos los archivos...")
            results = converter.convert_all_files()
            
        elif choice == "2":
            print(f"\n🚀 Convirtiendo archivo de demostración: {flac_files[0].name}")
            success = converter.convert_single_file(flac_files[0])
            
            if success:
                print("✅ Conversión de demostración completada exitosamente!")
                
                # Mostrar archivos de salida
                alac_files = list(converter.output_dir.glob("*.m4a"))
                if alac_files:
                    print(f"\n📁 Archivos ALAC generados en '{converter.output_dir}':")
                    for file in alac_files:
                        size_mb = file.stat().st_size / (1024 * 1024)
                        print(f"   • {file.name} ({size_mb:.1f} MB)")
            else:
                print("❌ Error en la conversión de demostración")
                
        elif choice == "3":
            print("👋 ¡Hasta luego!")
            return
            
        else:
            print("❌ Opción no válida")
            return
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Conversión cancelada por el usuario")
        return
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        return
    
    print("\n" + "=" * 60)
    print("   Demo completado")
    print("=" * 60)

if __name__ == "__main__":
    demo_conversion()
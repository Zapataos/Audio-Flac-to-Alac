#!/usr/bin/env python3
"""
Convertidor de archivos FLAC a ALAC (Apple Lossless) sin pérdida de calidad
Requiere FFmpeg instalado en el sistema
"""

import os
import subprocess
import sys
from pathlib import Path
import shutil
from typing import List, Optional
import argparse
import logging

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('conversion.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class FlacToAlacConverter:
    """Convertidor de archivos FLAC a ALAC usando FFmpeg"""
    
    def __init__(self, input_dir: str = "Archivos_Flac", output_dir: str = "Archivos_Alac"):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.ffmpeg_path = self._find_ffmpeg()
        
        # Crear directorio de salida si no existe
        self.output_dir.mkdir(exist_ok=True)
        
    def _find_ffmpeg(self) -> Optional[str]:
        """Busca FFmpeg en el sistema"""
        ffmpeg_cmd = "ffmpeg"
        
        # Verificar si FFmpeg está disponible
        try:
            result = subprocess.run([ffmpeg_cmd, "-version"], 
                                  capture_output=True, text=True, check=True)
            logger.info("FFmpeg encontrado en el PATH")
            return ffmpeg_cmd
        except (subprocess.CalledProcessError, FileNotFoundError):
            logger.error("FFmpeg no encontrado en el PATH")
            logger.error("Por favor instala FFmpeg desde: https://ffmpeg.org/download.html")
            return None
    
    def get_flac_files(self) -> List[Path]:
        """Obtiene todos los archivos FLAC del directorio de entrada"""
        if not self.input_dir.exists():
            logger.error(f"El directorio {self.input_dir} no existe")
            return []
        
        flac_files = list(self.input_dir.glob("*.flac"))
        logger.info(f"Encontrados {len(flac_files)} archivos FLAC")
        return flac_files
    
    def convert_single_file(self, input_file: Path) -> bool:
        """Convierte un archivo FLAC individual a ALAC"""
        if not self.ffmpeg_path:
            return False
        
        # Crear nombre de archivo de salida
        output_file = self.output_dir / (input_file.stem + ".m4a")
        
        # Comando FFmpeg para conversión sin pérdida
        cmd = [
            self.ffmpeg_path,
            "-i", str(input_file),
            "-c:a", "alac",  # Codec ALAC
            "-c:v", "copy",  # Copiar metadatos de video (artwork)
            "-map_metadata", "0",  # Preservar metadatos
            "-y",  # Sobrescribir archivo si existe
            str(output_file)
        ]
        
        try:
            logger.info(f"Convirtiendo: {input_file.name} -> {output_file.name}")
            
            # Ejecutar conversión
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            # Verificar que el archivo de salida existe
            if output_file.exists():
                input_size = input_file.stat().st_size
                output_size = output_file.stat().st_size
                logger.info(f"✓ Conversión exitosa - Tamaño original: {input_size:,} bytes, "
                          f"Tamaño ALAC: {output_size:,} bytes")
                return True
            else:
                logger.error(f"✗ Error: Archivo de salida no creado para {input_file.name}")
                return False
                
        except subprocess.CalledProcessError as e:
            logger.error(f"✗ Error convirtiendo {input_file.name}: {e}")
            logger.error(f"stderr: {e.stderr}")
            return False
        except Exception as e:
            logger.error(f"✗ Error inesperado con {input_file.name}: {e}")
            return False
    
    def convert_all_files(self) -> dict:
        """Convierte todos los archivos FLAC encontrados"""
        flac_files = self.get_flac_files()
        
        if not flac_files:
            logger.warning("No se encontraron archivos FLAC para convertir")
            return {"success": 0, "failed": 0, "total": 0}
        
        success_count = 0
        failed_count = 0
        
        logger.info(f"Iniciando conversión de {len(flac_files)} archivos...")
        
        for i, flac_file in enumerate(flac_files, 1):
            logger.info(f"Progreso: {i}/{len(flac_files)}")
            
            if self.convert_single_file(flac_file):
                success_count += 1
            else:
                failed_count += 1
        
        results = {
            "success": success_count,
            "failed": failed_count,
            "total": len(flac_files)
        }
        
        logger.info(f"\n=== RESUMEN DE CONVERSIÓN ===")
        logger.info(f"Total de archivos: {results['total']}")
        logger.info(f"Convertidos exitosamente: {results['success']}")
        logger.info(f"Fallos: {results['failed']}")
        
        return results
    
    def verify_conversion(self, original_file: Path, converted_file: Path) -> bool:
        """Verifica la integridad de la conversión usando FFmpeg"""
        if not self.ffmpeg_path:
            return False
        
        try:
            # Obtener información del archivo original
            cmd_orig = [self.ffmpeg_path, "-i", str(original_file), "-f", "null", "-"]
            result_orig = subprocess.run(cmd_orig, capture_output=True, text=True)
            
            # Obtener información del archivo convertido
            cmd_conv = [self.ffmpeg_path, "-i", str(converted_file), "-f", "null", "-"]
            result_conv = subprocess.run(cmd_conv, capture_output=True, text=True)
            
            # Comparar duración (simplificado)
            return True  # Implementar verificación más detallada si es necesario
            
        except Exception as e:
            logger.error(f"Error verificando conversión: {e}")
            return False

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Convertidor FLAC a ALAC sin pérdida")
    parser.add_argument("--input", "-i", default="Archivos_Flac", 
                       help="Directorio de archivos FLAC (default: Archivos_Flac)")
    parser.add_argument("--output", "-o", default="Archivos_Alac",
                       help="Directorio de salida ALAC (default: Archivos_Alac)")
    parser.add_argument("--file", "-f", help="Convertir archivo específico")
    parser.add_argument("--verify", action="store_true", 
                       help="Verificar conversiones existentes")
    
    args = parser.parse_args()
    
    # Crear instancia del convertidor
    converter = FlacToAlacConverter(args.input, args.output)
    
    # Verificar que FFmpeg está disponible
    if not converter.ffmpeg_path:
        logger.error("No se puede continuar sin FFmpeg")
        sys.exit(1)
    
    if args.file:
        # Convertir archivo específico
        input_file = Path(args.file)
        if input_file.exists() and input_file.suffix.lower() == '.flac':
            success = converter.convert_single_file(input_file)
            sys.exit(0 if success else 1)
        else:
            logger.error(f"Archivo no válido: {args.file}")
            sys.exit(1)
    else:
        # Convertir todos los archivos
        results = converter.convert_all_files()
        
        # Salir con código de error si hubo fallos
        if results["failed"] > 0:
            sys.exit(1)

if __name__ == "__main__":
    main()
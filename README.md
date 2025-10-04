# Convertidor FLAC a ALAC

Este proyecto permite convertir archivos de audio FLAC (Free Lossless Audio Codec) a ALAC (Apple Lossless Audio Codec) sin pérdida de calidad.

## 🎵 Características

- ✅ Conversión sin pérdida de calidad
- ✅ Preservación de metadatos (artista, álbum, año, etc.)
- ✅ Preservación de artwork/carátulas
- ✅ Conversión por lotes o archivos individuales
- ✅ Logging detallado del proceso
- ✅ Verificación de integridad
- ✅ Compatible con Windows

## 📋 Requisitos

### Software requerido:
1. **Python 3.7+** - [Descargar aquí](https://www.python.org/downloads/)
2. **FFmpeg** - [Descargar aquí](https://ffmpeg.org/download.html)

### Instalación de FFmpeg en Windows:

#### Opción 1: Descarga manual
1. Descarga FFmpeg desde [gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
2. Extrae el archivo a `C:\ffmpeg`
3. Agrega `C:\ffmpeg\bin` al PATH del sistema

#### Opción 2: Con winget
```cmd
winget install Gyan.FFmpeg
```

#### Opción 3: Con Chocolatey
```cmd
choco install ffmpeg
```

## 🚀 Instalación y Configuración

1. **Ejecutar el instalador automático:**
   ```cmd
   setup.bat
   ```
   
   Este script:
   - Verifica que Python y FFmpeg estén instalados
   - Crea un entorno virtual
   - Instala las dependencias necesarias

## 📁 Estructura de Carpetas

```
Convertor Flac to Alac/
├── Archivos_Flac/          # Coloca aquí tus archivos FLAC
├── Archivos_Alac/          # Los archivos ALAC se guardan aquí
├── flac_to_alac_converter.py
├── setup.bat
├── convert.bat
├── requirements.txt
└── README.md
```

## 🎯 Uso

### Conversión de todos los archivos
```cmd
# Usando el script batch (recomendado)
convert.bat

# O directamente con Python
python flac_to_alac_converter.py
```

### Conversión de un archivo específico
```cmd
python flac_to_alac_converter.py -f "ruta/al/archivo.flac"
```

### Opciones avanzadas
```cmd
# Especificar directorios personalizados
python flac_to_alac_converter.py --input "MiMusicaFLAC" --output "MiMusicaALAC"

# Ver todas las opciones
python flac_to_alac_converter.py --help
```

## 📊 Formatos y Calidad

### FLAC (Entrada)
- **Tipo:** Lossless (sin pérdida)
- **Compresión:** Variable (típicamente 50-70% del tamaño original)
- **Compatibilidad:** Windows, Linux, Android, algunos reproductores

### ALAC (Salida)
- **Tipo:** Lossless (sin pérdida)
- **Compresión:** Similar a FLAC
- **Compatibilidad:** iTunes, iPhone, iPad, Apple TV, QuickTime

### Garantía de calidad
- ✅ **Bit depth:** Preservado (16-bit, 24-bit, etc.)
- ✅ **Sample rate:** Preservado (44.1kHz, 96kHz, 192kHz, etc.)
- ✅ **Canales:** Preservados (mono, estéreo, surround)
- ✅ **Metadatos:** Completamente preservados
- ✅ **Artwork:** Preservado

## 📝 Logging

El programa genera un archivo `conversion.log` con información detallada:
- Archivos procesados
- Tiempo de conversión
- Tamaños de archivo
- Errores (si los hay)

## ❗ Solución de Problemas

### Error: "FFmpeg no encontrado"
- Verifica que FFmpeg esté instalado
- Asegúrate de que esté en el PATH del sistema
- Reinicia el terminal después de instalar FFmpeg

### Error: "Python no encontrado"
- Instala Python desde python.org
- Asegúrate de marcar "Add to PATH" durante la instalación

### Archivos no convertidos
- Verifica que los archivos FLAC no estén corruptos
- Revisa el archivo `conversion.log` para detalles del error
- Asegúrate de tener permisos de escritura en la carpeta de salida

### Calidad de audio
- Los archivos ALAC pueden ser ligeramente más grandes que FLAC
- Esto es normal y no indica pérdida de calidad
- Ambos formatos son 100% sin pérdida

## 🔧 Desarrollo

### Estructura del código
- `FlacToAlacConverter`: Clase principal para la conversión
- Uso de subprocess para llamar a FFmpeg
- Logging completo del proceso
- Manejo de errores robusto

### Personalización
Puedes modificar el script para:
- Cambiar parámetros de FFmpeg
- Agregar filtros de audio
- Implementar conversión paralela
- Agregar verificación de checksums

## 📄 Licencia

Este proyecto es de código abierto. FFmpeg tiene su propia licencia (GPL/LGPL).

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una branch para tu feature
3. Commit tus cambios
4. Push a la branch
5. Abre un Pull Request

## 📞 Soporte

Si tienes problemas:
1. Revisa este README
2. Consulta el archivo `conversion.log`
3. Verifica que FFmpeg funcione: `ffmpeg -version`
4. Abre un issue en el repositorio
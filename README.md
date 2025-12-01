# Inyector de Datos Selenium

Un script en Python para automatizar la inyección de datos en una página de inicio de sesión específica utilizando Selenium WebDriver.

> "¡Que viva la universidad pública y la Universidad Nacional de Colombia!"
>
> **Att desde Medellín**

## Características
- **Entrada de Datos Automatizada**: Lee credenciales desde un archivo CSV y las ingresa en el sitio web objetivo.
- **Generación de Datos Aleatorios**: Genera automáticamente miles de registros de usuarios aleatorios (nombres de usuario solo con letras) antes de la ejecución.
- **Inyección Continua**: Diseñado para ingresar datos continuamente con un retraso mínimo y recarga de página automática.

## Requisitos
- Python 3.x
- Navegador Google Chrome instalado.

## Instalación

1. Clona o descarga este repositorio.
2. Instala las dependencias requeridas:

```bash
pip install -r requirements.txt
```

## Uso

Ejecuta el script usando Python:

```bash
python injector.py
```

### Cómo funciona
1. El script primero genera `data_sample.csv` con 2000 registros aleatorios.
   - Usuarios: Letras aleatorias (5-12 caracteres).
   - Contraseñas: Cadenas alfanuméricas aleatorias (8-16 caracteres).
2. Abre una ventana del navegador Chrome.
3. Itera a través del archivo CSV, navegando a la URL objetivo e inyectando las credenciales para cada registro.
4. Envía el formulario y recarga la página para el siguiente usuario.

## Configuración
Puedes modificar el archivo `injector.py` para cambiar:
- `TARGET_URL`: La URL del sitio web.
- `NUM_RECORDS`: El número de registros aleatorios a generar.
- `USERNAME_XPATH` y `PASSWORD_XPATH`: Los XPaths para los campos de entrada.

## Aviso Legal
Esta herramienta es solo para fines educativos y de prueba. Úsala responsablemente y solo en sistemas que poseas o tengas permiso para probar.

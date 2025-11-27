# Guía: Entornos Virtuales (venv) y Variables de Entorno

## Índice
1. [¿Qué es un Entorno Virtual?](#qué-es-un-entorno-virtual)
2. [¿Qué son Variables de Entorno?](#qué-son-variables-de-entorno)
3. [Crear y Activar venv](#crear-y-activar-venv)
4. [Usar Variables de Entorno con .env](#usar-variables-de-entorno-con-env)
5. [Ejemplo Práctico: AWS Credentials](#ejemplo-práctico-aws-credentials)

---

## ¿Qué es un Entorno Virtual?

Un **entorno virtual (venv)** es una carpeta aislada en tu proyecto que contiene:
- Una versión específica de Python
- Sus propios paquetes/librerías instaladas
- Configuraciones independientes

### ¿Por qué usar venv?

✅ Evita conflictos entre proyectos  
✅ Cada proyecto tiene sus dependencias isoladas  
✅ Fácil de reproducir en otros equipos  
✅ No contamina el Python global del sistema  

---

## ¿Qué son Variables de Entorno?

Las **variables de entorno** son valores que se guardan en el sistema operativo y pueden ser leídos por los programas. Ejemplo:
- `AWS_ACCESS_KEY_ID` - Credencial de AWS
- `PATH` - Rutas del sistema
- `HOME` - Carpeta del usuario

### ¿Por qué usar variables de entorno?

✅ **Seguridad**: No guardas credenciales en el código  
✅ **Flexibilidad**: Cambias valores sin editar código  
✅ **Portabilidad**: Mismo código en diferentes entornos (dev, prod)  

---

## Crear y Activar venv

### 1️⃣ Crear el Entorno Virtual

En Windows PowerShell:
```powershell
python -m venv .venv
```

Esto crea una carpeta `.venv` con todo lo necesario.

### 2️⃣ Activar el Entorno Virtual

#### En PowerShell (Windows):
```powershell
.venv\Scripts\Activate.ps1
```

#### Si te da error de permisos:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Luego vuelve a ejecutar el comando de activación.

### 3️⃣ Indicadores de Que Está Activado

Cuando el entorno está **activado**, verás esto en tu terminal:
```
(.venv) PS D:\03.Programación\09.Generation\ejercicios-python-g>
```

Nota el `(.venv)` al inicio.

### 4️⃣ Desactivar el Entorno Virtual

```powershell
deactivate
```

---

## Usar Variables de Entorno con .env

### Opción 1: Archivo `.env` (Recomendado para desarrollo)

#### Paso 1: Crear el archivo `.env`

En la raíz de tu proyecto, crea un archivo llamado `.env`:

```
AWS_ACCESS_KEY_ID="tuAccessKey"
AWS_SECRET_ACCESS_KEY="tuSecretKey"
AWS_DEFAULT_REGION="us-east-1"
AWS_SESSION_TOKEN="tuSessionToken"
```

**⚠️ IMPORTANTE**: Nunca subas `.env` a Git. Agrega a `.gitignore`:
```
.env
```

#### Paso 2: Instalar `python-dotenv`

Con el entorno virtual **activado**:
```powershell
pip install python-dotenv
```

#### Paso 3: Usar en tu código Python

```python
import os
from dotenv import load_dotenv

# Cargar variables desde .env
load_dotenv()

# Leer las variables
access_key = os.getenv('AWS_ACCESS_KEY_ID')
secret_key = os.getenv('AWS_SECRET_ACCESS_KEY')
region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')  # Valor por defecto

print(f"Región: {region}")
```

---

## Ejemplo Práctico: AWS Credentials

### El Problema Original

Tu script `11.instanciasAWS.py` necesitaba conectar a AWS con credenciales.

### La Solución

#### Archivo `.env`:
```
AWS_ACCESS_KEY_ID="AAAAAAAAA"
AWS_SECRET_ACCESS_KEY="AAAAAAAAAAAAAAAAAAAAAA"
AWS_DEFAULT_REGION="AAAAAAAAAAAAAAA"
AWS_SESSION_TOKEN="AAAAAAAAAAAAAAAAAAA"
```

#### Script `11.instanciasAWS.py`:
```python
import boto3
import os
from dotenv import load_dotenv

# Cargar variables desde .env
load_dotenv()

# Leer credenciales desde variables de entorno
aws_access_key_id = os.getenv('AWS_ACCESS_KEY_ID')
aws_secret_access_key = os.getenv('AWS_SECRET_ACCESS_KEY')
aws_region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')
aws_session_token = os.getenv('AWS_SESSION_TOKEN')

# Validar que existan las credenciales
if not aws_access_key_id or not aws_secret_access_key:
    raise ValueError("Las variables de entorno AWS_ACCESS_KEY_ID y AWS_SECRET_ACCESS_KEY no están configuradas")

# Crear cliente EC2 con credenciales
ec2 = boto3.client(
    'ec2',
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key,
    region_name=aws_region,
    aws_session_token=aws_session_token
)

# Obtener instancias
lab_instances = ec2.describe_instances()
print(lab_instances)
```

### Cómo Ejecutar

#### Paso 1: Activar venv
```powershell
.venv\Scripts\Activate.ps1
```

#### Paso 2: Instalar dependencias
```powershell
pip install boto3 python-dotenv
```

#### Paso 3: Ejecutar el script
```powershell
python 11.instanciasAWS.py
```

---

## Comandos Útiles

### Installar paquetes
```powershell
pip install nombre_paquete
```

### Ver paquetes instalados
```powershell
pip list
```

### Crear archivo requirements.txt
```powershell
pip freeze > requirements.txt
```

### Instalar desde requirements.txt
```powershell
pip install -r requirements.txt
```

### Desactivar venv
```powershell
deactivate
```

---

## Checklist: Pasos para tu Proyecto

- [ ] Crear `.venv`: `python -m venv .venv`
- [ ] Activar: `.venv\Scripts\Activate.ps1`
- [ ] Crear `.env` con tus credenciales
- [ ] Añadir `.env` a `.gitignore`
- [ ] Instalar dependencias: `pip install boto3 python-dotenv`
- [ ] Ejecutar script: `python 11.instanciasAWS.py`

---

## Resumen

| Concepto | Para Qué | Cómo |
|----------|----------|-----|
| **venv** | Aislar dependencias del proyecto | `python -m venv .venv` |
| **Activar venv** | Usar Python y paquetes del proyecto | `.venv\Scripts\Activate.ps1` |
| **.env** | Guardar variables de configuración | Crear archivo y usar `load_dotenv()` |
| **python-dotenv** | Leer archivo `.env` en Python | `from dotenv import load_dotenv` |
| **os.getenv()** | Acceder a variables de entorno | `valor = os.getenv('NOMBRE_VARIABLE')` |

¡Ahora tienes todo funcionando correctamente! 🎉

# 📄 FakeData Generator - Guía de Uso

## 🎯 Introducción

FakeData Generator es una herramienta web para generar datos de prueba realistas para bases de datos PostgreSQL.

## 🚀 Inicio Rápido

### 1. Instalación

```bash
# Clonar proyecto
git clone <repository_url>
cd fakedata-generator

# Crear entorno virtual
uv venv
source .venv/bin/activate

# Instalar dependencias
uv pip install -e .
```

### 2. Iniciar la Aplicación

```bash
# Opción 1: Con el script run.py
python run.py

# Opción 2: Con uvicorn directamente
python -m uvicorn src.main:app --reload

# Opción 3: Desde src
python -m src.main
```

### 3. Acceder a la Interfaz

Abre tu navegador en: **http://localhost:8000**

## 🔌 Conexión a PostgreSQL

### Requisitos Previos

- PostgreSQL instalado y corriendo
- Credenciales de acceso (usuario/contraseña)
- Base de datos creada

### Pasos para Conectar

1. Click en el botón **"Conectar"**
2. Completa el formulario:
   - **Host**: localhost (o IP del servidor)
   - **Puerto**: 5432 (por defecto)
   - **Base de Datos**: nombre de tu BD
   - **Usuario**: tu usuario de PostgreSQL
   - **Contraseña**: tu contraseña
3. Click **"Conectar"**
4. Verás el mensaje "✓ Conectado" en color verde

### Ejemplo de Conexión

```
Host: localhost
Puerto: 5432
Base de Datos: testdb
Usuario: postgres
Contraseña: tu_contraseña
```

## 📋 Opción 1: Usar Tabla Existente

### Cargar Tablas de la Base de Datos

1. Asegúrate de estar conectado
2. Click en **"Cargar Tablas"**
3. Ve a la pestaña **"Tabla Existente"**
4. Selecciona una tabla de la lista
5. Click en **"Ver Campos"**
6. Los campos se cargan automáticamente en "Entidad Personalizada"

### Ejemplo

Si tienes una tabla `usuarios` con columnas:
- `id` (integer)
- `nombre` (varchar)
- `email` (varchar)
- `fecha_registro` (date)

FakeData Generator detectará estos campos y sugerirá tipos de datos apropiados.

## 🎨 Opción 2: Crear Entidad Personalizada

### Paso a Paso

1. Ve a la pestaña **"Entidad Personalizada"**
2. Ingresa el **nombre de la entidad** (ej: "usuarios")
3. Click en **"+ Agregar Campo"** para cada campo que necesites

### Configurar Campos

Para cada campo:
1. **Nombre**: nombre_del_campo (ej: "nombre_completo")
2. **Tipo**: selecciona del dropdown

### Tipos de Datos Disponibles

#### 👤 Personas
- `name` - Nombre completo
- `first_name` - Nombre
- `last_name` - Apellido
- `username` - Nombre de usuario
- `ssn` - Número de seguridad social

#### 📧 Contacto
- `email` - Correo electrónico
- `phone` - Teléfono
- `address` - Dirección completa
- `city` - Ciudad
- `country` - País
- `postal_code` - Código postal

#### 🏢 Empresa
- `company` - Nombre de empresa
- `job` - Puesto de trabajo

#### 📝 Texto
- `text` - Texto aleatorio
- `sentence` - Oración
- `paragraph` - Párrafo

#### 🌐 Internet
- `url` - URL
- `ipv4` - Dirección IP
- `user_agent` - User Agent
- `color` - Nombre de color
- `hex_color` - Color hexadecimal

#### 💰 Finanzas
- `credit_card` - Número de tarjeta
- `iban` - Código IBAN
- `currency_code` - Código de moneda

#### 🔢 Números
- `integer` - Número entero
- `float` - Número decimal
- `boolean` - Verdadero/Falso

#### 📅 Fechas
- `date` - Fecha (YYYY-MM-DD)
- `datetime` - Fecha y hora

#### 🗺️ Geolocalización
- `latitude` - Latitud
- `longitude` - Longitud

#### 🔤 Otros
- `uuid` - UUID único
- `file_name` - Nombre de archivo
- `mime_type` - Tipo MIME

## ⚙️ Configuración

### Idioma

Selecciona el idioma para los datos generados:
- **Español (es_ES)**: Nombres, direcciones y teléfonos en español
- **English (en_US)**: Datos en formato estadounidense

### Cantidad de Registros

- **Mínimo**: 1 registro
- **Máximo**: 1000 registros
- **Por defecto**: 100 registros

Ajusta el campo "Registros" según tus necesidades.

### Insertar en Base de Datos

Marca la casilla **"Insertar datos en la base de datos"** si deseas que los datos generados se inserten automáticamente en tu PostgreSQL.

⚠️ **Advertencia**: Esto insertará datos reales en tu tabla. Asegúrate de estar en un ambiente de desarrollo.

## 🎲 Generar Datos

### Proceso de Generación

1. Completa la configuración:
   - Nombre de entidad
   - Campos con sus tipos
   - Idioma
   - Cantidad de registros
2. Click en **"Generar Datos"**
3. Espera unos segundos (depende de la cantidad)
4. Los datos se generan y muestran en "Resultados"

### Ejemplo Completo

**Entidad**: empleados  
**Campos**:
- nombre → name
- email → email
- puesto → job
- salario → float
- fecha_contratacion → date

**Configuración**:
- Idioma: Español
- Registros: 200
- Insertar en BD: ✓

**Resultado**: 200 empleados con datos coherentes insertados en la tabla.

## 📊 Ver Resultados

### Pestaña Resultados

Después de generar datos:
1. Automáticamente te lleva a **"Resultados"**
2. Verás un resumen: "Generados X registros"
3. Tabla con preview de los primeros 10 registros
4. Botones de exportación

### Información Mostrada

- ✓ Número total de registros generados
- ✓ Confirmación si se insertaron en BD
- ✓ Preview de datos en tabla HTML
- ✓ Todas las columnas y valores

## 💾 Exportar Datos

### Formatos Disponibles

#### CSV (Comma-Separated Values)
- Compatible con Excel, Google Sheets
- Ideal para análisis de datos
- Fácil de importar en cualquier sistema

#### JSON (JavaScript Object Notation)
- Perfecto para APIs y aplicaciones
- Formato estructurado
- Fácil de procesar programáticamente

### Cómo Exportar

1. Después de generar datos, ve a **"Resultados"**
2. Click en **"Exportar CSV"** o **"Exportar JSON"**
3. El archivo se descarga automáticamente
4. Nombre del archivo: `<entidad>_<timestamp>.<formato>`

### Ejemplos de Archivos

**CSV**:
```csv
nombre,email,telefono,ciudad
Juan Pérez,juan.perez@example.com,+34 612 345 678,Madrid
María García,maria.garcia@example.com,+34 698 765 432,Barcelona
```

**JSON**:
```json
[
  {
    "nombre": "Juan Pérez",
    "email": "juan.perez@example.com",
    "telefono": "+34 612 345 678",
    "ciudad": "Madrid"
  },
  {
    "nombre": "María García",
    "email": "maria.garcia@example.com",
    "telefono": "+34 698 765 432",
    "ciudad": "Barcelona"
  }
]
```

## 📚 Casos de Uso

### 1. Testing de Aplicación

**Escenario**: Necesitas probar tu app con datos realistas

**Pasos**:
1. Conecta a tu BD de testing
2. Carga las tablas existentes
3. Genera datos para cada tabla
4. Marca "Insertar en BD"
5. Ejecuta tus tests

### 2. Demo para Cliente

**Escenario**: Presentar tu producto con datos de ejemplo

**Pasos**:
1. Crea entidades personalizadas
2. Genera datasets atractivos
3. Exporta a CSV/JSON
4. Importa en tu aplicación de demo

### 3. Desarrollo Local

**Escenario**: Poblar tu BD local para desarrollo

**Pasos**:
1. Conecta a localhost
2. Genera datos para todas tus tablas
3. Inserta directamente
4. Desarrolla con datos realistas

### 4. Capacitación

**Escenario**: Entrenar equipo con datos de prueba

**Pasos**:
1. Genera datasets variados
2. Exporta a CSV
3. Distribuye a tu equipo
4. Usa para ejercicios prácticos

## 🔧 Solución de Problemas

### Error: "Connection failed"

**Causas**:
- PostgreSQL no está corriendo
- Credenciales incorrectas
- Firewall bloqueando conexión
- Puerto incorrecto

**Soluciones**:
- Verifica que PostgreSQL esté activo: `sudo systemctl status postgresql`
- Confirma usuario/contraseña
- Verifica puerto (por defecto 5432)
- Revisa configuración de `pg_hba.conf`

### Error: "Not connected to database"

**Causa**: Intentas cargar tablas sin estar conectado

**Solución**: Conecta primero usando el botón "Conectar"

### Error: "Insert failed"

**Causas**:
- Tabla no existe
- Campos no coinciden
- Restricciones de BD (FK, unique)

**Soluciones**:
- Verifica que la tabla existe
- Asegúrate que los nombres de campos coinciden exactamente
- Revisa constraints de la tabla

### No se generan datos coherentes

**Solución**: 
- Usa tipos de datos específicos (no "text" para todo)
- Para emails, usa tipo "email"
- Para fechas, usa "date" o "datetime"

## 💡 Mejores Prácticas

### 1. Nombres de Campos

✅ **Bueno**: `fecha_nacimiento`, `correo_electronico`, `numero_telefono`  
❌ **Malo**: `campo1`, `data`, `info`

Usa nombres descriptivos que coincidan con los tipos de datos.

### 2. Tipos de Datos Apropiados

✅ **Bueno**: 
- Email → tipo "email"
- Teléfono → tipo "phone"
- Nombre → tipo "name"

❌ **Malo**:
- Todo como "text"

### 3. Cantidad de Registros

- Para pruebas rápidas: 10-100 registros
- Para testing: 500-1000 registros
- Para demos: 50-200 registros

### 4. Inserción en BD

⚠️ **Precaución**:
- Siempre usa bases de datos de desarrollo/testing
- Nunca insertes en producción
- Haz backup antes de grandes inserciones

### 5. Exportación

- Exporta antes de cerrar la app (datos no se guardan)
- Usa CSV para Excel/Sheets
- Usa JSON para APIs/código

## 🆘 Soporte

### Documentación Adicional

- **README.md**: Resumen del proyecto
- **PROYECTO.md**: Documentación técnica completa
- **API Docs**: http://localhost:8000/docs (cuando el servidor está corriendo)

### Recursos

- FastAPI Documentation: https://fastapi.tiangolo.com
- Faker Documentation: https://faker.readthedocs.io
- SQLAlchemy: https://www.sqlalchemy.org

## 📝 Notas Finales

- Los datos generados son completamente ficticios
- No usar en ambientes de producción sin revisar
- Siempre verificar datos antes de usar en sistemas críticos
- Para volúmenes mayores a 1000, ejecutar múltiples veces

---

**¡Disfruta generando datos de prueba con FakeData Generator!** 🎲

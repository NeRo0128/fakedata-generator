# 🎲 FakeData Generator

<div align="center">

![Project Banner](images/screenshot1.png)

**Generador web de datos falsos para testing y desarrollo con PostgreSQL**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-009688.svg)](https://fastapi.tiangolo.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Compatible-336791.svg)](https://www.postgresql.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-success.svg)]()

[🌐 Demo](#demo) • [📖 Documentación](#documentación) • [🚀 Instalación](#instalación)

</div>

---

## 📊 Dashboard del Proyecto

| 🎯 Objetivo | 🔧 Stack | 📈 Capacidad | 🌍 Idiomas |
|-------------|----------|--------------|------------|
| Generación de datos de prueba para PostgreSQL | FastAPI + Faker + SQLAlchemy | Hasta 1000 registros | ES / EN |

### 🌟 Características Principales

- ✨ **Interfaz Web Intuitiva**: Configure entidades y campos visualmente
- 🔌 **Conexión PostgreSQL**: Extrae tablas y campos automáticamente
- 🎨 **30+ Tipos de Datos**: Nombres, emails, teléfonos, direcciones, y más
- 🌍 **Bilingüe**: Genera datos en español e inglés
- 💾 **Exportación Flexible**: CSV y JSON con un clic
- 🎯 **Datos Coherentes**: Relaciones lógicas entre campos
- 🚀 **Rápido**: Genera 1000 registros en segundos

### 📸 Vista Previa

<table>
  <tr>
    <td><img src="images/screenshot1.png" alt="Vista 1" width="400"/></td>
    <td><img src="images/screenshot2.png" alt="Vista 2" width="400"/></td>
  </tr>
</table>

---

## 🚀 Instalación

```bash
# Clonar repositorio
git clone https://github.com/TU_USUARIO/fakedata-generator.git
cd fakedata-generator

# Crear entorno virtual con uv
uv venv

# Activar entorno
source .venv/bin/activate

# Instalar dependencias
uv pip install -e .
```

## 💻 Uso

```bash
# Iniciar el servidor
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Abre tu navegador en: **http://localhost:8000**

### 🎯 Flujo de Trabajo

1. **Conectar PostgreSQL** → Ingresa credenciales
2. **Cargar Tablas** → Importa esquema automáticamente  
3. **Crear Entidad** → Define campos y tipos
4. **Generar Datos** → 1-1000 registros en segundos
5. **Exportar** → CSV o JSON con un clic

## 📋 Tipos de Datos (30+)

name • email • phone • address • company • job • url • integer • float • date • datetime • boolean • uuid • credit_card • iban • latitude • longitude • y más...

## 📖 Documentación

Ver [PROYECTO.md](PROYECTO.md) para documentación completa y casos de uso detallados.

## 🛠️ Stack Tecnológico

**Backend**: FastAPI • SQLAlchemy • Faker • Pandas  
**Frontend**: Bootstrap 5 • JavaScript  
**Database**: PostgreSQL

---

<div align="center">
Hecho con ❤️ por [Tu Nombre]
</div>

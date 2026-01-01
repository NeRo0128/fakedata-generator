#!/usr/bin/env python3
"""
Script para generar PDF de documentación del FakeData Generator
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from datetime import datetime
import os

def create_pdf():
    """Crea el PDF de documentación del proyecto"""
    
    # Crear el documento
    pdf_file = "FakeData_Generator_Documentation.pdf"
    doc = SimpleDocTemplate(pdf_file, pagesize=letter,
                           topMargin=0.75*inch, bottomMargin=0.75*inch,
                           leftMargin=0.75*inch, rightMargin=0.75*inch)
    
    # Contenedor para los elementos del documento
    story = []
    
    # Estilos
    styles = getSampleStyleSheet()
    
    # Estilo personalizado para el título
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#0f3460'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Estilo para subtítulos
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=colors.HexColor('#16213e'),
        spaceAfter=12,
        spaceBefore=20,
        fontName='Helvetica-Bold'
    )
    
    # Estilo para secciones
    section_style = ParagraphStyle(
        'CustomSection',
        parent=styles['Heading3'],
        fontSize=14,
        textColor=colors.HexColor('#0f3460'),
        spaceAfter=10,
        spaceBefore=15,
        fontName='Helvetica-Bold'
    )
    
    # Estilo para el cuerpo
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=12,
        leading=16
    )
    
    # Estilo para lista
    list_style = ParagraphStyle(
        'CustomList',
        parent=styles['BodyText'],
        fontSize=11,
        leftIndent=20,
        spaceAfter=8,
        leading=14
    )
    
    # ==================== PORTADA ====================
    story.append(Spacer(1, 1.5*inch))
    
    # Título principal
    story.append(Paragraph("FakeData Generator", title_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Subtítulo
    subtitle_text = "Generador Web de Datos Falsos para PostgreSQL"
    story.append(Paragraph(subtitle_text, ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=16,
        textColor=colors.HexColor('#5a9fd4'),
        alignment=TA_CENTER,
        spaceAfter=40
    )))
    
    story.append(Spacer(1, 0.5*inch))
    
    # Información del documento
    info_data = [
        ["Versión:", "1.0.0"],
        ["Fecha:", datetime.now().strftime("%d/%m/%Y")],
        ["Autor:", "Nero - Python Developer"],
        ["Tecnologías:", "FastAPI, PostgreSQL, Faker"],
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#0f3460')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    story.append(info_table)
    story.append(PageBreak())
    
    # ==================== DESCRIPCIÓN DEL PROYECTO ====================
    story.append(Paragraph("1. Descripción del Proyecto", subtitle_style))
    
    descripcion = """
    <b>FakeData Generator</b> es una aplicación web profesional diseñada para generar datos de prueba 
    realistas y coherentes para bases de datos PostgreSQL. Esta herramienta es esencial para desarrolladores, 
    QA testers y administradores de bases de datos que necesitan poblar sus entornos de desarrollo y pruebas 
    con información verosímil sin comprometer datos reales de producción.
    """
    story.append(Paragraph(descripcion, body_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Características principales
    story.append(Paragraph("Características Principales", section_style))
    
    caracteristicas = [
        "✓ <b>Interfaz Web Moderna:</b> Diseño intuitivo con tema oscuro profesional y responsivo",
        "✓ <b>Conexión PostgreSQL:</b> Conexión segura a bases de datos locales o remotas",
        "✓ <b>30+ Tipos de Datos:</b> Amplia variedad de generadores para nombres, emails, direcciones, teléfonos, fechas, números, textos y más",
        "✓ <b>Entidades Personalizadas:</b> Creación de estructuras de datos desde cero con campos personalizados",
        "✓ <b>Tablas Existentes:</b> Población automática de tablas existentes detectando columnas y tipos",
        "✓ <b>Datos Coherentes:</b> Generación de información realista y contextualmente apropiada",
        "✓ <b>Bilingüe:</b> Soporte para español (es_ES) e inglés (en_US)",
        "✓ <b>Exportación Múltiple:</b> Descarga de datos generados en formato CSV o JSON",
        "✓ <b>Límite de Seguridad:</b> Máximo de 1000 registros por generación para evitar sobrecarga",
        "✓ <b>Inserción Directa:</b> Guardado automático en la base de datos PostgreSQL conectada"
    ]
    
    for caracteristica in caracteristicas:
        story.append(Paragraph(caracteristica, list_style))
    
    story.append(Spacer(1, 0.2*inch))
    
    # ==================== CASOS DE USO ====================
    story.append(Paragraph("2. Casos de Uso", subtitle_style))
    
    casos = [
        "<b>Testing de Aplicaciones:</b> Generar miles de registros de prueba para validar el rendimiento y comportamiento de aplicaciones",
        "<b>Desarrollo de Software:</b> Poblar bases de datos de desarrollo con información realista para simular entornos de producción",
        "<b>Demos y Presentaciones:</b> Crear datasets convincentes para demostraciones de productos sin usar datos reales",
        "<b>Capacitación:</b> Proporcionar entornos de práctica con datos seguros para entrenar nuevos desarrolladores",
        "<b>Pruebas de Carga:</b> Generar grandes volúmenes de datos para evaluar el rendimiento de queries y optimizaciones",
        "<b>Prototipado Rápido:</b> Acelerar el desarrollo de nuevas funcionalidades con datos inmediatos"
    ]
    
    for i, caso in enumerate(casos, 1):
        story.append(Paragraph(f"{i}. {caso}", list_style))
    
    story.append(PageBreak())
    
    # ==================== TECNOLOGÍAS ====================
    story.append(Paragraph("3. Stack Tecnológico", subtitle_style))
    
    tech_data = [
        ["Backend", "FastAPI 0.104+", "Framework web moderno de alto rendimiento"],
        ["Servidor", "Uvicorn", "Servidor ASGI de producción"],
        ["Base de Datos", "PostgreSQL", "Sistema de gestión de bases de datos relacional"],
        ["ORM", "SQLAlchemy 2.0+", "Toolkit SQL y Object-Relational Mapping"],
        ["Driver", "psycopg2-binary", "Adaptador PostgreSQL para Python"],
        ["Generador", "Faker 20.0+", "Librería para generación de datos falsos"],
        ["Exportación", "Pandas 2.0+", "Procesamiento y exportación de datos"],
        ["Frontend", "Bootstrap 5", "Framework CSS para interfaces responsivas"],
        ["JavaScript", "Vanilla JS", "Lógica del cliente sin dependencias"],
        ["Python", "3.8+", "Lenguaje de programación principal"]
    ]
    
    tech_table = Table(tech_data, colWidths=[1.5*inch, 1.8*inch, 3*inch])
    tech_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0f3460')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f5f5f5')),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cccccc')),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
    ]))
    
    story.append(tech_table)
    story.append(Spacer(1, 0.3*inch))
    
    # ==================== GUÍA DE USO ====================
    story.append(Paragraph("4. Guía de Uso", subtitle_style))
    
    # Instalación
    story.append(Paragraph("4.1 Instalación", section_style))
    
    instalacion_steps = [
        "<b>Paso 1:</b> Clonar el repositorio desde GitHub",
        "<b>Paso 2:</b> Crear y activar entorno virtual Python",
        "<b>Paso 3:</b> Instalar dependencias con UV o pip desde pyproject.toml",
        "<b>Paso 4:</b> Configurar variables de entorno (opcional)",
        "<b>Paso 5:</b> Ejecutar el servidor con <font name='Courier'>python run.py</font>"
    ]
    
    for step in instalacion_steps:
        story.append(Paragraph(step, list_style))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Conexión a BD
    story.append(Paragraph("4.2 Conexión a Base de Datos", section_style))
    
    conexion_text = """
    Al iniciar la aplicación, aparecerá automáticamente un modal de conexión PostgreSQL. 
    Ingrese las credenciales de su base de datos:
    """
    story.append(Paragraph(conexion_text, body_style))
    
    conexion_fields = [
        "• <b>Host:</b> Dirección del servidor PostgreSQL (ej: localhost)",
        "• <b>Puerto:</b> Puerto de conexión (por defecto: 5432)",
        "• <b>Base de Datos:</b> Nombre de la base de datos objetivo",
        "• <b>Usuario:</b> Usuario con permisos de lectura/escritura",
        "• <b>Contraseña:</b> Contraseña del usuario"
    ]
    
    for field in conexion_fields:
        story.append(Paragraph(field, list_style))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Generación de Datos
    story.append(Paragraph("4.3 Generación de Datos", section_style))
    
    generacion_text = """
    La aplicación ofrece dos modos de generación:
    """
    story.append(Paragraph(generacion_text, body_style))
    
    story.append(Paragraph("<b>Entidad Personalizada:</b>", list_style))
    modo1_steps = [
        "1. Definir nombre de la entidad (ej: 'usuarios')",
        "2. Agregar campos con el botón '+ Agregar Campo'",
        "3. Para cada campo: especificar nombre y seleccionar tipo de dato",
        "4. Configurar cantidad de registros (1-1000)",
        "5. Seleccionar idioma de generación",
        "6. Hacer clic en 'Generar Datos'",
        "7. Los datos se insertan automáticamente en una nueva tabla"
    ]
    
    for step in modo1_steps:
        story.append(Paragraph(step, ParagraphStyle(
            'SubList',
            parent=list_style,
            leftIndent=40,
            fontSize=10
        )))
    
    story.append(Spacer(1, 0.15*inch))
    
    story.append(Paragraph("<b>Tabla Existente:</b>", list_style))
    modo2_steps = [
        "1. Hacer clic en 'Cargar Tablas' en el sidebar",
        "2. Seleccionar una tabla del dropdown",
        "3. La aplicación detecta automáticamente columnas y tipos",
        "4. Revisar el mapeo de campos sugerido",
        "5. Ajustar tipos de datos si es necesario",
        "6. Especificar cantidad de registros",
        "7. Generar datos que se insertan en la tabla seleccionada"
    ]
    
    for step in modo2_steps:
        story.append(Paragraph(step, ParagraphStyle(
            'SubList',
            parent=list_style,
            leftIndent=40,
            fontSize=10
        )))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Exportación
    story.append(Paragraph("4.4 Exportación de Datos", section_style))
    
    export_text = """
    Después de generar datos, puede exportarlos en dos formatos:
    """
    story.append(Paragraph(export_text, body_style))
    
    export_options = [
        "• <b>CSV:</b> Archivo de valores separados por comas, compatible con Excel y otras herramientas",
        "• <b>JSON:</b> Formato estructurado ideal para APIs y procesamiento programático"
    ]
    
    for option in export_options:
        story.append(Paragraph(option, list_style))
    
    story.append(Paragraph("Los archivos se guardan en la carpeta <font name='Courier'>exports/</font> con timestamp.", body_style))
    
    story.append(PageBreak())
    
    # ==================== TIPOS DE DATOS ====================
    story.append(Paragraph("5. Tipos de Datos Disponibles", subtitle_style))
    
    tipos_intro = """
    La aplicación incluye más de 30 tipos de datos especializados para cubrir diversos escenarios:
    """
    story.append(Paragraph(tipos_intro, body_style))
    story.append(Spacer(1, 0.1*inch))
    
    tipos_categorias = [
        ("Identidad Personal", ["name", "first_name", "last_name", "email", "username", "ssn"]),
        ("Ubicación", ["address", "city", "country", "postcode", "street_address", "latitude", "longitude"]),
        ("Contacto", ["phone_number", "company", "job"]),
        ("Fechas y Tiempo", ["date", "date_time", "time", "future_date", "past_date", "year"]),
        ("Internet", ["url", "domain_name", "ipv4", "ipv6", "mac_address", "user_agent"]),
        ("Números", ["random_int", "random_number", "pricetag"]),
        ("Texto", ["text", "sentence", "paragraph", "word", "uuid4", "color"])
    ]
    
    for categoria, tipos in tipos_categorias:
        story.append(Paragraph(f"<b>{categoria}:</b>", list_style))
        tipos_text = ", ".join([f"<font name='Courier'>{t}</font>" for t in tipos])
        story.append(Paragraph(tipos_text, ParagraphStyle(
            'TiposList',
            parent=list_style,
            leftIndent=40,
            fontSize=10,
            spaceAfter=6
        )))
    
    story.append(Spacer(1, 0.2*inch))
    
    # ==================== ARQUITECTURA ====================
    story.append(Paragraph("6. Arquitectura del Sistema", subtitle_style))
    
    arquitectura_text = """
    FakeData Generator sigue una arquitectura modular de tres capas:
    """
    story.append(Paragraph(arquitectura_text, body_style))
    
    arq_layers = [
        "<b>Capa de Presentación (Frontend):</b> Interfaz web Bootstrap 5 con JavaScript vanilla para interactividad, comunicación con backend vía API REST",
        "<b>Capa de Lógica de Negocio (Backend):</b> FastAPI con endpoints REST, gestión de conexiones PostgreSQL con SQLAlchemy, orquestación de generadores de datos, validación y procesamiento de solicitudes",
        "<b>Capa de Datos:</b> PostgreSQL como sistema de almacenamiento, Faker para generación de datos, Pandas para procesamiento y exportación"
    ]
    
    for layer in arq_layers:
        story.append(Paragraph(layer, list_style))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Estructura del proyecto
    story.append(Paragraph("Estructura del Proyecto:", section_style))
    
    estructura = """
    <font name='Courier' size='9'>
    fakedata-generator/<br/>
    ├── src/<br/>
    │   ├── main.py                 # Punto de entrada FastAPI<br/>
    │   ├── core/<br/>
    │   │   ├── config.py           # Configuración global<br/>
    │   │   ├── database.py         # Gestor PostgreSQL<br/>
    │   │   └── exporter.py         # Exportador CSV/JSON<br/>
    │   ├── generators/<br/>
    │   │   └── data_generator.py   # Generador Faker<br/>
    │   ├── templates/<br/>
    │   │   └── index.html          # UI principal<br/>
    │   └── static/<br/>
    │       ├── css/style.css       # Estilos tema oscuro<br/>
    │       └── js/app.js           # Lógica frontend<br/>
    ├── docs/<br/>
    │   └── GUIA_USO.md            # Documentación detallada<br/>
    ├── exports/                    # Archivos exportados<br/>
    ├── pyproject.toml             # Dependencias<br/>
    └── run.py                     # Lanzador del servidor
    </font>
    """
    story.append(Paragraph(estructura, body_style))
    
    story.append(PageBreak())
    
    # ==================== SEGURIDAD ====================
    story.append(Paragraph("7. Consideraciones de Seguridad", subtitle_style))
    
    seguridad = [
        "<b>Credenciales:</b> Las contraseñas se transmiten de forma segura y no se almacenan en el servidor",
        "<b>Límites de Generación:</b> Máximo de 1000 registros por operación para prevenir abusos",
        "<b>Validación de Entrada:</b> Todos los parámetros son validados con Pydantic",
        "<b>SQL Injection:</b> Uso de SQLAlchemy con parámetros preparados previene inyecciones",
        "<b>CORS:</b> Configuración de CORS para controlar acceso desde otros dominios",
        "<b>Entorno de Desarrollo:</b> Herramienta diseñada para entornos de desarrollo y testing, no para producción con datos sensibles"
    ]
    
    for punto in seguridad:
        story.append(Paragraph(punto, list_style))
    
    story.append(Spacer(1, 0.3*inch))
    
    # ==================== RENDIMIENTO ====================
    story.append(Paragraph("8. Rendimiento y Limitaciones", subtitle_style))
    
    rendimiento = [
        "• Generación de 100 registros: < 1 segundo",
        "• Generación de 1000 registros: 2-5 segundos (dependiendo de complejidad)",
        "• Inserción en PostgreSQL: Batch inserts optimizados con SQLAlchemy",
        "• Exportación CSV/JSON: Procesamiento eficiente con Pandas",
        "• Límite recomendado: 500-1000 registros por operación",
        "• Para volúmenes mayores: ejecutar múltiples generaciones secuenciales"
    ]
    
    for item in rendimiento:
        story.append(Paragraph(item, list_style))
    
    story.append(Spacer(1, 0.3*inch))
    
    # ==================== REQUISITOS ====================
    story.append(Paragraph("9. Requisitos del Sistema", subtitle_style))
    
    requisitos_data = [
        ["Python", "3.8 o superior"],
        ["PostgreSQL", "9.6 o superior"],
        ["RAM", "Mínimo 512 MB"],
        ["Disco", "50 MB para la aplicación + espacio para datos"],
        ["Navegador", "Chrome, Firefox, Safari, Edge (últimas versiones)"],
        ["Red", "Acceso al servidor PostgreSQL (local o remoto)"]
    ]
    
    req_table = Table(requisitos_data, colWidths=[2*inch, 4*inch])
    req_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e8f4f8')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cccccc')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    story.append(req_table)
    story.append(Spacer(1, 0.3*inch))
    
    # ==================== SOPORTE Y CONTACTO ====================
    story.append(Paragraph("10. Soporte y Contribuciones", subtitle_style))
    
    soporte_text = """
    Este proyecto está disponible como código abierto en GitHub. Para reportar bugs, sugerir 
    mejoras o contribuir al proyecto, visite el repositorio oficial.
    """
    story.append(Paragraph(soporte_text, body_style))
    
    story.append(Spacer(1, 0.2*inch))
    
    contacto_data = [
        ["GitHub", "github.com/[usuario]/fakedata-generator"],
        ["Documentación", "README.md en el repositorio"],
        ["Licencia", "MIT License - Uso libre"],
        ["Autor", "Nero - Python Full Stack Developer"]
    ]
    
    contacto_table = Table(contacto_data, colWidths=[1.5*inch, 4.5*inch])
    contacto_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    story.append(contacto_table)
    
    # ==================== FOOTER ====================
    story.append(Spacer(1, 0.5*inch))
    
    footer_text = f"""
    <para align='center'>
    <font size='9' color='#888888'>
    Documento generado automáticamente - {datetime.now().strftime("%d/%m/%Y %H:%M")}<br/>
    FakeData Generator v1.0.0 - Herramienta profesional para generación de datos de prueba
    </font>
    </para>
    """
    story.append(Paragraph(footer_text, body_style))
    
    # Construir el PDF
    doc.build(story)
    print(f"✓ PDF generado exitosamente: {pdf_file}")
    return pdf_file

if __name__ == "__main__":
    create_pdf()

import os
import django
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

def run():
    docx_path = r'c:\Users\senol\.gemini\antigravity\scratch\hospital_system\DocuFinal\Guion_Exposicion_Multimedia.docx'
    doc = docx.Document()
    
    # Page setup
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Styles
    style_normal = doc.styles['Normal']
    font_normal = style_normal.font
    font_normal.name = 'Arial'
    font_normal.size = Pt(11)
    font_normal.color.rgb = RGBColor(0x33, 0x33, 0x33)

    # Header / Title
    title = doc.add_paragraph()
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    title_run = title.add_run("GUION DE EXPOSICIÓN: PROGRAMACIÓN MULTIMEDIA EN MEDTRACK")
    title_run.font.name = 'Oswald'
    title_run.font.size = Pt(20)
    title_run.font.bold = True
    title_run.font.color.rgb = RGBColor(0x7e, 0x22, 0xce) # Purple tone

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    subtitle_run = subtitle.add_run("Enfoque Técnico en Modelado 3D, Carruseles, Animaciones e Interfaces de Alta Fidelidad")
    subtitle_run.font.size = Pt(12)
    subtitle_run.font.italic = True
    subtitle_run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    doc.add_paragraph().paragraph_format.space_after = Pt(20)

    # Helper function for headings
    def add_custom_heading(text, level):
        h = doc.add_heading(level=level)
        h.paragraph_format.space_before = Pt(15)
        h.paragraph_format.space_after = Pt(6)
        run = h.add_run(text)
        if level == 1:
            run.font.size = Pt(14)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0x7e, 0x22, 0xce)
        else:
            run.font.size = Pt(12)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0xa8, 0x55, 0xf7)
        return h

    # Section 1
    add_custom_heading("1. Introducción y Visión General de la Multimedia", 1)
    
    p = doc.add_paragraph()
    p.add_run("Estimados evaluadores, hoy presentaremos los aspectos más avanzados de la ")
    run = p.add_run("Programación Multimedia")
    run.bold = True
    p.add_run(" integrados en MedTrack. Este proyecto no solo se enfoca en resolver los flujos transaccionales tradicionales de un hospital, sino que eleva la experiencia del usuario a través de interfaces dinámicas, modelado interactivo y retroalimentación en tiempo real. En lugar de tablas de datos planas y aburridas, utilizamos representaciones tridimensionales de los equipos médicos y transiciones fluidas que reducen la carga cognitiva del personal clínico (jefes, doctores e ingenieros) para que puedan tomar decisiones rápidas y sin errores.")

    # Section 2
    add_custom_heading("2. Renderizado e Interacción con Modelos 3D (Three.js)", 1)
    
    p = doc.add_paragraph()
    p.add_run("La joya multimedia de nuestra aplicación es el componente ")
    run = p.add_run("Equipment3DViewer")
    run.bold = True
    p.add_run(", el cual integra la biblioteca ")
    p.add_run("Three.js").bold = True
    p.add_run(" dentro de un canvas de React. Este visor permite interactuar directamente con representaciones digitales tridimensionales en formato GLB de equipos complejos, como tomógrafos, ecógrafos o ventiladores mecánicos.")

    doc.add_paragraph("Características clave de la implementación 3D:", style='List Bullet')
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Mapeo de Coordenadas Tridimensionales (Hotspots): ").bold = True
    p.add_run("Cuando un doctor reporta una falla, el sistema guarda las coordenadas exactas (X, Y, Z) en el modelo 3D. Esto genera un marcador digital interactivo directamente en el componente físico afectado, permitiendo al ingeniero de campo saber visualmente y con precisión milimétrica dónde se originó la anomalía.")
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Efectos Dinámicos de Pulsación: ").bold = True
    p.add_run("Los puntos de falla activos emiten una animación pulsante de color rojo brillante (#f43f5e), lograda actualizando de forma interactiva el tamaño y opacidad del material del hotspot en cada iteración del bucle de renderizado de la GPU.")

    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Historial Visual en Verde: ").bold = True
    p.add_run("Las fallas resueltas y los mantenimientos previos se renderizan en el modelo 3D como esferas verdes estáticas (#10b981). Esto brinda un historial de desgaste tridimensional invaluable que ayuda a identificar qué componentes fallan de manera recurrente.")

    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Controles de Cámara Orbitacionales: ").bold = True
    p.add_run("Se implementó OrbitControls, permitiendo al usuario rotar, hacer zoom y desplazar el modelo con el ratón de forma intuitiva, con límites establecidos para evitar que la cámara atraviese las paredes del canvas virtual.")

    # Section 3
    add_custom_heading("3. Carruseles Tridimensionales Interactivos (Carousel3D)", 1)
    
    p = doc.add_paragraph()
    p.add_run("Para la selección de equipos e ingenieros, en lugar de cajas de selección estándar, desarrollamos un ")
    run = p.add_run("Carousel3D")
    run.bold = True
    p.add_run(" sumamente estético. Este carrusel multimedia organiza los elementos en un espacio semicircular virtual utilizando transformaciones CSS avanzadas y aceleración por hardware.")

    doc.add_paragraph("Detalles técnicos del carrusel 3D:", style='List Bullet')
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Profundidad y Escala Z: ").bold = True
    p.add_run("Los elementos que no están enfocados se alejan automáticamente en el eje Z (translateZ) y reducen su escala, creando una ilusión perfecta de profundidad espacial. Al cambiar de elemento, los objetos se deslizan e intercambian sus posiciones con transiciones extremadamente suaves.")
    
    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Framer Motion: ").bold = True
    p.add_run("Utilizamos esta biblioteca en Next.js para gestionar los estados de animación del carrusel, asegurando cálculos fluidos de las posiciones físicas y un rendimiento constante de 60 fotogramas por segundo (FPS) en navegadores móviles y de escritorio.")

    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Atenuación Visual: ").bold = True
    p.add_run("Los elementos adyacentes aplican filtros de desenfoque y opacidad reducida, atrayendo la atención del usuario inmediatamente hacia el equipo o ingeniero seleccionado en el centro de la pantalla.")

    # Section 4
    add_custom_heading("4. Micro-animaciones y Feedback Interactivo", 1)
    
    p = doc.add_paragraph()
    p.add_run("La interactividad multimedia es fundamental para que el sistema se sienta vivo. Por ello, aplicamos micro-animaciones interactivas basadas en estados:")

    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Hover Transitions y Escala: ").bold = True
    p.add_run("Cualquier tarjeta interactiva reacciona al cursor con un sutil efecto de escala (scale-105) y aumento de opacidad. Esto da un feedback instantáneo de que el objeto es clicable.")

    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Sticky Action Bar Deslizable: ").bold = True
    p.add_run("En la asignación de ingenieros, cuando el Jefe de Unidad selecciona un perfil, una barra de confirmación se desliza suavemente hacia arriba desde la parte inferior de la pantalla utilizando transiciones CSS. Si se deselecciona, la barra desaparece con la misma suavidad.")

    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Indicadores de Alerta Parpadeantes: ").bold = True
    p.add_run("Los incidentes críticos o urgentes muestran etiquetas parpadeantes (animación CSS pulse) que alternan suavemente su brillo, forzando la atención del operador clínico sin necesidad de usar ventanas emergentes invasivas.")

    # Section 5
    add_custom_heading("5. Estética Premium e Identidad Visual del Sistema", 1)
    
    p = doc.add_paragraph()
    p.add_run("Un aspecto crucial de la programación multimedia en MedTrack es su identidad estética de alta fidelidad, inspirada en interfaces futuristas avanzadas:")

    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Glow y Luces de Neón: ").bold = True
    p.add_run("El fondo oscuro profundo contrasta de manera espectacular con resplandores exteriores y sombras proyectadas en tonos púrpura y magenta (shadow-[0_0_30px_rgba(168,85,247,0.3)]) que simulan la emisión de luz digital de las pantallas.")

    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Glassmorphism (Efecto Vidrio Esmerilado): ").bold = True
    p.add_run("Las barras laterales, de navegación y tarjetas flotantes utilizan filtros de desenfoque de fondo (backdrop-blur-xl) con bordes finos semi-transparentes de color Slate, simulando vidrio flotante sobre degradados radiales dinámicos.")

    p = doc.add_paragraph(style='List Bullet')
    p.add_run("Tipografía Oswald: ").bold = True
    p.add_run("Aplicada a los títulos principales del sistema, aportando un estilo condensado, moderno y de impacto, que complementa la estética de sistema de control de alta tecnología.")

    # Section 6
    add_custom_heading("6. Conclusión y Valor Agregado", 1)
    
    p = doc.add_paragraph()
    p.add_run("En conclusión, la combinación de modelado 3D interactivo en Three.js, transiciones matemáticas fluidas con Framer Motion, y una interfaz oscura futurista con glassmorphism eleva a MedTrack muy por encima de los sistemas de software médico convencionales. Esto demuestra cómo la ")
    p.add_run("programación multimedia").bold = True
    p.add_run(" no es solo cosmética, sino una herramienta de usabilidad que incrementa la productividad del personal técnico y ayuda a mantener los equipos del hospital siempre activos y salvando vidas. ¡Muchas gracias!")

    # Ensure output folder exists
    os.makedirs(os.path.dirname(docx_path), exist_ok=True)
    
    # Save document
    doc.save(docx_path)
    print(f"Document saved successfully to {docx_path}")

if __name__ == "__main__":
    run()

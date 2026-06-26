import os
import pickle
import numpy as np

# Configurar rutas
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(CURRENT_DIR, 'model.pkl')

# Tipos de fallas y detalles correspondientes
FAILURE_DETAILS = {
    0: {
        'name': 'No Failure',
        'display_name': 'Sin Falla Detectada',
        'action': 'Ninguna. El equipo se encuentra operando en condiciones estándar.',
        'coordinates': [0.0, 0.0, 0.0]
    },
    1: {
        'name': 'Cooling System Failure',
        'display_name': 'Falla del Sistema de Refrigeración',
        'action': 'Inspeccionar ventiladores, limpiar conductos de ventilación y verificar nivel de refrigerante/helio. Evitar encendido prolongado.',
        'coordinates': [0.45, 0.2, -0.3] # Zona de rejilla de ventilación trasera
    },
    2: {
        'name': 'Mechanical Wear',
        'display_name': 'Desgaste Mecánico / Alta Vibración',
        'action': 'Ajustar soportes del gantry, lubricar rodamientos del rotor principal y calibrar alineación del chasis.',
        'coordinates': [0.1, 1.15, -0.05] # Zona de rotación del motor principal
    },
    3: {
        'name': 'Pressure Leak',
        'display_name': 'Fuga de Presión / Vacío',
        'action': 'Verificar integridad de mangueras neumáticas y sellos herméticos. Purgar válvulas y recalibrar manómetro.',
        'coordinates': [-0.35, 0.08, 0.4] # Zona del compresor o tanque
    },
    4: {
        'name': 'Power Instability',
        'display_name': 'Inestabilidad Eléctrica / Voltaje',
        'action': 'Medir voltaje de alimentación, inspeccionar condensadores de la fuente principal y conectar regulador electrónico de soporte.',
        'coordinates': [-0.05, -0.45, 0.15] # Entrada de corriente / Fusibles
    }
}

def predict_fallback(telemetry):
    """
    Inferencia robusta basada en reglas físicas condicionadas en caso de fallo de carga del modelo.
    """
    air_temp = float(telemetry.get('air_temperature', 22.0))
    process_temp = float(telemetry.get('process_temperature', 35.0))
    rot_speed = float(telemetry.get('rotational_speed', 1500.0))
    vibration = float(telemetry.get('vibration_amplitude', 0.5))
    pressure = float(telemetry.get('vacuum_pressure', 20.0))
    op_hours = float(telemetry.get('operating_hours', 1000.0))
    
    # 1. Sobrecalentamiento
    if process_temp > 68.0 and air_temp > 28.0:
        prob = min(50.0 + (process_temp - 68.0) * 4.0, 99.0)
        return 1, prob
        
    # 2. Desgaste Mecánico
    if vibration > 4.8 and op_hours > 5000.0:
        prob = min(60.0 + (vibration - 4.8) * 15.0 + (op_hours - 5000.0) * 0.005, 99.5)
        return 2, prob
        
    # 3. Fuga de Presión
    if pressure < 12.0 or pressure > 45.0:
        diff = 12.0 - pressure if pressure < 12.0 else pressure - 45.0
        prob = min(55.0 + diff * 3.5, 98.0)
        return 3, prob
        
    # 4. Inestabilidad Eléctrica
    if vibration > 4.5 and rot_speed > 3000.0:
        prob = min(50.0 + (vibration - 4.5) * 20.0, 97.0)
        return 4, prob
        
    # 5. Desgaste general por antigüedad
    if op_hours > 8500.0:
        prob = min(10.0 + (op_hours - 8500.0) * 0.03, 48.0) # Se queda por debajo del 50% de falla
        return 2, prob
        
    # Caso por defecto: Todo sano
    # Calcular una pequeña probabilidad basal basada en horas y temperatura
    basal_prob = min(2.0 + op_hours * 0.002 + (process_temp - air_temp) * 0.1, 15.0)
    return 0, basal_prob

def predict_failure(telemetry):
    """
    Realiza la predicción de fallas basándose en la telemetría.
    Intenta cargar el clasificador Random Forest; si no lo logra,
    usa el árbol condicional de respaldo (fallback) automáticamente.
    """
    model = None
    if os.path.exists(MODEL_PATH):
        try:
            with open(MODEL_PATH, 'rb') as f:
                model = pickle.load(f)
        except Exception as e:
            print(f"Error al cargar model.pkl: {e}. Usando fallback.")
            
    air_temp = float(telemetry.get('air_temperature', 22.0))
    process_temp = float(telemetry.get('process_temperature', 35.0))
    rot_speed = float(telemetry.get('rotational_speed', 1500.0))
    vibration = float(telemetry.get('vibration_amplitude', 0.5))
    pressure = float(telemetry.get('vacuum_pressure', 20.0))
    op_hours = float(telemetry.get('operating_hours', 1000.0))
    
    input_data = np.array([[air_temp, process_temp, rot_speed, vibration, pressure, op_hours]])
    
    if model:
        try:
            # Obtener el tipo de falla predicho
            pred_class = int(model.predict(input_data)[0])
            # Obtener probabilidades de todas las clases
            probs = model.predict_proba(input_data)[0]
            # La probabilidad de falla es 1 - probabilidad de la clase 'Sin Falla' (clase 0)
            failure_prob = (1.0 - float(probs[0])) * 100.0
            
            # Si el modelo predice clase 0 (sin falla) pero hay una clase con probabilidad relevante o sospecha física,
            # mantenemos coherencia. Pero si predice clase > 0, devolvemos esa clase.
            return pred_class, failure_prob
        except Exception as e:
            print(f"Error durante inferencia de RandomForest: {e}. Usando fallback.")
            
    # Usar fallback
    return predict_fallback(telemetry)

def get_diagnostic_report(telemetry):
    """
    Genera un JSON completo con el resultado de la inferencia,
    los metadatos de coordenadas 3D y las recomendaciones técnicas.
    """
    pred_class, probability = predict_failure(telemetry)
    details = FAILURE_DETAILS.get(pred_class, FAILURE_DETAILS[0])
    
    # Determinar prioridad basada en la probabilidad
    if probability > 80.0:
        priority = 'Critica'
    elif probability > 50.0:
        priority = 'Alta'
    elif probability > 25.0:
        priority = 'Media'
    else:
        priority = 'Baja'
        
    return {
        'failure_predicted': pred_class > 0 and probability >= 50.0,
        'failure_class': pred_class,
        'failure_name': details['name'],
        'failure_display_name': details['display_name'],
        'failure_probability': round(probability, 2),
        'priority': priority,
        'recommended_action': details['action'],
        'coordinates': details['coordinates'],
        'sensor_input': telemetry
    }

import os
import numpy as np
import pandas as pd
import pickle

def generate_dataset(num_samples=10000):
    np.random.seed(42)
    
    # Características
    air_temp = np.random.uniform(20.0, 32.0, num_samples) # Temp ambiente (°C)
    process_temp = air_temp + np.random.uniform(10.0, 45.0, num_samples) # Temp interna (°C)
    rot_speed = np.random.uniform(500.0, 3500.0, num_samples) # Velocidad motor (RPM)
    vibration = np.random.uniform(0.05, 6.0, num_samples) # Amplitud de vibración (mm)
    pressure = np.random.uniform(8.0, 50.0, num_samples) # Presión de vacío / helio (PSI)
    op_hours = np.random.uniform(0.0, 10000.0, num_samples) # Horas de uso
    
    # Objetivos
    failure = np.zeros(num_samples, dtype=int)
    failure_type = np.zeros(num_samples, dtype=int) # 0: Sin falla, 1: Sobrecalentamiento, 2: Desgaste Mecánico, 3: Fuga de Presión, 4: Inestabilidad Eléctrica
    
    for i in range(num_samples):
        # 1. Sobrecalentamiento: Temp interna > 68°C y Temp ambiente > 28°C
        if process_temp[i] > 68.0 and air_temp[i] > 28.0:
            if np.random.rand() < 0.85:
                failure[i] = 1
                failure_type[i] = 1
                continue
                
        # 2. Desgaste Mecánico: Vibración > 4.8mm y horas de uso > 5000
        if vibration[i] > 4.8 and op_hours[i] > 5000.0:
            if np.random.rand() < 0.90:
                failure[i] = 1
                failure_type[i] = 2
                continue
                
        # 3. Fuga de Presión: Presión < 12 PSI o Presión > 45 PSI
        if pressure[i] < 12.0 or pressure[i] > 45.0:
            if np.random.rand() < 0.80:
                failure[i] = 1
                failure_type[i] = 3
                continue
                
        # 4. Inestabilidad Eléctrica: Vibración > 4.5mm y velocidad > 3000 RPM (compromete el regulador)
        if vibration[i] > 4.5 and rot_speed[i] > 3000.0:
            if np.random.rand() < 0.75:
                failure[i] = 1
                failure_type[i] = 4
                continue
                
        # 5. Desgaste general por envejecimiento: Horas de uso > 8500
        if op_hours[i] > 8500.0 and np.random.rand() < 0.30:
            failure[i] = 1
            failure_type[i] = 2 # Desgaste general
            continue
            
    df = pd.DataFrame({
        'air_temperature': air_temp,
        'process_temperature': process_temp,
        'rotational_speed': rot_speed,
        'vibration_amplitude': vibration,
        'vacuum_pressure': pressure,
        'operating_hours': op_hours,
        'failure': failure,
        'failure_type': failure_type
    })
    return df

def train_and_export():
    print("Generando dataset sintético de telemetría médica...")
    df = generate_dataset()
    
    X = df[['air_temperature', 'process_temperature', 'rotational_speed', 'vibration_amplitude', 'vacuum_pressure', 'operating_hours']]
    y = df['failure_type'] # Predecimos directamente el tipo de falla (0-4)
    
    # Dividir en entrenamiento y prueba
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import classification_report, accuracy_score
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print("Entrenando modelo Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=50, max_depth=8, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluar
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Precisión del modelo en Test: {accuracy:.4f}")
    print("\nReporte de Clasificación:")
    print(classification_report(y_test, y_pred, target_names=['Sin Falla', 'Sobrecalentamiento', 'Desgaste Mecánico', 'Fuga de Presión', 'Inestabilidad Eléctrica']))
    
    # Crear directorio si no existe
    current_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(current_dir, exist_ok=True)
    
    # Guardar en formato Pickle (.pkl)
    model_path = os.path.join(current_dir, 'model.pkl')
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    print(f"Modelo guardado exitosamente en: {model_path}")
    
    # Exportar a formato ONNX (.onnx) para visualizar en Netron.app
    try:
        from skl2onnx import to_onnx
        from skl2onnx.common.data_types import FloatTensorType
        
        initial_types = [('float_input', FloatTensorType([None, 6]))]
        onnx_model = to_onnx(model, X_train.astype(np.float32), initial_types=initial_types)
        
        onnx_path = os.path.join(current_dir, 'model.onnx')
        with open(onnx_path, 'wb') as f:
            f.write(onnx_model.SerializeToString())
        print(f"Modelo exportado en formato ONNX en: {onnx_path}")
    except Exception as e:
        print(f"No se pudo exportar a ONNX: {e}. Asegúrese de tener 'skl2onnx' y 'onnx' instalados.")

if __name__ == "__main__":
    train_and_export()

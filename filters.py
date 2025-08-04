from datetime import date, timedelta
import pandas as pd
from helpers import generate_files, date_columns, reset_filters

# Función para hacer merge con SNAPSHOT
def merge_with_snapshot(df_avance, df_snapshot):
    # Seleccionar solo las columnas necesarias del SNAPSHOT
    snapshot_info = df_snapshot[['Código', 'Nombre Beneficiario', 'Nombre Proyecto']].copy()
    
    # Hacer merge usando Código de Proyecto con Código
    df_merged = df_avance.merge(
        snapshot_info, 
        left_on='Código de Proyecto', 
        right_on='Código', 
        how='left'
    )
    
    # Eliminar la columna duplicada 'Código'
    df_merged = df_merged.drop('Código', axis=1)
    
    return df_merged

# Modificar función type1 - cambiar nombres de columnas
def type1(df, send_separately, executives, EXCEL_FOLDER, prefix, files):
    df = reset_filters(df)
    
    if df.empty:
        print("El DataFrame está vacío. No se pueden generar archivos.")
        return files
    
    df = date_columns(df, ['Anticipo', 'Fiel cumplimiento'])
    
    # Usar los nombres correctos de columnas del SNAPSHOT
    wanted_columns = ['Código', 'Nombre Ejecutivo Técnico', 'Nombre Beneficiario', 'Nombre Proyecto', 'Estado Proyecto', 'Anticipo', 'Fiel cumplimiento']
    deadline = pd.Timestamp(date.today() + timedelta(weeks=12))
    current_date = pd.Timestamp(date.today())

    df_base_filtering = df[
        (df['Estado Proyecto'] == "VIGENTE") &
        (df['Anticipo'] <= deadline) &
        (df['Anticipo'] >= current_date)
    ].copy()

    df_base_filtering = df_base_filtering.sort_values(by='Anticipo', ascending=True)

    if df_base_filtering.empty:
        print("No hay datos que cumplan con las condiciones para generar archivos.")
        return files

    generate_files(send_separately, executives, df_base_filtering, EXCEL_FOLDER, prefix, files, wanted_columns, type="T1")

    df = reset_filters(df)
    return files

# Modificar función type2 - cambiar nombres de columnas
def type2(df, send_separately, executives, EXCEL_FOLDER, prefix, files):
    df = reset_filters(df)
    if df.empty:
        print("El DataFrame está vacío. No se pueden generar archivos.")
        return files

    # CAMBIO: Usar los nombres correctos de columnas del SNAPSHOT
    wanted_columns = ['Código', 'Nombre Ejecutivo Técnico', 'Nombre Beneficiario', 'Nombre Proyecto', 'Fecha Resolucion', 'Rut Beneficiario', 'Estado de informe final', 'Anticipo','Fiel cumplimiento']

    df_base_filtering = df[
        (df['Anticipo'] == "No se encuentra anticipo") & 
        ((df['Estado Proyecto'] == "VIGENTE") | (df['Estado Proyecto'] == "VIGENTE(Reprogramación Enviada)"))
    ].copy()

    if df_base_filtering.empty:
        print("No hay datos que cumplan con las condiciones para generar archivos.")
        return files

    df_base_filtering = date_columns(df_base_filtering, ['Fecha Resolucion'])
    
    generate_files(send_separately, executives, df_base_filtering, EXCEL_FOLDER, prefix, files, wanted_columns, type="T2")
   
    df = reset_filters(df)
    return files

# Modificar función type3 - agregar merge con SNAPSHOT
def type3(df, send_separately, executives, EXCEL_FOLDER, prefix, files, df_snapshot):
    df = reset_filters(df)
    if df.empty:
        print("El DataFrame está vacío. No se pueden generar archivos.")
        return files

    # Hacer merge con SNAPSHOT para obtener información adicional
    df = merge_with_snapshot(df, df_snapshot)

    # Usar los nombres correctos de columnas (ahora incluye info del SNAPSHOT)
    wanted_columns = ['Código de Proyecto', 'Ejecutivo Técnico Proyecto', 'Nombre Beneficiario', 'Nombre Proyecto', 'Tipo de Informe', 'Fecha Entrega Programada', 'Fecha Entrega Real', 'Estado Proyecto']
    
    df = date_columns(df, ['Fecha Entrega Real', 'Fecha Entrega Programada'])

    df_base_filtering = df[
        (df['Fecha Entrega Real'].notna()) &
        (df['Estado Proyecto'] == "VIGENTE") &
        (df['Fecha cierre técnico'].isna()) &
        (df['Estado de revisión técnica'] == "PENDIENTE")
    ].copy()

    df_base_filtering = df_base_filtering.sort_values(by='Fecha Entrega Programada', ascending=True)

    if df_base_filtering.empty:
        print("No hay datos que cumplan con las condiciones para generar archivos.")
        return files

    generate_files(send_separately, executives, df_base_filtering, EXCEL_FOLDER, prefix, files, wanted_columns, type="T3")    
    
    df = reset_filters(df)
    return files

# Modificar función type4 - agregar merge con SNAPSHOT
def type4(df, send_separately, executives, EXCEL_FOLDER, prefix, files, df_snapshot):
    df = reset_filters(df)
    if df.empty:
        print("El DataFrame está vacío. No se pueden generar archivos.")
        return files

    #  Hacer merge con SNAPSHOT para obtener información adicional
    df = merge_with_snapshot(df, df_snapshot)

    # Usar los nombres correctos de columnas (ahora incluye info del SNAPSHOT)
    wanted_columns = ['Código de Proyecto', 'Ejecutivo Técnico Proyecto', 'Nombre Beneficiario', 'Nombre Proyecto', 'Fecha Entrega Programada', 'Estado Proyecto']
    deadline = pd.Timestamp(date.today() + timedelta(weeks=12))

    df_base_filtering = df[
        (df['Fecha Entrega Real'].isna()) &
        (df['Estado Proyecto'] == "VIGENTE") &
        (df['Fecha Entrega Programada'] <= deadline) &
        (df['Estado de informe'] == "PENDIENTE")
    ].copy()

    if df_base_filtering.empty:
        print("No hay datos que cumplan con las condiciones para generar archivos.")
        return files

    df_base_filtering = date_columns(df_base_filtering, ['Fecha Entrega Programada'])

    generate_files(send_separately, executives, df_base_filtering, EXCEL_FOLDER, prefix, files, wanted_columns, type="T4")
    
    df = reset_filters(df)
    return files

# Modificar función type5 - cambiar nombres de columnas
def type5(df, send_separately, executives, EXCEL_FOLDER, prefix, files):
    df = reset_filters(df)
    if df.empty:
        print("El DataFrame está vacío. No se pueden generar archivos.")
        return files

    # Usar los nombres correctos de columnas del SNAPSHOT
    wanted_columns = ['Código', 'Nombre Ejecutivo Técnico', 'Nombre Beneficiario', 'Nombre Proyecto', 'Estado Proyecto', 'Fecha Resolucion', 'Rut Beneficiario', 'Estado de informe final']

    df_base_filtering = df[df['Estado Proyecto'] != "VIGENTE"].copy()

    if df_base_filtering.empty:
        print("No hay datos que cumplan con las condiciones para generar archivos.")
        return files

    if 'Fecha Resolucion' in df_base_filtering.columns:
        df_base_filtering = date_columns(df_base_filtering, ['Fecha Resolucion'])

    generate_files(send_separately, executives, df_base_filtering, EXCEL_FOLDER, prefix, files, wanted_columns, type="T5")

    df = reset_filters(df)
    return files

# Modificar función type6 - agregar merge con SNAPSHOT
def type6(df, send_separately, executives, EXCEL_FOLDER, prefix, files, df_snapshot):
    df = reset_filters(df)
    if df.empty:
        print("El DataFrame está vacío. No se pueden generar archivos.")
        return files

    #  Hacer merge con SNAPSHOT para obtener información adicional
    df = merge_with_snapshot(df, df_snapshot)

    # Usar los nombres correctos de columnas (ahora incluye info del SNAPSHOT)
    wanted_columns = ['Código de Proyecto', 'Ejecutivo Técnico Proyecto', 'Nombre Beneficiario', 'Nombre Proyecto', 'Tipo de Informe', 'Fecha Entrega Programada', 'Fecha Entrega Real', 'Estado Proyecto']
    
    df = date_columns(df, ['Fecha Entrega Real', 'Fecha Entrega Programada'])

    df_base_filtering = df[
        (df['Fecha Entrega Real'].notna()) &
        (df['Estado Proyecto'] == "VIGENTE") &
        (df['Fecha cierre técnico'].isna()) &
        (df['Estado de revisión financiera'] == "FINALIZADA") &
        (df['Estado de revisión técnica'] == "PENDIENTE")
    ].copy()

    df_base_filtering = df_base_filtering.sort_values(by='Fecha Entrega Programada', ascending=True)

    if df_base_filtering.empty:
        print("No hay datos que cumplan con las condiciones para generar archivos.")
        return files

    generate_files(send_separately, executives, df_base_filtering, EXCEL_FOLDER, prefix, files, wanted_columns, type="T6")    
    
    df = reset_filters(df)
    return files


import pandas as pd

def comparar_ids(archivo_a, archivo_b, columna="id"):
    df_a = pd.read_csv(archivo_a)
    df_b = pd.read_csv(archivo_b)

    ids_a = set(df_a[columna].dropna())
    ids_b = set(df_b[columna].dropna())

    comunes = ids_a & ids_b
    solo_a  = ids_a - ids_b
    solo_b  = ids_b - ids_a

    print(f"Filas en {archivo_a}:        {len(df_a)}")
    print(f"Filas en {archivo_b}:        {len(df_b)}")
    print(f"IDs comunes (en ambos):      {len(comunes)}")
    print(f"Solo en {archivo_a}:          {len(solo_a)}")
    print(f"Solo en {archivo_b}:          {len(solo_b)}")

    return comunes


comunes = comparar_ids("Practica3/data/videogame_esrb_ratings_construccion.csv", "Practica3/data/videogame_esrb_ratings_explotacion.csv", columna="id")

# Ver algunos IDs en común
print("\nEjemplos de IDs compartidos:", list(comunes)[:10])
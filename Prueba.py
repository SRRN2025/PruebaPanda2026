import pandas as pd
import numpy as np

edades = pd.Series([20, 22, 21, 23, 20], 
                   index=['Ana', 'Carlos', 'Beatriz', 'David', 'Elena'],
                   name='edad')
print("Series de edades:")
print(edades)
print(f"\nTipo: {type(edades)}")
print(f"Dimensiones: {edades.shape}")
print(f"Índice: {edades.index}")
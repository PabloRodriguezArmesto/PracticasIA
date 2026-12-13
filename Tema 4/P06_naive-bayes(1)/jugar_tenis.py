# Inteligencia Artificial.
# Grado en Ingeniería Informática - Tecnologías Informáticas
# jugar_tenis.py
# Ejemplo visto en clase (tema 4)



datos_tenis=[['Soleado' , 'Alta'        , 'Alta'    , 'Débil' , '-'],
      ['Soleado' , 'Alta'        , 'Alta'    , 'Fuerte', '-'],
      ['Nublado' , 'Alta'        , 'Alta'    , 'Débil' , '+'],
      ['Lluvia'  , 'Suave'       , 'Alta'    , 'Débil' , '+'],
      ['Lluvia'  , 'Baja'        , 'Normal'  , 'Débil' , '+'],
      ['Lluvia'  , 'Baja'        , 'Normal'  , 'Fuerte', '-'],
      ['Nublado' , 'Baja'        , 'Normal'  , 'Fuerte', '+'],
      ['Soleado' , 'Suave'       , 'Alta'    , 'Débil' , '-'],
      ['Soleado' , 'Baja'        , 'Normal'  , 'Débil' , '+'],
      ['Lluvia'  , 'Suave'       , 'Normal'  , 'Débil' , '+'],
      ['Soleado' , 'Suave'       , 'Normal'  , 'Fuerte', '+'],
      ['Nublado' , 'Suave'       , 'Alta'    , 'Fuerte', '+'],
      ['Nublado' , 'Alta'        , 'Normal'  , 'Débil' , '+'],
      ['Lluvia'  , 'Suave'       , 'Alta'    , 'Fuerte', '-']]


X_tenis=[ej[:-1] for ej in datos_tenis]
y_tenis=[ej[-1] for ej in datos_tenis]

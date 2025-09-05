import streamlit as st
import pandas as pd
import clickhouse_connect


client = clickhouse_connect.get_client(
    host='localhost',
    port=8123,
    username='dashboard',
    password='senha',
    database='data_warehouse'
)


QUERY_BASE = """
SELECT
   f.id_visita,
   u.nome AS usuario,
   u.cidade,
   p.descricao AS pagina,
   t.data,
   t.dia_semana,
   f.duracao
FROM fato_visita AS f
JOIN dim_usuario AS u ON f.usuario_id = u.id_usuario
JOIN dim_pagina AS p ON f.pagina_id = p.id_pagina
JOIN dim_tempo AS t ON f.tempo_id = t.id_tempo
"""

def load_data():
    result = client.query(QUERY_BASE)
    df = pd.DataFrame(result.result_rows, columns=result.column_names)
    return df

st.title("Dashboard de Análise de Visitas")

df = load_data()

st.subheader("Filtros")

cidades = st.sidebar.multiselect(
    "Cidade", options=df['cidade'].unique(), default=sorted(df['cidade'].unique()
  paginas = st.sidebar.multiselect())
)
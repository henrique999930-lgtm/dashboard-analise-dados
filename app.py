import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Carrega os dados
df = pd.read_csv('dados.csv')

# Título
st.title('Dashboard de Análise de Gastos por Categoria')

# Exibe tabela
st.subheader('Tabela de Dados')
st.dataframe(df)

# Gráfico de Pizza
st.subheader('Gráfico de Pizza - Distribuição por Categoria')
fig, ax = plt.subplots()
ax.pie(df['Quantidade'], labels=df['Categoria'], autopct='%1.1f%%')
st.pyplot(fig)

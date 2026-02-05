# # Caso ainda não tenha instalado abra o terminal e digite pip install streamlit
# # Caso ainda não tenha instalado abra o terminal e digite pip install streamlit_folium
# # Documentação Oficial da Ferramenta https://streamlit.io/
# # Pasta .streamlit é onde o Streamlit procura os arquivos de configurações para estilizar a página(precisa ter um arquivo chamado config.toml)
# # Para executar a aplicação digitar no terminal: streamlit run nome_app.py

# # Importando os pacotes
# import streamlit as st
# import pandas as pd
# import folium
# from folium import plugins
# from folium.plugins import Fullscreen
# from streamlit_folium import st_folium
# import plotly.express as px


# # Configurando o layout da página
# st.set_page_config(page_title="Analise de Aluguéis", layout='wide')

# # Configurando o titulo da página
# st.title("Dashboard de Analise de Aluguéis de Imóveis nos EUA")
# st.write("---")

# # Carregando os dados
# dados = pd.read_csv('dados_tratados.csv', delimiter=',', encoding = 'ISO-8859-1')


# # Variaveis para utilizar nos controles da Sidebar
# dias_min = dados["Dias_Anuncio"].min()
# dias_max = dados["Dias_Anuncio"].max()
# aluguel_min = dados["VL_Aluguel"].min()
# aluguel_max = dados["VL_Aluguel"].max()

# # Variaveis que são usadas no Slider de Dias de Anuncio
# qt_min, qt_max = st.sidebar.slider('Dias Anuncio', min_value = dias_min, max_value = dias_max, value = (dias_min,dias_max))

# # # Variaveis que são usadas no Slider de Valor Aluguel
# vl_min, vl_max = st.sidebar.slider('Valor Aluguel', min_value = aluguel_min, max_value = aluguel_max, value = (aluguel_min,aluguel_max))

# # # Variável qtd_quartos será inserido na Siderbar
# qtd_quartos = st.sidebar.selectbox("Quartos", dados["Quartos"].astype(int).sort_values().unique(), index=None, placeholder="Selecione...")

# # # Variável qtd_banheiros será inserido na Siderbar
# qtd_banheiros = st.sidebar.selectbox("Banheiros", dados["Banheiros"].astype(int).unique(), index=None, placeholder="Selecione...")

# piscina = st.sidebar.checkbox("Com Piscina")
# academia = st.sidebar.checkbox("Com Academia")
# estacionamento = st.sidebar.checkbox("Com Estacionamento")
# pet = st.sidebar.checkbox("Permite Pet")


# # # Aplicando os filtros no DataFrame para exibição das informações
# if qtd_quartos == None and qtd_banheiros == None:
#     df_filtro = dados[(dados["Dias_Anuncio"].between(qt_min, qt_max)) & (dados["VL_Aluguel"].between(vl_min, vl_max))]
# elif qtd_quartos == None and qtd_banheiros != None:
#     df_filtro = dados[ (dados["Dias_Anuncio"].between(qt_min, qt_max)) & (dados["VL_Aluguel"].between(vl_min, vl_max)) & (dados["Banheiros"] == qtd_banheiros)]
# elif qtd_quartos != None and qtd_banheiros == None:
#     df_filtro = dados[ (dados["Dias_Anuncio"].between(qt_min, qt_max)) & (dados["VL_Aluguel"].between(vl_min, vl_max)) & (dados["Quartos"] == qtd_quartos)] 
# else:
#     df_filtro = dados[ (dados["Dias_Anuncio"].between(qt_min, qt_max)) & (dados["VL_Aluguel"].between(vl_min, vl_max)) & (dados["Quartos"] == qtd_quartos) & (dados["Banheiros"] == qtd_banheiros)]



# if piscina:
#     df_filtro = df_filtro[(df_filtro["Piscina"] == 'Sim')]

# if academia:
#     df_filtro = df_filtro[(df_filtro["Academia"] == 'Sim')]    

# if estacionamento:
#     df_filtro = df_filtro[(df_filtro["Estacionamento"] == 'Sim')]    

# if pet:
#     df_filtro = df_filtro[(df_filtro["Permite_Pets"] == 'Sim')]        


# # # Gerando um DataFrame para exibição do Mapa
# df_localizacao = df_filtro.copy()
# df_localizacao = df_localizacao.dropna(subset=['Latitude','Longitude'])
# df_localizacao['lat_lon'] = df_localizacao['Latitude'].astype(str) + ' - ' + df_localizacao['Longitude'].astype(str)
# df_localizacao = df_localizacao.groupby(['Latitude','Longitude','lat_lon']).size().reset_index()
# df_localizacao.columns = ['Latitude','Longitude','Lat_Lon','Qtd_Imoveis']
# df_localizacao = df_localizacao.loc[(df_localizacao['Qtd_Imoveis'] > 0)]
# latitude = df_localizacao.Latitude.values
# longitude = df_localizacao.Longitude.values

# # # Coordenadas EUA
# mapa = folium.Map(location = [37.090240, -95.712891], zoom_start = 5)

# # # Coordenadas Texas - EUA
# coordenadas_texas = [29.4337,-94.8927]
# mapa = folium.Map(location = coordenadas_texas, zoom_start = 5)
# Fullscreen().add_to(mapa)

# for lat, lon in zip(latitude,longitude):
#     folium.Marker(location=[lat,lon]).add_to(mapa)



# # # Gerando as informações na tela
# st.write('Total de imóveis: ', df_filtro.shape[0] )


# # # Criando as colunas do Dashboard
# col1, col2 = st.columns(2, gap='small')
# col3, col4 = st.columns(2, gap='small')


# # # Exibindo os dados nas colunas criadas...
# with col1:    
#     st.subheader('Informações Analíticas')
#     st.dataframe(df_filtro.set_index(df_filtro.columns[0]), width= 720, height=420)

# with col2:    
#     st.subheader('Mapa demonstrando a distribuição dos imóveis')
#     st_folium(mapa, width=650, height=420)

# with col3:    
#     st.subheader('Relação entre o valor do aluguel x tamanho do imóvel')    
#     fig_tamanho = px.scatter(df_filtro, x = "Tamanho", y = "VL_Aluguel")
#     col3.plotly_chart(fig_tamanho, width=650, height=420)

# with col4:    
#     st.subheader('Valor dos imóveis por imobiliária')    
#     fig_valor = px.bar(df_filtro, x = "Imobiliaria", y = "VL_Aluguel")
#     col4.plotly_chart(fig_valor, width=720, height=420)   


#Melhoria do código com uso de cache e otimização dos filtros
# Caso ainda não tenha instalado, abra o terminal e digite:
# pip install streamlit
# pip install streamlit_folium
# Documentação oficial da ferramenta: https://streamlit.io/

# Importando os pacotes
import streamlit as st
import pandas as pd
import folium
from folium import plugins
from folium.plugins import Fullscreen
from streamlit_folium import st_folium
import plotly.express as px

# Configurando o layout da página
st.set_page_config(page_title="Análise de Aluguéis", layout='wide')

# Configurando o título da página
st.title("Dashboard de Análise de Aluguéis de Imóveis nos EUA")
st.write("---")

# Função para carregar dados com cache para otimizar o desempenho
@st.cache_data
def carregar_dados():
    return pd.read_csv('dados_tratados.csv', delimiter=',', encoding='ISO-8859-1')

# Carregando os dados
dados = carregar_dados()

# Variáveis para utilizar nos controles da Sidebar
dias_min = dados["Dias_Anuncio"].min()
dias_max = dados["Dias_Anuncio"].max()
aluguel_min = dados["VL_Aluguel"].min()
aluguel_max = dados["VL_Aluguel"].max()

# Variáveis para o Slider de Dias de Anúncio
qt_min, qt_max = st.sidebar.slider('Dias de Anúncio', min_value=dias_min, max_value=dias_max, value=(dias_min, dias_max), help="Selecione o intervalo de dias em que o anúncio está ativo.")

# Variáveis para o Slider de Valor de Aluguel
vl_min, vl_max = st.sidebar.slider('Valor do Aluguel', min_value=aluguel_min, max_value=aluguel_max, value=(aluguel_min, aluguel_max), help="Selecione o intervalo de valores de aluguel.")

# Variáveis para a quantidade de Quartos e Banheiros
qtd_quartos = st.sidebar.selectbox("Quartos", dados["Quartos"].astype(int).sort_values().unique(), index=None, placeholder="Selecione...", help="Escolha o número de quartos.")
qtd_banheiros = st.sidebar.selectbox("Banheiros", dados["Banheiros"].astype(int).unique(), index=None, placeholder="Selecione...", help="Escolha o número de banheiros.")

# Checkbox para filtros adicionais
piscina = st.sidebar.checkbox("Com Piscina")
academia = st.sidebar.checkbox("Com Academia")
estacionamento = st.sidebar.checkbox("Com Estacionamento")
pet = st.sidebar.checkbox("Permite Pet")

# Aplicando os filtros no DataFrame para exibição das informações
filtros = []

if qtd_quartos:
    filtros.append(dados["Quartos"] == qtd_quartos)
if qtd_banheiros:
    filtros.append(dados["Banheiros"] == qtd_banheiros)
if piscina:
    filtros.append(dados["Piscina"] == 'Sim')
if academia:
    filtros.append(dados["Academia"] == 'Sim')
if estacionamento:
    filtros.append(dados["Estacionamento"] == 'Sim')
if pet:
    filtros.append(dados["Permite_Pets"] == 'Sim')

# Verificando se existem filtros para concatenar
if filtros:
    # Aplica os filtros apenas se a lista não estiver vazia
    df_filtro = dados[(dados["Dias_Anuncio"].between(qt_min, qt_max)) & (dados["VL_Aluguel"].between(vl_min, vl_max)) & pd.concat(filtros, axis=1).all(axis=1)]
else:
    # Caso não haja filtros, apenas filtra pelos parâmetros de dias e aluguel
    df_filtro = dados[(dados["Dias_Anuncio"].between(qt_min, qt_max)) & (dados["VL_Aluguel"].between(vl_min, vl_max))]

# Verificando dados de localização e tratando valores nulos
df_localizacao = df_filtro.dropna(subset=['Latitude', 'Longitude'])
df_localizacao['lat_lon'] = df_localizacao['Latitude'].astype(str) + ' - ' + df_localizacao['Longitude'].astype(str)
df_localizacao = df_localizacao.groupby(['Latitude', 'Longitude', 'lat_lon']).size().reset_index()
df_localizacao.columns = ['Latitude', 'Longitude', 'Lat_Lon', 'Qtd_Imoveis']
df_localizacao = df_localizacao.loc[(df_localizacao['Qtd_Imoveis'] > 0)]

# Coordenadas para o mapa
latitude = df_localizacao.Latitude.values
longitude = df_localizacao.Longitude.values
mapa = folium.Map(location=[37.090240, -95.712891], zoom_start=5)

# Adicionando Fullscreen no mapa
Fullscreen().add_to(mapa)

# Adicionando marcadores no mapa
for lat, lon in zip(latitude, longitude):
    folium.Marker(location=[lat, lon]).add_to(mapa)

# Gerando as informações na tela
st.write('Total de imóveis: ', df_filtro.shape[0])

# Criando as colunas do Dashboard
col1, col2 = st.columns(2, gap='small')
col3, col4 = st.columns(2, gap='small')

# Exibindo os dados nas colunas criadas...
with col1:    
    st.subheader('Informações Analíticas')
    st.dataframe(df_filtro.set_index(df_filtro.columns[0]), width=720, height=420)

with col2:    
    st.subheader('Mapa demonstrando a distribuição dos imóveis')
    st_folium(mapa, width=650, height=420)

with col3:    
    st.subheader('Relação entre o valor do aluguel x tamanho do imóvel')    
    fig_tamanho = px.scatter(df_filtro, x="Tamanho", y="VL_Aluguel", title="Relação entre Valor do Aluguel e Tamanho do Imóvel")
    col3.plotly_chart(fig_tamanho, width=650, height=420)

with col4:    
    st.subheader('Valor dos imóveis por imobiliária')    
    fig_valor = px.bar(df_filtro, x="Imobiliaria", y="VL_Aluguel", title="Valor dos Imóveis por Imobiliária")
    col4.plotly_chart(fig_valor, width=720, height=420)

# Dashboard de Análise de Aluguéis de Imóveis nos EUA

## 📋 Descrição do Projeto

Este é um projeto de dashboarding interativo desenvolvido com Streamlit que permite analisar dados de aluguéis de imóveis nos Estados Unidos. A aplicação fornece visualizações dinâmicas e filtros interativos para explorar informações sobre imóveis, incluindo localização geográfica, valores de aluguel, características dos imóveis e comodidades disponíveis.

## ✨ Funcionalidades Principais

- **Filtros Interativos na Sidebar:**
  - Filtro por dias de anúncio (slider)
  - Filtro por valor de aluguel (slider)
  - Seleção de quantidade de quartos
  - Seleção de quantidade de banheiros
  - Checkboxes para amenidades: Piscina, Academia, Estacionamento, Permite Pets

- **Visualizações e Análises:**
  - Tabela de dados detalhados dos imóveis filtrados
  - Mapa interativo com localização dos imóveis (Folium)
  - Gráfico de dispersão: Relação entre tamanho do imóvel x valor do aluguel
  - Gráfico de barras: Valor dos imóveis por imobiliária
  - Contador de total de imóveis

- **Recursos do Mapa:**
  - Visualização em mapa com zoom para a região do Texas
  - Marcadores de localização dos imóveis
  - Fullscreen para expansão do mapa
  - Coordenadas geográficas precisas

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Versão | Propósito |
|-----------|--------|----------|
| Streamlit | Latest | Framework web para dashboard interativo |
| Pandas | Latest | Manipulação e análise de dados |
| Folium | Latest | Criação de mapas interativos |
| Streamlit-Folium | Latest | Integração do Folium com Streamlit |
| Plotly Express | Latest | Gráficos interativos e responsivos |

## 📁 Estrutura do Projeto

```
ProjetoAppDeEntrega/
├── app.py                      # Arquivo principal da aplicação
├── dados_tratados.csv          # Dados processados para análise
├── dados_tratados_total.csv    # Dataset completo
├── requirements.txt            # Dependências do projeto
├── README.md                   # Este arquivo
└── .streamlit/
    └── config.toml            # Configurações do Streamlit
```

## 🚀 Como Executar

### Pré-requisitos
- Python 3.7+
- pip (gerenciador de pacotes Python)

### Instalação

1. **Clone ou navegue até o diretório do projeto:**
   ```bash
   cd ProjetoAppDeEntrega
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

   Ou instale manualmente:
   ```bash
   pip install streamlit
   pip install streamlit-folium
   pip install folium
   pip install plotly
   pip install pandas
   ```

### Execução

Execute a aplicação com o comando:
```bash
streamlit run app.py
```

A aplicação abrirá automaticamente no seu navegador padrão em `http://localhost:8501`

## 📊 Dados Utilizados

- **Arquivo Principal:** `dados_tratados.csv`
- **Backup Completo:** `dados_tratados_total.csv`

### Colunas de Dados:
- `Dias_Anuncio`: Número de dias que o imóvel está anunciado
- `VL_Aluguel`: Valor do aluguel mensal
- `Quartos`: Quantidade de quartos
- `Banheiros`: Quantidade de banheiros
- `Tamanho`: Área do imóvel em pés quadrados
- `Latitude`: Coordenada de latitude
- `Longitude`: Coordenada de longitude
- `Imobiliaria`: Imobiliária responsável
- `Piscina`: Se possui piscina (Sim/Não)
- `Academia`: Se possui academia (Sim/Não)
- `Estacionamento`: Se possui estacionamento (Sim/Não)
- `Permite_Pets`: Se permite animais de estimação (Sim/Não)

## 📈 Fluxo de Funcionamento

1. Carregamento dos dados de `dados_tratados.csv`
2. Extração dos valores mínimos e máximos das colunas numéricas
3. Aplicação de filtros baseados nas seleções do usuário
4. Processamento de coordenadas para o mapa
5. Renderização de:
   - Tabela com dados filtrados
   - Mapa interativo com marcadores
   - Gráficos de análise (scatter e bar)

## ⚙️ Configurações do Streamlit

A pasta `.streamlit/` contém o arquivo `config.toml` para personalizar a aparência e comportamento da aplicação. Você pode:
- Alterar tema (light/dark)
- Configurar largura máxima da página
- Personalizar cores e fontes
- Ajustar comportamento de upload

## 🔍 Filtros e Análises

### Filtros Disponíveis:
- **Dias de Anúncio:** Range slider de valor mínimo até máximo
- **Valor de Aluguel:** Range slider de valor mínimo até máximo
- **Quantidade de Quartos:** Dropdown com opções únicas dos dados
- **Quantidade de Banheiros:** Dropdown com opções únicas dos dados
- **Amenidades:** Checkboxes para filtrar por características adicionais

## 💡 Dicas de Uso

1. Use os filtros da sidebar para refinar sua busca
2. Passe o mouse sobre os gráficos para ver informações detalhadas
3. Use o botão de fullscreen no mapa para melhor visualização
4. A tabela pode ser rolada horizontalmente para ver todas as colunas

## 📝 Configurações Recomendadas

Para melhor experiência, execute a aplicação em modo wide layout (o projeto já está configurado para isso):
```bash
streamlit run app.py --logger.level=warning
```

## 🐛 Troubleshooting

**Problema:** "ModuleNotFoundError: No module named 'streamlit'"
- **Solução:** Instale as dependências: `pip install -r requirements.txt`

**Problema:** Erro de encoding ao carregar CSV
- **Solução:** O arquivo já está configurado com encoding ISO-8859-1

**Problema:** Mapa não carrega
- **Solução:** Verifique se as colunas Latitude e Longitude existem e possuem valores válidos

## 📞 Informações Adicionais

- **Documentação Streamlit:** https://streamlit.io/
- **Documentação Folium:** https://python-visualization.github.io/folium/
- **Documentação Plotly:** https://plotly.com/python/

## 📄 Licença

Este projeto foi desenvolvido como parte do módulo de Machine Learning do curso Transformation Data Science.

---

**Última atualização:** Fevereiro 2026

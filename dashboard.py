import pandas as pd
import plotly.express as px
import webbrowser
import os

# Simulação de dados anuais da Petrobras
dados = pd.DataFrame({
    "Ano": [2021, 2022, 2023, 2024],
    "Receita (R$ bilhões)": [452, 591, 627, 605],
    "Lucro Líquido (R$ bilhões)": [106, 188, 124, 95],
    "Produção (milhões barris/dia)": [2.1, 2.2, 2.3, 2.4],
    "Emissões CO2 (milhões ton)": [60, 57, 54, 51]
})

# Gráfico 1: Receita
fig1 = px.bar(dados, x="Ano", y="Receita (R$ bilhões)", title="📊 Receita Líquida por Ano", text_auto=True)

# Gráfico 2: Lucro Líquido
fig2 = px.line(dados, x="Ano", y="Lucro Líquido (R$ bilhões)", title="💰 Lucro Líquido por Ano", markers=True)

# Gráfico 3: Produção de Petróleo
fig3 = px.area(dados, x="Ano", y="Produção (milhões barris/dia)", title="🛢️ Produção de Petróleo")

# Gráfico 4: Emissões de CO2
fig4 = px.bar(dados, x="Ano", y="Emissões CO2 (milhões ton)", title="🌱 Emissões de CO₂", color="Emissões CO2 (milhões ton)")

# --- Consolidação em um único arquivo HTML ---

dashboard_filename = "dashboard.html"

with open(dashboard_filename, "w", encoding="utf-8") as f:
    f.write("<html><head><title>Dashboard Petrobras</title></head><body>\n")
    f.write("<h1 style='font-family: sans-serif;'>Dashboard de Análise da Petrobras</h1>\n")
    
    # Inclui o JS do Plotly apenas no primeiro gráfico para otimizar o arquivo
    f.write(fig1.to_html(full_html=False, include_plotlyjs='cdn'))
    f.write(fig2.to_html(full_html=False, include_plotlyjs=False))
    f.write(fig3.to_html(full_html=False, include_plotlyjs=False))
    f.write(fig4.to_html(full_html=False, include_plotlyjs=False))
    
    f.write("\n</body></html>")

# Abrir o arquivo HTML gerado no navegador
webbrowser.open("file://" + os.path.abspath(dashboard_filename))

print(f"Dashboard gerado e salvo como '{dashboard_filename}'. Abrindo no navegador...")
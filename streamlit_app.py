import streamlit as st

st.set_page_config(
    page_title="Marcos Cunha | Projeto DIO",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Minha Participação no Projeto DIO")

st.subheader("Desafio Open Source")

st.write("""
Olá! Meu nome é Marcos Cunha.

Este espaço apresenta minha participação
em um projeto educacional da DIO.

Durante o desafio, realizei um fork do
repositório original e fiz uma contribuição
ao projeto.

Esta experiência faz parte da minha
jornada de aprendizado em tecnologia,
programação e desenvolvimento open source.
""")

st.divider()

st.header("📚 Sobre o Projeto")

st.write("""
O projeto está disponível no GitHub.

Nele estão os arquivos e as alterações
realizadas durante minha participação.
""")

st.divider()

st.header("🐍 Tecnologias")

st.write("""
- Git
- GitHub
- Jupyter Notebook
- Python
- Streamlit
""")

st.divider()

st.header("🔗 Acesse minha contribuição")

st.link_button(
    "Visualizar projeto no GitHub",
    "https://github.com/marcos-cunha-PE/dio-lab-open-source"
)

st.divider()

st.success(
    "Obrigado por conhecer minha participação no projeto DIO!"
)

# cavhome
# Sistema de Gestão de Estoque CavHome

O **Sistema de Gestão de Estoque CavHome** é uma aplicação desktop desenvolvida em Python, criada para oferecer uma solução prática e eficiente no controle de inventário e acompanhamento de lucratividade comercial.

Este é um **projeto didático**, estruturado como um modelo flexível que pode ser adaptado para qualquer tipo de comércio (varejo, depósitos, papelarias, etc.) ou necessidade de controle pessoal.

## 🚀 Funcionalidades Principais

* **Gestão de Inventário:** Controle centralizado de produtos com atualização automática de quantidades.
* **Cálculo de Lucratividade:** Cálculo automático do lucro por item e exibição do **Lucro Total Acumulado** em tempo real.
* **Auditoria de Vendas:** Histórico detalhado de todas as transações realizadas, com data e hora.
* **Importação Dinâmica:** Função de importação via CSV, facilitando a atualização de estoques e novos produtos sem perder dados existentes.
* **Interface Moderna:** Desenvolvida com `customtkinter`, proporcionando uma experiência de usuário limpa e intuitiva.

## 🛠 Especificações Técnicas

O sistema utiliza arquitetura local, garantindo agilidade e ausência de dependência de servidores externos:

* **Linguagem:** Python 3.x
* **Interface:** `customtkinter`
* **Banco de Dados:** `sqlite3` (Armazenamento local em `estoque_loja.db`)
* **Manipulação de Dados:** `pandas` (Processamento de arquivos CSV)

## 📋 Guia de Uso

1. **Requisitos:** Tenha o Python instalado e instale as bibliotecas necessárias:
   ```bash
   pip install customtkinter pandas
   Execução:

Bash
python sistema_estoque.py
Primeiros Passos: Ao abrir o sistema pela primeira vez, utilize o botão "Importar CSV" para carregar seus produtos. O arquivo CSV deve conter as colunas: cod.prod, descrição, qtde, v-unitario e v-total.

Nota: Este sistema é um modelo base. Sinta-se à vontade para realizar um fork e personalizá-lo com funcionalidades adicionais, como leitores de código de barras, geração de relatórios PDF ou sistemas de permissão de acesso.

🤝 Contribuições
Sinta-se à vontade para sugerir melhorias, abrir issues ou enviar pull requests. Este projeto visa o aprendizado contínuo e a automação comercial descomplicada.

Desenvolvido como projeto de automação comercial e aprendizado de programação.

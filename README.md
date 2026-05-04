# 🗓️ Agenda Inteligente

> Sistema de gerenciamento de compromissos com interface gráfica moderna,
> desenvolvido 100% em Python puro — sem instalar nada além do Python.



![Python](https://img.shields.io/badge/Python-3.14.3-3776AB?style=for-the-badge&logo=python&logoColor=white)




![Tkinter](https://img.shields.io/badge/Interface-Tkinter-00C9A7?style=for-the-badge)




![JSON](https://img.shields.io/badge/Banco%20de%20Dados-JSON-FFD166?style=for-the-badge)




![Status](https://img.shields.io/badge/Status-Concluído-00C9A7?style=for-the-badge)



---

## 💡 Sobre o projeto

A **Agenda Inteligente** nasceu da necessidade real de organizar compromissos do
dia a dia — consultas, exames, reuniões e tarefas pessoais — de forma simples e visual.

O sistema possui interface gráfica com tema escuro, filtros por status e prioridade,
busca em tempo real e salvamento automático dos dados. Nenhuma biblioteca externa
é necessária: tudo foi construído com recursos nativos do Python.

---

## ✨ Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| ➕ Adicionar | Cria compromissos com título, data, hora, local, categoria e prioridade |
| ✏️ Editar | Edita qualquer compromisso com um clique |
| ✅ Concluir | Marca compromissos como concluídos |
| ❌ Cancelar | Cancela compromissos sem excluí-los do histórico |
| 🗑️ Excluir | Remove compromissos definitivamente |
| 🔍 Busca | Busca em tempo real por título, local ou categoria |
| 🎯 Filtros | Filtra por status e por prioridade (Alta, Média, Baixa) |
| 📊 Contador | Rodapé com resumo: total, pendentes e compromissos do dia |
| 💾 Auto-save | Dados salvos automaticamente a cada ação, sem precisar clicar em nada |

---

## 🚀 Como executar

**Pré-requisito:** Python 3.8 ou superior instalado.

```bash
# Clone o repositório
git clone https://github.com/marialuisa-porfirio/agenda-inteligente.git

# Entre na pasta
cd agenda-inteligente

# Execute
python agenda_inteligente.py <- Ou a janela da aplicação abrirá automaticamente, sem precisar executar nada.

🗂️ Estrutura do projeto

agenda_inteligente/
├── agenda_inteligente.py   # Código principal
├── README.md               # Documentação
└── dados/
    └── agenda.json         # Dados salvos automaticamente

🔍 *Como o código funciona:*
O projeto é dividido em três partes principais:
- Banco de dados
Os compromissos são salvos em um arquivo agenda.json dentro da pasta dados/.
Toda vez que o usuário adiciona, edita ou exclui um compromisso, o arquivo é atualizado automaticamente. Não há banco de dados externo — apenas Python e JSON.
- Interface gráfica
A interface foi construída com Tkinter, biblioteca nativa do Python.
A tela é dividida em barra lateral (filtros) e área principal (lista de compromissos).
Cada compromisso é exibido como um card com barra colorida indicando a prioridade.
- Lógica de filtragem e busca
Os filtros por status e prioridade funcionam em conjunto com a busca por texto.
Tudo é recalculado em tempo real a cada interação, sem necessidade de recarregar
a tela manualmente.
🛠️ Tecnologias:
- Python 3.14.3
- Tkinter — interface gráfica (nativo do Python)
- JSON — armazenamento de dados (nativo do Python)
Zero dependências externas. Funciona em Windows, Linux e macOS.
📚 Conceitos aplicados:
- Programação Orientada a Objetos
- Criação de interfaces gráficas com Tkinter
- Persistência de dados com JSON
- Organização em classes e funções reutilizáveis
- Filtragem, busca e ordenação de dados
- Tratamento de exceções

_Desenvolvido por Maria Luisa Pinto Porfírio._
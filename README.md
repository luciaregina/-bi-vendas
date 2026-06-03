  BI Dashboard — Análise de Vendas E-commerce 2024

> Projeto de Business Intelligence com Python e Dashboard Web interativo.
> Desenvolvido como projeto de portfólio para processo seletivo de estágio em Dados/BI.

---

  Preview

O dashboard interativo permite filtrar por **categoria**, **canal de venda** e **região**, atualizando todos os KPIs e gráficos em tempo real.

 Métricas exibidas
| KPI | Descrição |
|-----|-----------|
| Receita Total | Soma da receita dos pedidos entregues |
| Total de Pedidos | Contagem de todos os registros |
| Ticket Médio | Receita média por pedido entregue |
| Taxa de Conversão | % de pedidos com status "Entregue" |
| Cancelamentos | Total de pedidos cancelados |

 Visualizações
-  Receita Mensal (linha do tempo)
-  Receita por Categoria
-  Receita por Região
-  Pedidos por Canal de Venda
-  Distribuição de Status
-  Top 10 Produtos
-  Tabela detalhada dos últimos pedidos

---

 Estrutura do Projeto

```
bi-vendas/
├── data/
│   ├── gerar_dados.py     // Script para gerar o dataset sintético
│   └── vendas.csv         // Dataset: 2.000 pedidos simulados
├── dashboard/
│   └── index.html         // Dashboard web interativo (sem dependências externas)
├── assets/                // Gráficos estáticos gerados pelo Python
│   ├── receita_mensal.png
│   ├── receita_categoria.png
│   ├── canal.png
│   ├── top_produtos.png
│   └── receita_regiao.png
├── analise.py             // Análise exploratória com Pandas + Matplotlib
├── requirements.txt       // Dependências Python
└── README.md
```

---

  Como executar

 Pré-requisitos
- Python 3.8+
- pip

 1. Clone o repositório
```bash
git clone https://github.com/SEU_USUARIO/bi-vendas.git
cd bi-vendas
```

 2. Instale as dependências Python
```bash
pip install -r requirements.txt
```

 3. Gere o dataset
```bash
python data/gerar_dados.py
```

 4. Execute a análise Python (gera gráficos em `assets/`)
```bash
python analise.py
```

 5. Abra o dashboard web
Abra o arquivo `dashboard/index.html` diretamente no navegador. Não precisa de servidor!

---

  Tecnologias utilizadas

| Ferramenta | Uso |
|------------|-----|
| **Python 3** | Geração de dados e análise exploratória |
| **Pandas** | Manipulação e agregação de dados |
| **Matplotlib** | Geração de gráficos estáticos |
| **NumPy** | Geração de dados sintéticos |
| **HTML + CSS + JavaScript** | Dashboard web interativo |
| **Chart.js** | Biblioteca de gráficos no dashboard |

---

  Dataset

O dataset `vendas.csv` contém **2.000 pedidos simulados** com as seguintes colunas:

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `data` | date | Data do pedido (2024) |
| `produto` | string | Nome do produto |
| `categoria` | string | Categoria do produto |
| `preco_unitario` | float | Preço unitário (R$) |
| `quantidade` | int | Quantidade comprada |
| `desconto_pct` | int | Desconto aplicado (%) |
| `receita` | float | Receita líquida do pedido |
| `regiao` | string | Região do Brasil |
| `canal` | string | Canal de venda |
| `status` | string | Status: Entregue / Cancelado / Devolvido |

---

  Author
  
  Regina Lucia

Developed as a data analytics and business intelligence portfolio project, showcasing Python, data visualization, and dashboard development skills.

---
Project Purpose

This project was developed to demonstrate practical skills in data analysis, business intelligence, data visualization, and dashboard development using Python.



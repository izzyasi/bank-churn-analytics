# Bank Churn Analytics

## Sobre o projeto
Este projeto tem como objetivo realizar a previsão de Churn (evasão) de clientes bancários, utilizando técnicas de Machine Learning para identificar perfis com alta probabilidade de cancelamento de cartão de crédito. A solução serve como ferramenta de apoio à decisão, permitindo que as equipes de retenção atuem de forma preventiva.

## Tecnologias
- Python 3.x
- Pandas e Numpy (Manipulação de dados)
- Scikit-Learn (Modelagem estatística)
- Seaborn e Matplotlib (Análise visual)
- Streamlit (Interface de dashboard)

## Acesso ao dashboard
O modelo foi implantado e pode ser testado em tempo real através do link abaixo:

[[Streamlit](https://digitalchurn-analytics.streamlit.app/)]

## Comparativo de modelos
A experimentação incluiu quatro abordagens distintas para balancear precisão e sensibilidade. O Gradient Boosting apresentou o melhor desempenho geral:

| Modelo | Acurácia | F1-Score (Classe Churn) |
| :--- | :--- | :--- |
| Regressão Logística | 89.44% | 0.60 |
| Árvore de Decisão | 93.83% | 0.81 |
| Random Forest | 95.80% | 0.86 |
| **Gradient Boosting** | **96.20%** | **0.87** |

## Estrutura do repositório
- `app.py`: Interface principal do dashboard.
- `modelo_churn_final.pkl`: Modelo Gradient Boosting serializado.
- `colunas_projeto.pkl`: Mapeamento das variáveis para garantir integridade.
- `notebooks/`: Análise exploratória e experimentos de modelagem.
- `requirements.txt`: Dependências do projeto.
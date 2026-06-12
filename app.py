import streamlit as st
import joblib
import pandas as pd

model = joblib.load('modelo_churn_final.pkl')
colunas = joblib.load('colunas_projeto.pkl')

st.title("Dashboard de Previsão de Churn")
st.write("Insira os dados do cliente para prever o risco de cancelamento.")


customer_age = st.number_input("Idade do Cliente", min_value=18, max_value=100, value=30)

dependent_count = st.number_input("Número de Dependentes", min_value=0, max_value=10, value=0)

edu_map = {"Unknown": 0, "Uneducated": 1, "High School": 2, "College": 3, "Graduate": 4, "Post-Graduate": 5, "Doctorate": 6}
edu_escolha = st.selectbox("Nível de Escolaridade", list(edu_map.keys()))
education_level = edu_map[edu_escolha]

inc_map = {"Unknown": 0, "Less than $40K": 1, "$40K - $60K": 2, "$60K - $80K": 3, "$80K - $120K": 4, "$120K +": 5}
inc_escolha = st.selectbox("Faixa de Renda", list(inc_map.keys()))
income_category = inc_map[inc_escolha]

card_map = {"Blue": 0, "Silver": 1, "Gold": 2, "Platinum": 3}
card_escolha = st.selectbox("Tipo de Cartão", list(card_map.keys()))
card_category = card_map[card_escolha]

months_on_book = st.number_input("Meses de Relacionamento", min_value=0, max_value=100, value=36)

total_relationship_count = st.number_input("Qtd. de Produtos no Banco", min_value=1, max_value=10, value=3)

months_inactive_12_mon = st.number_input("Meses Inativo (últimos 12 meses)", min_value=0, max_value=12, value=1)

contacts_count_12_mon = st.number_input("Contatos (últimos 12 meses)", min_value=0, max_value=10, value=2)

credit_limit = st.number_input("Limite de Crédito", min_value=0.0, value=5000.0)

total_revolving_bal = st.number_input("Saldo Rotativo", min_value=0.0, value=1000.0)

avg_open_to_buy = st.number_input("Limite Disponível", min_value=0.0, value=4000.0)

total_amt_chng_q4_q1 = st.number_input("Mudança no Valor Transacionado (Q4/Q1)", min_value=0.0, value=1.0)

total_trans_amt = st.number_input("Valor Total de Transações (12 meses)", min_value=0.0, value=2500.0)

total_trans_ct = st.number_input("Quantidade Total de Transações (12 meses)", min_value=0, value=50)

total_ct_chng_q4_q1 = st.number_input("Mudança na Qtd. de Transações (Q4/Q1)", min_value=0.0, value=0.7)

avg_utilization_ratio = st.number_input("Taxa Média de Utilização do Cartão", min_value=0.0, max_value=1.0, value=0.2)

genero = st.selectbox("Gênero", ["Feminino", "Masculino"])
gender_m = 1 if genero == "Masculino" else 0

estado_civil = st.selectbox("Estado Civil", ["Casado", "Solteiro", "Desconhecido", "Divorciado"])
marital_status_married = 1 if estado_civil == "Casado" else 0
marital_status_single = 1 if estado_civil == "Solteiro" else 0
marital_status_unknown = 1 if estado_civil == "Desconhecido" else 0

if st.button("Prever Risco"):
    dados_usuario = pd.DataFrame({
        'Customer_Age': [customer_age],
        'Dependent_count': [dependent_count],
        'Education_Level': [education_level],
        'Income_Category': [income_category],
        'Card_Category': [card_category],
        'Months_on_book': [months_on_book],
        'Total_Relationship_Count': [total_relationship_count],
        'Months_Inactive_12_mon': [months_inactive_12_mon],
        'Contacts_Count_12_mon': [contacts_count_12_mon],
        'Credit_Limit': [credit_limit],
        'Total_Revolving_Bal': [total_revolving_bal],
        'Avg_Open_To_Buy': [avg_open_to_buy],
        'Total_Amt_Chng_Q4_Q1': [total_amt_chng_q4_q1],
        'Total_Trans_Amt': [total_trans_amt],
        'Total_Trans_Ct': [total_trans_ct],
        'Total_Ct_Chng_Q4_Q1': [total_ct_chng_q4_q1],
        'Avg_Utilization_Ratio': [avg_utilization_ratio],
        'Gender_M': [gender_m],
        'Marital_Status_Married': [marital_status_married],
        'Marital_Status_Single': [marital_status_single],
        'Marital_Status_Unknown': [marital_status_unknown]
    })

    previsao = model.predict(dados_usuario)
    
    if previsao[0] == 1:
        st.error("⚠️ Alerta: Este cliente possui alto risco de Churn!")
    else:
        st.success("✅ Este cliente parece estar seguro.")
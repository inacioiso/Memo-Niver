from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import pandas as pd
from datetime import datetime
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

def enviar_email(nomes_aniversariantes, data_aniversariantes):
    # Fazer verificaçãod de erros

    EMAIL_REMETENTE = os.getenv("EMAIL_REMETENTE")
    SENHA_REMETENTE = os.getenv("SENHA_REMETENTE")

    if not SENHA_REMETENTE:
        print("Erro: variável SENHA_REMETENTE não encontrada.")
        return

    EMAIL_DESTINATARIO = os.getenv("EMAIL_DESTINATARIO")

    if not EMAIL_DESTINATARIO:
        print("Erro: variável EMAIL_DESTINATARIO não encontrada.")
        return
    
    date = datetime.now().strftime("%d/%m/%Y")

    message = "O(s) aniversariante(s) do dia " + date + " são:\n\n"

    for nome, data in zip(nomes_aniversariantes, data_aniversariantes):
        message += f"{nome} - {data.strftime('%d/%m/%Y')}\n"

    msg = MIMEMultipart()
    msg["Subject"] = "Aniversariante(s) do dia - " + date
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = EMAIL_DESTINATARIO
    msg.attach(MIMEText(message, "plain"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()

            server.login(EMAIL_REMETENTE, SENHA_REMETENTE)
            server.send_message(msg)

            print("Email enviado com sucesso!")
    except Exception as e:
        print(f"Erro ao enviar email: {e}")

def verificar_aniversariante_do_dia():
    df = pd.read_excel('teste.xlsx')

    hoje = datetime.now()
    dia_atual = hoje.day
    mes_atual = hoje.month

    nomes_aniversariantes = []
    data_aniversariantes = []

    for _ , linha in df.iterrows():
        data_nascimento = pd.to_datetime(linha['Data de Nascimento'], format='%d/%m/%Y',  errors='coerce')

        if pd.isna(data_nascimento):
            print(f"Data inválida: {linha['Data de Nascimento']} para {linha['Nome']}. Pulando para o próximo registro.")
            continue

        if data_nascimento.day == dia_atual and data_nascimento.month == mes_atual:
            nome = linha['Nome']

            print("Aniversariante do dia:", nome)
            nomes_aniversariantes.append(nome)
            data_aniversariantes.append(data_nascimento)
        else:
            print("Nenhum aniversariante encontrado para hoje.")


    if nomes_aniversariantes and data_aniversariantes:
        enviar_email(nomes_aniversariantes, data_aniversariantes)

if __name__ == "__main__":
    verificar_aniversariante_do_dia()
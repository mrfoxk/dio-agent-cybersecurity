"""
Laboratório de Teste de Segurança (AppSec) - DIO Agent
CENÁRIO SEGURO / MITIGADO: Autenticação protegida com Prepared Statements (Consultas Parametrizadas).

BOA PRÁTICA:
Elimina a vulnerabilidade de SQL Injection (CWE-89) garantindo que os dados inseridos
pelo usuário sejam tratados estritamente como parâmetros literais, e nunca interpretados
como instruções executáveis pela engine do banco de dados.
"""

import sqlite3


def init_db():
    """Cria banco em memória e popula com dados para teste de laboratório."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'Sup3rS3cr3tP@ss', 'administrator')")
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('alice', 'alice123', 'user')")
    conn.commit()
    return conn


def login_seguro(conn, username, password):
    """
    Função de login segura.
    CORREÇÃO: Utiliza Prepared Statements com placeholders '?'.
    O banco de dados separa a estrutura do comando SQL dos valores fornecidos.
    """
    cursor = conn.cursor()
    # Consulta parametrizada com placeholders (?):
    query = "SELECT id, username, role FROM users WHERE username = ? AND password = ?"
    print(f"\n[DEBUG] Consulta parametrizada enviada:")
    print(f"  --> Template: {query}")
    print(f"  --> Parâmetros seguros: username={repr(username)}, password={repr(password)}")

    cursor.execute(query, (username, password))
    user = cursor.fetchone()
    if user:
        print(f"[+] Autenticação BEM-SUCEDIDA! Usuário: {user[1]} | Cargo: {user[2]}")
        return True
    else:
        print("[-] Falha na autenticação: credenciais inválidas.")
        return False


if __name__ == "__main__":
    banco = init_db()
    print("=" * 60)
    print("   LABORATÓRIO LOCAL: Simulação de Login SEGURO (Mitigado)")
    print("=" * 60)

    # 1. Teste de login legítimo
    print("\n--- Teste 1: Login Legítimo ---")
    login_seguro(banco, "alice", "alice123")

    # 2. Teste com o mesmo payload que antes funcionava
    # O banco agora pesquisa literalmente pelo nome de usuário "admin' --", falhando com segurança.
    print("\n--- Teste 2: Tentativa de SQL Injection Bypass ---")
    payload_username = "admin' --"
    payload_password = "qualquer_senha"
    login_seguro(banco, payload_username, payload_password)

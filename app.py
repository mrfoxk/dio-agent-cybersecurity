"""
Laboratório de Teste de Segurança (AppSec) - DIO Agent
CENÁRIO VULNERÁVEL: Autenticação com SQL Injection via concatenação de strings.

AVISO DE SEGURANÇA:
Este script foi desenvolvido estritamente para fins educacionais e testes em laboratório local.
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
    # Usuário comum e usuário admin cadastrados
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'Sup3rS3cr3tP@ss', 'administrator')")
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('alice', 'alice123', 'user')")
    conn.commit()
    return conn


def login_vulneravel(conn, username, password):
    """
    Função de login vulnerável.
    FALHA: Concatena entradas do usuário diretamente na consulta SQL.
    CWE-89: SQL Injection.
    """
    cursor = conn.cursor()
    # Concatenação direta insegura:
    query = f"SELECT id, username, role FROM users WHERE username = '{username}' AND password = '{password}'"
    print(f"\n[DEBUG] Consulta executada no banco:")
    print(f"  --> {query}")

    try:
        cursor.execute(query)
        user = cursor.fetchone()
        if user:
            print(f"[+] Autenticação BEM-SUCEDIDA! Usuário: {user[1]} | Cargo: {user[2]}")
            return True
        else:
            print("[-] Falha na autenticação: credenciais inválidas.")
            return False
    except sqlite3.OperationalError as e:
        print(f"[!] Erro de sintaxe SQL retornado pelo banco: {e}")
        return False


if __name__ == "__main__":
    banco = init_db()
    print("=" * 60)
    print("   LABORATÓRIO LOCAL: Simulação de Login Vulnerável")
    print("=" * 60)

    # 1. Teste de login legítimo
    print("\n--- Teste 1: Login Legítimo ---")
    login_vulneravel(banco, "alice", "alice123")

    # 2. Teste de exploração didática (Bypass de autenticação)
    # Payload clássico: admin' --
    print("\n--- Teste 2: Exploração Didática (SQL Injection Bypass) ---")
    payload_username = "admin' --"
    payload_password = "qualquer_senha"
    login_vulneravel(banco, payload_username, payload_password)

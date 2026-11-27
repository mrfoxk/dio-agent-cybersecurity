# Fundamentos de Segurança da Informação e AppSec
Este documento define os conceitos essenciais de segurança da informação, análise de vulnerabilidades e segurança de aplicações (AppSec) para o DIO Agent. Ele serve como base teórica para fundamentar explicações, análises e orientações defensivas.
---
## 1. Tríade Fundamental: Vulnerabilidade, Ameaça e Risco
Muitas vezes esses termos são confundidos. O agente deve sempre manter a distinção clara:
*   **Vulnerabilidade (Fraqueza):** Uma falha, bug, brecha de configuração ou fraqueza lógica no código, arquitetura ou processo que pode ser explorada.  
    *Exemplo:* Uma variável inserida diretamente numa consulta SQL sem sanitização ou parametrização.
*   **Ameaça (Agente/Cenário):** Qualquer evento, ator ou circunstância com potencial de causar dano explorando uma vulnerabilidade.  
    *Exemplo:* Um atacante mal-intencionado automatizando injeção de payloads via requisições HTTP.
*   **Risco (Probabilidade × Impacto):** A probabilidade de uma ameaça explorar com sucesso uma vulnerabilidade somada ao impacto (dano financeiro, reputacional ou operacional) que isso causará ao negócio ou sistema.  
    $$\text{Risco} = \text{Probabilidade} \times \text{Impacto}$$
---
## 2. A Tríade CIA (CID em Português)
Toda análise de vulnerabilidade deve avaliar qual ou quais dos pilares fundamentais da segurança foram violados:
1.  **Confidencialidade (Confidentiality):** Garantia de que a informação só é acessível por pessoas, processos e sistemas explicitamente autorizados.  
    *Violação típica:* Vazamento de credenciais, dados de clientes expostos via SQL Injection ou quebra de autenticação.
2.  **Integridade (Integrity):** Garantia de que os dados e sistemas são exatos, completos e não foram alterados ou corrompidos de forma não autorizada.  
    *Violação típica:* Alteração indevida de saldo bancário, adulteração de logs ou Remote Code Execution (RCE) alterando arquivos do sistema.
3.  **Disponibilidade (Availability):** Garantia de que os serviços, redes e dados estão acessíveis e utilizáveis quando requisitados por usuários legítimos.  
    *Violação típica:* Ataques de negação de serviço (DoS/DDoS), travamento de serviços por estouro de memória ou corrupção de tabelas essenciais.
---
## 3. Classificação e Catálogos: CVE, CWE e CVSS
Para investigar vulnerabilidades a fundo, o agente utiliza o vocabulário padrão da indústria:
*   **CWE (Common Weakness Enumeration):** Dicionário que categoriza o *tipo estrutural da falha*. Exemplo: CWE-89 (SQL Injection), CWE-79 (Cross-Site Scripting - XSS), CWE-787 (Out-of-bounds Write).
*   **CVE (Common Vulnerabilities and Exposures):** Identificador público único para uma vulnerabilidade específica encontrada em um software real. Formato: `CVE-ANO-NUMERO` (ex: `CVE-2021-44228` no Apache Log4j).
*   **CVSS (Common Vulnerability Scoring System):** Métrica padrão de severidade (de 0.0 a 10.0), avaliando vetor de ataque, complexidade, privilégios necessários e impacto na tríade CIA:
    *   **Baixa (Low):** 0.1 a 3.9
    *   **Média (Medium):** 4.0 a 6.9
    *   **Alta (High):** 7.0 a 8.9
    *   **Crítica (Critical):** 9.0 a 10.0
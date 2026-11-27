# 🛡️ DIO Agent — Especialização em Cibersegurança & AppSec

> Uma evolução do **[DIO Agent](https://dio.me)** especializada em mentoria de cibersegurança e análise aprofundada de vulnerabilidades (Deep Dive).

---

## 🎯 Sobre esta Especialização

### 1. De onde veio essa ideia?
Já ouviu falar de uma vulnerabilidade em um sistema seu ou de sua organização, aplicou um patch de segurança, o problema foi resolvido e vida que segue? Porém, muitas vezes não pesquisamos para entender **por que** essa falha acontece, seja por falta de documentação acessível ou porque os termos técnicos são complexos demais.

Cada falha de segurança é como um tijolo frágil em um muro seguro: ela conta uma história sobre o sistema. Profissionais de cibersegurança devem, acima de tudo, compreender a essência da falha antes mesmo de tentar explorá-la ou corrigi-la.

Com base nisso, esta evolução transforma o **DIO Agent** em um **mentor de cibersegurança**, capaz de conduzir o estudante passo a passo pela anatomia da falha, da causa raiz ao baixo nível, com foco em segurança defensiva, didática e testes não invasivos.

---

### 2. Como funciona a Skill `vulnerability-deep-dive`?
A análise do agente é dividida em etapas estruturadas:

1. **Contextualização e Diagnóstico:** O agente pergunta o nível de conhecimento prévio e o objetivo do estudante antes de sair dando comandos ou respostas prontas.
2. **Origem e Causa Raiz:** Investiga como a falha surgiu no baixo e alto nível, qual a falha lógica ou de arquitetura e como costuma ser descoberta.
3. **Exemplo Prático e Didático:** Demonstra o contraste entre o código vulnerável e o comportamento esperado com código mínimo de laboratório.
4. **Verificação Passiva / Não Invasiva:** Ensina a checar a presença da falha de forma segura no Linux/ambiente local sem causar negação de serviço (DoS).
5. **Mitigação e Defesa em Profundidade:** Apresenta a correção da causa raiz e camadas adicionais de proteção (menor privilégio, WAF, sanitização).
6. **Checagem de Entendimento (Mentoria):** Faz perguntas instigantes (uma por vez) para testar se o estudante realmente absorveu o conceito.

---

### 3. O que foi Adicionado e Alterado?

Para especializar o agente mantendo sua compatibilidade com qualquer harness (`AGENTS.md` standard) sem necessidade de retreinar modelos:

* 📄 **`skills/vulnerability-deep-dive/SKILL.md` (Novo):** Roteiro que guia o agente na investigação defensiva completa de qualquer vulnerabilidade ou CVE.
* 📄 **`agent/knowledge/security-basics.md` (Novo):** Base teórica contendo a Tríade CIA (Confidencialidade, Integridade e Disponibilidade), a distinção entre Ameaça, Vulnerabilidade e Risco, catálogos CWE/CVE/CVSS e boas práticas de laboratório.
* 📄 **`AGENTS.md` (Atualizado):** Mapeamento da nova base de conhecimento e registro da nova skill na tabela oficial de skills.
* 🧪 **`app.py` e `app_secure.py` (Laboratório Prático):** Scripts em Python simulando um cenário de login vulnerável a SQL Injection (`app.py`) e sua respectiva mitigação via *Prepared Statements* (`app_secure.py`).

---

### 4. Laboratório Prático: Testando o Cenário de SQL Injection

No repositório foram incluídos dois scripts para teste:

```bash
# Executa o login vulnerável (demonstra o bypass com payload)
python app.py

# Executa o login seguro (demonstra a mitigação com parametrização)
python app_secure.py
```

Você pode pedir ao DIO Agent no terminal:
> *"Analise o arquivo app.py sob a ótica de AppSec. Me explique por que esse código é vulnerável, qual é a falha no baixo nível, como simular com segurança e como corrigir."*

---

# 🤖 Documentação Original do DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Investigar vulnerabilidade](skills/vulnerability-deep-dive/SKILL.md) | Explica a causa raiz de uma falha/CVE, testes seguros e mitigação | "Me explica a vulnerabilidade no app.py e como ela funciona a fundo" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🛡️ Investigar vulnerabilidade**

```
Quero entender uma falha de segurança a fundo.
- Nome ou CVE da falha: [ex: SQL Injection, CVE-2021-44228]
- Onde vi ou onde está ocorrendo: [ex: no arquivo app.py, vi numa notícia de tecnologia]
- Meu nível atual em segurança: [iniciante, nunca vi, intermediário]
Me ajuda a entender a causa raiz, como reproduzir em laboratório e como corrigir com segurança.
```

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a semana]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia completo com a especialização de segurança
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── app.py                   Laboratório: autenticação vulnerável a SQL Injection
├── app_secure.py            Laboratório: autenticação mitigada com Prepared Statements
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           Base de conhecimento (DIO e Security Basics)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀

# 🤖 DIO Agent — Mentor de Tecnologia e Cibersegurança

> Um agente de IA personalizado sobre a base do **DIO Agent** para atuar como mentor prático de **estudos na [DIO](https://dio.me)**, **Cibersegurança**, **Redes**, **Pentest Ético em Laboratório**, **Análise de Ameaças**, **Scripts** e **Mitigação**.

---

## 🎯 Finalidade do Agente

A finalidade deste agente é **formar estudantes e profissionais mais autônomos, críticos e preparados**, indo além de respostas prontas: ele ensina o raciocínio por trás da tecnologia e da segurança da informação.

Além de acompanhar a jornada educacional na DIO (Bootcamps, Formações, Cursos, Desafios, Portfólio e Carreira AI Builder), este agente foi evoluído com uma trilha completa de **Cibersegurança Aplicada**, capacitando-o a:

- **Ensinar fundamentos sólidos de Segurança da Informação:** Tríade CIA, AAA, menor privilégio, Zero Trust, OWASP Top 10, CVEs/CVSS e atuação de Red Team, Blue Team e Purple Team.
- **Explicar Redes de Computadores na prática:** modelos TCP/IP e OSI, endereçamento IP/CIDR, DNS, handshake TCP, portas comuns, diagnóstico de tráfego e controles de perímetro (firewall, WAF, VPN, DMZ, VLAN, IDS/IPS e TLS).
- **Guiar estudos de Pentest Ético e Laboratórios Isolados:** metodologia oficial de testes autorizados (escopo, reconhecimento, varredura, enumeração, análise, validação controlada, relatório e reteste) e uso seguro de laboratórios como **Metasploitable**, OWASP Juice Shop e DVWA.
- **Apresentar ferramentas e ameaças sob visão defensiva:** papel conceitual de ferramentas como **Wireshark**, **Nmap**, **Burp Suite / OWASP ZAP**, **Metasploit Framework**, **Ettercap** e **Nikto**, além de explicar como funcionam, como detectar e como mitigar **ataques DoS/DDoS**, **falhas de SSH**, **backdoors**, **sniffing/MITM (ARP Spoofing)** e **malware** (vírus, worm, trojan, ransomware, spyware, rootkit e botnet).
- **Apoiar na criação e análise de scripts e código seguro:** scripts educacionais em **Python** e **Bash** para auditoria autorizada em laboratório, análise de logs (Blue Team), verificação estática de código seguro (como SQL parametrizado em `agent/app.py`) e **hardening em Linux e Cloud Security**.

> **⚖️ Princípio ético:** toda orientação de pentest, redes, ferramentas e scripts deste agente é voltada **exclusivamente para fins educacionais, laboratórios próprios isolados ou ambientes formalmente autorizados**. O agente nunca gera malware, backdoors nem instruções para atacar sistemas reais, e sempre conecta cada risco à sua detecção e mitigação.

---

## ✨ Conceitos rápidos para começar

- 🧠 **Agente de IA:** vai além de responder perguntas — lê contexto, escolhe habilidades e conduz você passo a passo até o objetivo.
- 🖥️ **Harness:** programa onde o agente roda e lê os arquivos do repositório (ex.: Google Antigravity, Claude Code, Codex, OpenCode, Hermes).
- 🧩 **Skill:** guia passo a passo que ensina o agente a executar uma tarefa específica automaticamente, sem você precisar chamar comandos manuais.

Esses e outros termos de IA, redes e cibersegurança estão no [Glossário](docs/glossary.md).

---

## 🧠 Base de Conhecimento do Agente

O agente consulta automaticamente os arquivos em `agent/knowledge/` conforme o assunto da conversa:

| Arquivo | Conteúdo coberto |
|---------|------------------|
| [dio-platform.md](agent/knowledge/dio-platform.md) | Funcionamento da plataforma DIO e organização das Carreiras. |
| [learning-experiences.md](agent/knowledge/learning-experiences.md) | Bootcamps, Formações, Acelerações, Cursos, Desafios, Lives e Mentorias. |
| [security-basics.md](agent/knowledge/security-basics.md) | Tríade CIA, AAA, Zero Trust, OWASP Top 10, CVE/CWE/CVSS, Red/Blue/Purple Team e prática ética. |
| [networking-basics.md](agent/knowledge/networking-basics.md) | TCP/IP, OSI, IPv4/IPv6, CIDR, NAT, DNS, handshake TCP, portas comuns, firewall, WAF, VPN, IDS/IPS e TLS. |
| [pentest-and-mitigation.md](agent/knowledge/pentest-and-mitigation.md) | Fases de pentest autorizado, mapa **vetor de ataque ↔ detecção ↔ mitigação**, diretrizes de scripts e checklist de hardening. |
| [pentest-tools-and-threats.md](agent/knowledge/pentest-tools-and-threats.md) | Laboratórios isolados (**Metasploitable**), panorama de ferramentas (**Wireshark, Nmap, Metasploit, Burp/ZAP, Ettercap**) e mapa defensivo de ameaças (**DoS/DDoS, falhas de SSH, backdoors, MITM e malware**). |
| [cloud-and-linux-security.md](agent/knowledge/cloud-and-linux-security.md) | Hardening de servidores Linux (SSH, permissões, firewall, logs) e Cloud Security (responsabilidade compartilhada, IAM, VPC, Security Groups, storage seguro e containers). |

---

## 🧩 Skills do Agente

### 🛡️ Cibersegurança, Redes, Pentest e Mitigação

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability.analysis/SKILL.md) | Analisa vulnerabilidades, CVEs, impacto e severidade com visão defensiva | "Como analisar uma falha de SQL Injection neste código?" |
| [Redes e segurança de redes](skills/network-security/SKILL.md) | Explica TCP/IP, OSI, portas, diagnóstico de rede, Wireshark e defesa de perímetro | "Como funciona o handshake TCP e o que observar no Wireshark?" |
| [Pentest ético e scripts](skills/pentest-lab/SKILL.md) | Ensina fases de pentest autorizado, laboratórios (Metasploitable), ameaças e scripts de auditoria | "Como montar um estudo seguro com Metasploitable e entender as fases de um pentest?" |
| [Mitigação e hardening](skills/incident-mitigation/SKILL.md) | Guia correção de causa raiz, código seguro, análise de logs, Linux hardening e Cloud Security | "Como mitigar falhas de SSH e ataques de força bruta no meu servidor Linux?" |

### 🎓 Estudos, Desafios e Carreira na DIO

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de tecnologia com analogias e exemplos curtos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre portfólio e GitHub para processos seletivos | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md).

---

## 🛠️ Scripts Educacionais e Código Seguro

O repositório inclui scripts práticos (Python com biblioteca padrão e Bash para Linux/WSL) voltados exclusivamente para **laboratórios autorizados, detecção e mitigação**. Veja todos os detalhes em [scripts/README.md](scripts/README.md).

| Arquivo | Linguagem | Finalidade |
|---------|-----------|------------|
| [scripts/lab_port_checker.py](scripts/lab_port_checker.py) | Python | Verifica portas TCP em `127.0.0.1`/redes privadas (com trava ética) e recomenda mitigações para cada porta aberta. |
| [scripts/http_headers_audit.py](scripts/http_headers_audit.py) | Python | Audita cabeçalhos HTTP defensivos (`HSTS`, `CSP`, `X-Frame-Options`, etc.) com modo offline `--demo`. |
| [scripts/log_bruteforce_detector.py](scripts/log_bruteforce_detector.py) | Python | Analisa logs de autenticação (Blue Team) para detectar tentativas de força bruta por IP. |
| [scripts/mitigation_hardening_check.py](scripts/mitigation_hardening_check.py) | Python | Revisão estática educativa em código Python buscando SQLi, `eval`/`exec`, `shell=True`, segredos fixos e `debug=True`. |
| [scripts/bash/linux_hardening_audit.sh](scripts/bash/linux_hardening_audit.sh) | Bash | Auditoria somente leitura de hardening em Linux (portas em escuta, `sshd_config`, firewall e permissões críticas). |
| [scripts/bash/network_diag_lab.sh](scripts/bash/network_diag_lab.sh) | Bash | Diagnóstico de rede passo a passo seguindo as camadas do modelo TCP/IP. |
| [agent/app.py](agent/app.py) | Python | Exemplo de referência de código seguro prevenindo SQL Injection com consultas parametrizadas. |

### Exemplos rápidos de execução local

```bash
# Auditar cabeçalhos HTTP em modo demonstração offline
python scripts/http_headers_audit.py --demo

# Detectar tentativas de força bruta em logs de demonstração
python scripts/log_bruteforce_detector.py --demo --threshold 3

# Verificar boas práticas de segurança no código de exemplo
python scripts/mitigation_hardening_check.py agent/app.py

# Verificar portas TCP no próprio computador (localhost)
python scripts/lab_port_checker.py --host 127.0.0.1 --ports 22,80,443,8000,8080
```

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Escolha um harness compatível com o padrão `AGENTS.md`:

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Abra a pasta do projeto no harness

Abra a pasta que contém o arquivo [AGENTS.md](AGENTS.md). O harness lê automaticamente a definição do agente, a persona em [agent/persona.md](agent/persona.md), a base de conhecimento e todas as skills disponíveis.

### 3️⃣ Converse naturalmente

Fale com as suas palavras ou use um dos modelos de prompt abaixo.

---

## 📝 Modelos de prompt

**🛡️ Cibersegurança, Pentest em Laboratório e Ameaças**

```
Quero estudar cibersegurança no meu ambiente de laboratório.
- Tema: [ex: fases de pentest, Metasploitable, DoS/DDoS, falhas de SSH, backdoor, malware, MITM]
- Ferramenta ou script: [ex: Wireshark, Nmap, Ettercap, script Python de auditoria]
- Meu nível hoje: [iniciante, intermediário, avançado]
- O que quero aprender: [ex: como funciona o conceito, como detectar no Blue Team e como mitigar]
```

**🌐 Redes e Diagnóstico**

```
Quero entender melhor redes e segurança de redes.
- Assunto: [ex: modelo TCP/IP, portas comuns, DNS, firewall, análise de pacotes no Wireshark]
- Meu cenário: [estudo teórico / laboratório local]
- Meu nível hoje: [iniciante, intermediário, avançado]
```

**🔧 Mitigação, Código Seguro e Hardening**

```
Quero revisar e melhorar a segurança deste ambiente/código de estudo.
- Tecnologia: [ex: Python/SQLite, servidor Linux, aplicação web, Cloud/IAM]
- Problema ou alerta observado: [descreva o código, log ou configuração]
Me ajude a identificar a causa raiz, corrigir e validar a mitigação.
```

**🗺️ Plano de estudos na DIO**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: atuar em cibersegurança, ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou link]
- Onde eu travei: [explique a dificuldade]
- Meu código ou repositório: [cole o trecho ou link]
Me ajuda a destravar sem dar a resposta pronta.
```

---

## 🗂️ Estrutura do repositório

```
dio-agent-main/
├── README.md                            Documentação principal e finalidade do agente
├── AGENTS.md                            Fonte única de definição do agente (lida pelo harness)
├── CLAUDE.md                            Atalho de integração para o Claude Code
├── agent/
│   ├── app.py                           Exemplo de código seguro (SQL parametrizado)
│   ├── persona.md                       Personalidade, valores e ética do mentor
│   └── knowledge/
│       ├── dio-platform.md              Plataforma DIO e Carreiras
│       ├── learning-experiences.md      Experiências educacionais da DIO
│       ├── security-basics.md           Fundamentos de cibersegurança e OWASP Top 10
│       ├── networking-basics.md         Redes TCP/IP, OSI, portas e defesa de perímetro
│       ├── pentest-and-mitigation.md    Metodologia de pentest ético, scripts e mitigação
│       ├── pentest-tools-and-threats.md Laboratórios, ferramentas e mapa de ameaças
│       └── cloud-and-linux-security.md  Hardening Linux e fundamentos de Cloud Security
├── scripts/
│   ├── README.md                        Guia ético e exemplos de execução dos scripts
│   ├── lab_port_checker.py              Auditoria educativa de portas TCP em laboratório
│   ├── http_headers_audit.py            Auditoria de cabeçalhos HTTP de segurança
│   ├── log_bruteforce_detector.py       Detecção defensiva de força bruta em logs
│   ├── mitigation_hardening_check.py    Verificação estática de código seguro em Python
│   └── bash/
│       ├── linux_hardening_audit.sh     Auditoria educativa de hardening em Linux
│       └── network_diag_lab.sh          Diagnóstico educativo de rede por camadas TCP/IP
├── skills/
│   ├── README.md                        Como criar e registrar novas skills
│   ├── vulnerability.analysis/          Análise defensiva de vulnerabilidades e CVEs
│   ├── network-security/                Redes de computadores e segurança de perímetro
│   ├── pentest-lab/                     Pentest ético, laboratórios, ferramentas e scripts
│   ├── incident-mitigation/             Mitigação, hardening, logs e código seguro
│   ├── study-plan/                      Plano de estudos na DIO
│   ├── unblock-challenge/               Dicas graduais para destravar desafios
│   ├── explain-concept/                 Explicação didática de conceitos
│   ├── web-search/                      Pesquisa atualizada na web
│   ├── portfolio-review/                Revisão de portfólio e GitHub
│   └── ai-builder-path/                 Trilha na Carreira AI Builder
└── docs/
    ├── glossary.md                      Glossário de IA, redes e cibersegurança
    └── youcom-mcp.md                    Como conectar busca web via You.com MCP
```

---

## 🤝 Contribua e mantenha atualizado

- Quer adicionar novas skills? Veja o guia em [skills/README.md](skills/README.md).
- Se baixou via Git, atualize com `git pull` dentro da pasta do projeto.

Bons estudos e boas práticas de segurança! 🚀

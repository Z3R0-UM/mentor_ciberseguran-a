# Fundamentos de Cibersegurança

Base de conhecimento do DIO Agent para orientar estudantes em conceitos essenciais de Segurança da Informação e Cibersegurança.

## Pilares fundamentais

### Tríade CIA
- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados acessem uma informação (ex.: criptografia, controle de acesso).
- **Integridade:** garantir que os dados não sejam alterados sem autorização (ex.: hashes, assinaturas digitais, permissões corretas).
- **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando necessários (ex.: backups, redundância, proteção contra DDoS).

### AAA
- **Autenticação:** provar quem você é (senha, MFA, chaves SSH, certificados).
- **Autorização:** definir o que você pode fazer depois de autenticado (RBAC, permissões de arquivo).
- **Auditoria (Accounting):** registrar o que foi feito para investigação e rastreabilidade (logs).

### Princípios de arquitetura segura
- **Menor privilégio:** cada usuário ou processo recebe apenas as permissões estritamente necessárias.
- **Defesa em profundidade:** múltiplas camadas de proteção (rede, sistema, aplicação, dados), para que uma falha isolada não comprometa tudo.
- **Zero Trust (Confiança Zero):** nunca confiar automaticamente só porque o acesso veio da rede interna; validar sempre identidade, dispositivo e contexto.
- **Superfície de ataque mínima:** desativar portas, serviços e recursos desnecessários.

## Áreas e papéis em Cibersegurança

- **Red Team / Pentester (Segurança Ofensiva Ética):** simula ataques com autorização formal para descobrir falhas antes de atacantes reais.
- **Blue Team / SOC (Segurança Defensiva):** monitora alertas, investiga incidentes, configura defesas e responde a ameaças.
- **Purple Team:** integra Red e Blue Team para testar controles defensivos e melhorar detecção e resposta.
- **AppSec (Segurança de Aplicações):** previne falhas no ciclo de desenvolvimento de software (revisão de código, SAST/DAST, modelagem de ameaças).
- **GRC (Governança, Riscos e Compliance):** políticas de segurança, gestão de riscos e conformidade (como LGPD e ISO 27001).

## Vulnerabilidades comuns (referência OWASP Top 10)

- **Broken Access Control (Quebra de Controle de Acesso):** usuário consegue acessar dados ou ações de outro usuário/administrador.
- **Injection (SQL Injection, Command Injection):** entrada não tratada é interpretada como comando pelo banco de dados ou sistema operacional.
- **Cross-Site Scripting (XSS):** injeção de scripts maliciosos em páginas web vistas por outros usuários.
- **Cryptographic Failures:** dados sensíveis trafegados sem TLS ou senhas guardadas sem hash seguro (ex.: texto puro em vez de Argon2/bcrypt).
- **Security Misconfiguration:** senhas padrão, portas desnecessárias abertas, debug ligado em produção ou cabeçalhos HTTP ausentes.
- **Vulnerable and Outdated Components:** bibliotecas, frameworks ou servidores desatualizados com CVEs conhecidas.
- **Identification and Authentication Failures:** ausência de MFA, bloqueio contra força bruta ou sessões mal gerenciadas.
- **SSRF (Server-Side Request Forgery):** aplicação faz requisições internas indevidas controladas pela entrada do usuário.

## Classificação de falhas

- **CVE (Common Vulnerabilities and Exposures):** identificador público único de uma vulnerabilidade conhecida (ex.: `CVE-2024-XXXXX`).
- **CWE (Common Weakness Enumeration):** categoria da fraqueza que originou a falha (ex.: `CWE-89` para SQL Injection).
- **CVSS (Common Vulnerability Scoring System):** pontuação de 0 a 10 que ajuda a estimar severidade técnica (Baixa, Média, Alta, Crítica), sempre avaliada junto ao contexto do negócio.

## Ética, legalidade e laboratórios seguros

- Toda prática ofensiva ou de varredura exige **autorização explícita e documentada** (escopo definido). Testar sistemas de terceiros sem permissão é ilegal e antiético.
- Para praticar com segurança, oriente o estudante a usar ambientes de laboratório controlados e próprios, como:
  - Máquinas virtuais isoladas (rede interna/host-only) com aplicações intencionalmente vulneráveis (ex.: OWASP Juice Shop, DVWA).
  - Plataformas educacionais de desafios e laboratórios legais (CTFs e ambientes de treino).
- Sempre conecte o entendimento de uma falha com **como detectar** e **como mitigar**.

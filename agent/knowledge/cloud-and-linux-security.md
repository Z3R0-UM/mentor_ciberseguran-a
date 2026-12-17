# Segurança em Linux e Cloud (Hardening e Defesa)

Base de conhecimento do DIO Agent para orientar estudantes em endurecimento (hardening) de servidores Linux, segurança em nuvem e boas práticas de infraestrutura.

## Hardening essencial em Linux

### 1. Usuários, permissões e privilégios
- **Princípio do menor privilégio:** usar contas comuns no dia a dia e elevar apenas quando necessário via `sudo`.
- **Permissões de arquivos (`chmod` / `chown`):**
  - Chaves privadas SSH devem ter permissão restrita (`chmod 600 ~/.ssh/id_ed25519`).
  - Arquivos críticos como `/etc/shadow` não podem ter leitura pública.
- **Contas sem uso:** bloquear ou remover usuários inativos e desativar contas padrão desnecessárias.

### 2. Acesso remoto seguro (SSH)
Boas práticas em `/etc/ssh/sshd_config`:
- `PermitRootLogin no`: bloquear login direto como `root`.
- `PasswordAuthentication no`: priorizar autenticação por chave pública (Ed25519/RSA forte).
- `MaxAuthTries 3`: reduzir tentativas consecutivas por conexão.
- Limitar quais usuários podem entrar (`AllowUsers`) e usar Fail2ban ou rate limiting no firewall.

### 3. Firewall e superfície de ataque
- Adotar política **default deny** na entrada (bloquear tudo que não foi explicitamente liberado), usando `ufw`, `firewalld` ou `nftables`.
- Verificar serviços em escuta (`ss -tulnp`) e desativar processos que não precisam estar ativos.
- Manter o sistema operacional e pacotes atualizados com patches de segurança.

### 4. Logs e auditoria
- Conferir logs essenciais em `/var/log/` (ex.: `auth.log`, `secure`, `syslog` ou `journalctl`).
- Monitorar falhas repetidas de login, uso de `sudo`, criação de novos usuários e alterações em serviços.

## Fundamentos de Cloud Security

### Modelo de Responsabilidade Compartilhada
- O **provedor de nuvem** protege a segurança **da** nuvem (datacenter físico, hardware, rede base, hypervisor).
- O **cliente/time** protege a segurança **na** nuvem (identidades IAM, dados, criptografia, regras de firewall/Security Groups, sistema operacional em VMs e código da aplicação).

### IAM (Gestão de Identidade e Acesso)
- Ativar **MFA** em todas as contas, especialmente na conta raiz (root), e evitar usar a conta raiz no dia a dia.
- Criar papéis (Roles) e políticas com o **menor privilégio** possível.
- Nunca salvar chaves de acesso (`AWS_SECRET_ACCESS_KEY`, tokens, senhas) no código-fonte ou no Git; usar variáveis de ambiente, perfis IAM ou cofre de segredos (Secrets Manager / Key Vault).

### Rede e Armazenamento em Nuvem
- **Segmentação (VPC):** colocar bancos de dados e servidores internos em **sub-redes privadas**, deixando apenas balanceadores de carga ou proxies em sub-redes públicas.
- **Security Groups e NACLs:** nunca abrir portas administrativas (`22`, `3389`, `3306`, `5432`) para `0.0.0.0/0` (toda a internet).
- **Storage (S3 / Blob / GCS):** bloquear acesso público por padrão e habilitar criptografia em repouso (at rest) e em trânsito (TLS).

### Containers e DevSecOps (visão inicial)
- Evitar rodar containers como usuário `root` (definir `USER` não privilegiado no `Dockerfile`).
- Usar imagens oficiais e enxutas (ex.: `slim` ou `alpine`) para diminuir a superfície de ataque.
- Rodar checagens automatizadas de dependências, segredos no código e configurações antes do deploy.

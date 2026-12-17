# Scripts Educacionais de Cibersegurança, Redes e Mitigação

Esta pasta reúne scripts em Python (biblioteca padrão, sem dependências externas) e Bash (para ambientes Linux/WSL de laboratório) para estudo prático de **redes, auditoria autorizada em laboratório, detecção e mitigação**.

> **Uso ético obrigatório:** execute estes scripts apenas na sua própria máquina (`127.0.0.1` / `localhost`), em máquinas virtuais de laboratório ou em ambientes com autorização explícita. Nunca realize varreduras ou testes em sistemas de terceiros sem permissão.

## Scripts disponíveis

| Script | Foco | O que faz |
|--------|------|-----------|
| `lab_port_checker.py` | Redes / Auditoria em lab | Verifica portas TCP comuns em host local ou de laboratório autorizado e exibe recomendações de mitigação para cada porta aberta. |
| `http_headers_audit.py` | Web / Hardening | Audita cabeçalhos HTTP de segurança de uma aplicação em laboratório (ou modo `--demo`) e lista o que configurar para mitigar riscos. |
| `log_bruteforce_detector.py` | Blue Team / Detecção | Analisa logs de autenticação para identificar possíveis tentativas de força bruta por IP e sugere mitigações. |
| `mitigation_hardening_check.py` | AppSec / Mitigação | Faz uma revisão estática educativa em arquivos Python procurando padrões arriscados (SQLi, `eval`, `shell=True`, credenciais fixas) e sugere correções. |
| `bash/linux_hardening_audit.sh` | Linux / Hardening | Auditoria somente leitura em laboratório Linux (portas em escuta, SSH, firewall e permissões de arquivos críticos) com dicas de mitigação. |
| `bash/network_diag_lab.sh` | Linux / Redes | Diagnóstico educativo por camadas TCP/IP (interfaces, rotas, ICMP, portas locais e resolução DNS). |

## Exemplos de uso

```bash
# 1. Verificar portas comuns no próprio computador (localhost)
python scripts/lab_port_checker.py --host 127.0.0.1 --ports 22,80,443,8000,8080

# 2. Auditar cabeçalhos HTTP (modo demonstração offline ou URL do seu lab local)
python scripts/http_headers_audit.py --demo
python scripts/http_headers_audit.py --url http://127.0.0.1:8000

# 3. Detectar tentativas de força bruta em logs (modo demo ou arquivo real de log)
python scripts/log_bruteforce_detector.py --demo --threshold 3
python scripts/log_bruteforce_detector.py --file caminho/do/auth.log --threshold 5

# 4. Revisar boas práticas de código seguro em um arquivo ou pasta Python
python scripts/mitigation_hardening_check.py agent/app.py

# 5. Rodar auditoria de hardening ou diagnóstico de rede em Linux / WSL / Git Bash
bash scripts/bash/linux_hardening_audit.sh
bash scripts/bash/network_diag_lab.sh localhost
```

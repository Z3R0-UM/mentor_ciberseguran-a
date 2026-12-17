#!/usr/bin/env bash
# Auditoria educativa de hardening em Linux (somente leitura)
# Uso exclusivo em ambientes Linux de laboratório ou servidores sob sua responsabilidade.

set -u

echo "=== Auditoria Educativa de Hardening em Linux ==="
echo "Host: $(hostname) | Data: $(date '+%Y-%m-%d %H:%M:%S')"
echo

echo "1) Serviços e portas TCP/UDP em escuta:"
if command -v ss >/dev/null 2>&1; then
    ss -tuln
elif command -v netstat >/dev/null 2>&1; then
    netstat -tuln
else
    echo "  [INFO] Nem 'ss' nem 'netstat' estão disponíveis neste ambiente."
fi
echo "  -> Mitigação: desative serviços sem uso e restrinja portas no firewall."
echo

echo "2) Verificação básica do SSH (/etc/ssh/sshd_config):"
SSHD_CONFIG="/etc/ssh/sshd_config"
if [ -r "$SSHD_CONFIG" ]; then
    ROOT_LOGIN=$(grep -Ei '^[[:space:]]*PermitRootLogin[[:space:]]+' "$SSHD_CONFIG" | tail -n 1 || true)
    PASS_AUTH=$(grep -Ei '^[[:space:]]*PasswordAuthentication[[:space:]]+' "$SSHD_CONFIG" | tail -n 1 || true)

    echo "  PermitRootLogin:        ${ROOT_LOGIN:-não definido explicitamente}"
    echo "  PasswordAuthentication: ${PASS_AUTH:-não definido explicitamente}"
    echo "  -> Mitigação: prefira 'PermitRootLogin no' e 'PasswordAuthentication no' com chaves SSH."
else
    echo "  [INFO] Arquivo $SSHD_CONFIG não encontrado ou sem permissão de leitura."
fi
echo

echo "3) Status de Firewall (UFW / firewalld):"
if command -v ufw >/dev/null 2>&1; then
    ufw status 2>/dev/null || echo "  [INFO] Execute com privilégio adequado para consultar o UFW."
elif command -v firewall-cmd >/dev/null 2>&1; then
    firewall-cmd --state 2>/dev/null || echo "  [INFO] firewalld não ativo ou sem permissão de consulta."
else
    echo "  [AVISO] Nenhum gerenciador UFW/firewalld encontrado. Verifique regras em nftables/iptables."
fi
echo "  -> Mitigação: adote política padrão de bloqueio na entrada (default deny)."
echo

echo "4) Permissões de arquivos críticos de conta:"
for target in /etc/passwd /etc/shadow /etc/ssh/sshd_config; do
    if [ -e "$target" ]; then
        ls -l "$target"
    fi
done
echo "  -> Mitigação: garanta que /etc/shadow não tenha permissão de leitura para outros usuários."
echo

echo "=== Fim da auditoria educativa ==="

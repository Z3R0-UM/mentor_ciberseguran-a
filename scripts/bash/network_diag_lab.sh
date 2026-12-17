#!/usr/bin/env bash
# Diagnóstico educativo de redes por camadas TCP/IP (uso em laboratório)
# Exemplo: bash scripts/bash/network_diag_lab.sh localhost

set -u

TARGET="${1:-localhost}"

echo "=== Diagnóstico Educativo de Rede (Modelo TCP/IP) ==="
echo "Destino analisado: $TARGET"
echo

echo "[Camada 1-2: Acesso à Rede / Interfaces locais]"
if command -v ip >/dev/null 2>&1; then
    ip -brief addr
elif command -v ifconfig >/dev/null 2>&1; then
    ifconfig | grep -E '^[a-zA-Z0-9]|inet '
else
    echo "  [INFO] Comando 'ip' ou 'ifconfig' não disponível neste ambiente."
fi
echo

echo "[Camada 3: Internet / Rotas e conectividade ICMP]"
if command -v ip >/dev/null 2>&1; then
    ip route | head -n 5
fi
if command -v ping >/dev/null 2>&1; then
    ping -c 2 "$TARGET" 2>/dev/null || echo "  [AVISO] ICMP sem resposta (pode estar bloqueado por firewall)."
fi
echo

echo "[Camada 4: Transporte / Portas locais em escuta]"
if command -v ss >/dev/null 2>&1; then
    ss -tuln | head -n 15
elif command -v netstat >/dev/null 2>&1; then
    netstat -tuln | head -n 15
else
    echo "  [INFO] Comando 'ss'/'netstat' não disponível."
fi
echo

echo "[Camada 7: Aplicação / Resolução DNS]"
if command -v getent >/dev/null 2>&1; then
    getent hosts "$TARGET" || echo "  [INFO] Não resolvido via getent."
elif command -v nslookup >/dev/null 2>&1; then
    nslookup "$TARGET" || true
else
    echo "  [INFO] Utilitário DNS não disponível."
fi
echo

echo "Dica defensiva: sempre valide se portas abertas na Camada 4 realmente precisam ficar expostas"
echo "e prefira protocolos criptografados (HTTPS/TLS, SSH) na Camada 7."

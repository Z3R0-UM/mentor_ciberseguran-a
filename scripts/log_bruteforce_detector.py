"""Detector educativo de possíveis tentativas de força bruta em logs (Blue Team).

Lê linhas de log de autenticação (ou usa dados de demonstração com --demo),
agrupa falhas por endereço IP e destaca origens acima do limite configurado,
acompanhadas de medidas de mitigação.
"""

import argparse
from collections import Counter
from pathlib import Path
import re
import sys

FAILED_PATTERN = re.compile(
    r"(?:failed password|authentication failure|invalid user|login failed|status=401)",
    re.IGNORECASE,
)
IPV4_PATTERN = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

DEMO_LOGS = [
    "2026-12-16 10:01:02 authd Failed password for invalid user admin from 192.168.56.20 port 51234",
    "2026-12-16 10:01:05 authd Failed password for invalid user root from 192.168.56.20 port 51235",
    "2026-12-16 10:01:08 authd Failed password for user maria from 192.168.56.20 port 51236",
    "2026-12-16 10:01:12 authd Failed password for user joao from 192.168.56.20 port 51237",
    "2026-12-16 10:02:10 authd Accepted password for user ana from 192.168.56.10 port 52001",
    "2026-12-16 10:03:41 authd Failed password for user ana from 10.0.0.15 port 49812",
]


def analyze_lines(lines: list[str], threshold: int) -> dict[str, int]:
    """Conta falhas de autenticação por IP e retorna suspeitos acima do limite."""
    failures_by_ip: Counter[str] = Counter()

    for line in lines:
        if FAILED_PATTERN.search(line):
            ip_match = IPV4_PATTERN.search(line)
            if ip_match:
                failures_by_ip[ip_match.group(0)] += 1

    return {ip: count for ip, count in failures_by_ip.items() if count >= threshold}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Analisa logs de autenticação em busca de indícios de força bruta."
    )
    parser.add_argument("--file", type=Path, help="Caminho para o arquivo de log.")
    parser.add_argument(
        "--threshold",
        type=int,
        default=3,
        help="Número mínimo de falhas por IP para gerar alerta (padrão: 3).",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Executa a análise com um conjunto de logs fictícios de laboratório.",
    )
    args = parser.parse_args()

    if not args.demo and not args.file:
        parser.error("Informe --file <caminho_do_log> ou use --demo.")

    if args.demo:
        lines = DEMO_LOGS
        source_label = "Logs de demonstração (laboratório)"
    else:
        if not args.file.is_file():
            print(f"[ERRO] Arquivo não encontrado: {args.file}", file=sys.stderr)
            return 1
        lines = args.file.read_text(encoding="utf-8", errors="ignore").splitlines()
        source_label = str(args.file)

    suspects = analyze_lines(lines, args.threshold)

    print("=== Análise Defensiva de Logs (Força Bruta) ===")
    print(f"Fonte: {source_label} | Linhas lidas: {len(lines)} | Limite: {args.threshold}\n")

    if not suspects:
        print("[OK] Nenhum IP atingiu o limite de falhas configurado.")
        return 0

    for ip, count in sorted(suspects.items(), key=lambda item: item[1], reverse=True):
        severity = "ALTA" if count >= args.threshold * 2 else "MÉDIA"
        print(f"[ALERTA - {severity}] IP {ip}: {count} falha(s) de autenticação.")

    print("\nMitigações recomendadas:")
    print("- Aplicar rate limiting e bloqueio temporário automático (ex.: Fail2ban).")
    print("- Exigir autenticação multifator (MFA) ou chaves SSH no lugar de senhas.")
    print("- Desativar login direto como root e monitorar alertas continuamente.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

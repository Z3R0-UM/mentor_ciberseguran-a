"""Auditor educativo de cabeçalhos HTTP de segurança.

Avalia se uma aplicação web em laboratório (ou um exemplo offline via --demo)
envia cabeçalhos defensivos importantes e indica como corrigir cada ausência.
"""

import argparse
import sys
import urllib.error
import urllib.request

SECURITY_HEADERS = {
    "strict-transport-security": (
        "HSTS ausente",
        "Configure 'Strict-Transport-Security: max-age=31536000; includeSubDomains' em HTTPS.",
    ),
    "content-security-policy": (
        "CSP ausente",
        "Defina uma política Content-Security-Policy restritiva para mitigar XSS.",
    ),
    "x-content-type-options": (
        "X-Content-Type-Options ausente",
        "Adicione 'X-Content-Type-Options: nosniff' para evitar MIME sniffing.",
    ),
    "x-frame-options": (
        "X-Frame-Options ausente",
        "Adicione 'X-Frame-Options: DENY' (ou frame-ancestors na CSP) contra Clickjacking.",
    ),
    "referrer-policy": (
        "Referrer-Policy ausente",
        "Configure 'Referrer-Policy: strict-origin-when-cross-origin' para reduzir vazamento de URLs.",
    ),
    "permissions-policy": (
        "Permissions-Policy ausente",
        "Restrinja APIs do navegador não usadas (câmera, microfone, geolocalização).",
    ),
}

DISCLOSURE_HEADERS = ("server", "x-powered-by")

DEMO_HEADERS = {
    "Server": "Apache/2.4.49 (Demo)",
    "X-Powered-By": "PHP/7.4.0",
    "Content-Type": "text/html; charset=utf-8",
    "X-Content-Type-Options": "nosniff",
}


def fetch_headers(url: str, timeout: float) -> dict[str, str]:
    """Busca cabeçalhos HTTP via requisição HEAD (com fallback para GET)."""
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(
            url,
            method=method,
            headers={"User-Agent": "DIO-Agent-Security-Audit-Lab/1.0"},
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return dict(response.headers.items())
        except urllib.error.HTTPError as err:
            if method == "HEAD" and err.code == 405:
                continue
            return dict(err.headers.items())
    return {}


def audit_headers(raw_headers: dict[str, str]) -> int:
    """Analisa cabeçalhos e imprime recomendações de hardening."""
    normalized = {k.lower(): v for k, v in raw_headers.items()}
    issues = 0

    print("1) Cabeçalhos defensivos recomendados:")
    for header_key, (label, mitigation) in SECURITY_HEADERS.items():
        if header_key in normalized:
            print(f"  [OK]     {header_key}: {normalized[header_key]}")
        else:
            issues += 1
            print(f"  [ALERTA] {label}")
            print(f"           Mitigação: {mitigation}")

    print("\n2) Exposição de tecnologia/versão:")
    disclosed = False
    for header_key in DISCLOSURE_HEADERS:
        if header_key in normalized:
            disclosed = True
            issues += 1
            print(f"  [AVISO]  {header_key}: {normalized[header_key]}")
            print("           Mitigação: remova ou minimize banners de versão no servidor web.")
    if not disclosed:
        print("  [OK]     Nenhum banner óbvio de versão encontrado.")

    print(f"\nResumo: {issues} ponto(s) de melhoria identificado(s).")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Auditor educativo de cabeçalhos HTTP de segurança."
    )
    parser.add_argument("--url", help="URL do ambiente de laboratório autorizado (ex.: http://127.0.0.1:8000).")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Executa uma auditoria offline usando cabeçalhos de exemplo.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=5.0,
        help="Timeout da requisição em segundos (padrão: 5.0).",
    )
    args = parser.parse_args()

    if not args.demo and not args.url:
        parser.error("Informe --url <endereco> ou use --demo para testar offline.")

    print("=== Auditoria Educativa de Cabeçalhos HTTP ===")
    if args.demo:
        print("Modo: Demonstração offline\n")
        audit_headers(DEMO_HEADERS)
        return 0

    if not args.url.startswith(("http://", "https://")):
        print("[ERRO] A URL deve começar com http:// ou https://", file=sys.stderr)
        return 1

    print(f"Alvo autorizado: {args.url}\n")
    try:
        headers = fetch_headers(args.url, args.timeout)
    except urllib.error.URLError as err:
        print(f"[ERRO] Não foi possível conectar ao alvo: {err}", file=sys.stderr)
        return 1

    audit_headers(headers)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

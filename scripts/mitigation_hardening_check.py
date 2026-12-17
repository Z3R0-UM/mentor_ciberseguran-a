"""Verificador estático educativo de boas práticas e mitigação em código Python.

Inspeciona arquivos .py procurando padrões arriscados comuns (como SQL montado
por concatenação, uso de eval/exec, subprocess com shell=True, credenciais fixas
ou debug ativo) e recomenda a mitigação correspondente.
"""

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys


@dataclass(frozen=True)
class Rule:
    code: str
    severity: str
    pattern: re.Pattern[str]
    title: str
    mitigation: str


RULES = (
    Rule(
        code="SQLI-01",
        severity="ALTA",
        pattern=re.compile(
            r"\.execute\s*\(\s*(?:f['\"]|['\"][^'\"]*['\"]\s*(?:\+|%|\.format\s*\())",
            re.IGNORECASE,
        ),
        title="Possível SQL Injection por montagem dinâmica de consulta",
        mitigation="Use consultas parametrizadas com placeholders (ex.: cursor.execute('... ?', (valor,))).",
    ),
    Rule(
        code="EXEC-01",
        severity="ALTA",
        pattern=re.compile(r"\b(?:eval|exec)\s*\("),
        title="Execução dinâmica de código (eval/exec)",
        mitigation="Evite eval/exec; use ast.literal_eval para dados literais ou lógica explícita.",
    ),
    Rule(
        code="CMD-01",
        severity="ALTA",
        pattern=re.compile(r"\bsubprocess\.[A-Za-z_]+\s*\([^)]*shell\s*=\s*True"),
        title="Chamada de sistema com shell=True (risco de Command Injection)",
        mitigation="Passe os argumentos como lista com shell=False e valide entradas.",
    ),
    Rule(
        code="SECRET-01",
        severity="ALTA",
        pattern=re.compile(
            r"\b(?:password|senha|secret|api_key|token)\s*=\s*['\"][^'\"]{4,}['\"]",
            re.IGNORECASE,
        ),
        title="Possível credencial ou segredo fixo no código-fonte",
        mitigation="Mova segredos para variáveis de ambiente ou um cofre de segredos e revogue chaves expostas.",
    ),
    Rule(
        code="CONF-01",
        severity="MÉDIA",
        pattern=re.compile(r"\bdebug\s*=\s*True\b"),
        title="Modo debug habilitado no código",
        mitigation="Desative debug em produção para evitar exposição de stack traces e informações internas.",
    ),
)


def collect_python_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    return sorted(p for p in target.rglob("*.py") if "__pycache__" not in p.parts)


def scan_file(path: Path) -> list[tuple[int, Rule, str]]:
    findings: list[tuple[int, Rule, str]] = []
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    for line_no, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        for rule in RULES:
            if rule.pattern.search(line):
                findings.append((line_no, rule, stripped))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verifica padrões arriscados em arquivos Python e sugere mitigações."
    )
    parser.add_argument(
        "target",
        type=Path,
        help="Arquivo .py ou diretório a analisar (ex.: agent/app.py).",
    )
    args = parser.parse_args()

    if not args.target.exists():
        print(f"[ERRO] Caminho não encontrado: {args.target}", file=sys.stderr)
        return 1

    files = collect_python_files(args.target)
    if not files:
        print("Nenhum arquivo .py encontrado no caminho informado.")
        return 0

    print("=== Verificação Educativa de Código Seguro e Mitigação ===")
    total_findings = 0

    for py_file in files:
        findings = scan_file(py_file)
        if not findings:
            print(f"[OK] {py_file}: nenhum padrão arriscado detectado pelas regras básicas.")
            continue

        for line_no, rule, snippet in findings:
            total_findings += 1
            print(f"[{rule.severity}] {py_file}:{line_no} ({rule.code}) - {rule.title}")
            print(f"       Trecho:    {snippet}")
            print(f"       Mitigação: {rule.mitigation}")

    print(f"\nResumo: {len(files)} arquivo(s) analisado(s), {total_findings} alerta(s) encontrado(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

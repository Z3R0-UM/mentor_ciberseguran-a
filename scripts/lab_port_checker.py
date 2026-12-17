"""Verificador educativo de portas TCP para laboratórios autorizados.

Uso exclusivo em localhost (127.0.0.1), VMs de laboratório ou hosts com
autorização explícita. Além de identificar portas TCP abertas, apresenta
orientações práticas de mitigação e hardening.
"""

import argparse
import ipaddress
import socket
import sys

COMMON_PORTS = {
    21: ("FTP", "Evite texto claro; substitua por SFTP (porta 22) ou desative."),
    22: ("SSH", "Use autenticação por chave, desative login root direto e aplique rate limiting."),
    23: ("Telnet", "Protocolo inseguro em texto claro; desative e migre para SSH."),
    53: ("DNS", "Restrinja consultas recursivas apenas à rede interna."),
    80: ("HTTP", "Redirecione todo o tráfego para HTTPS (porta 443)."),
    443: ("HTTPS", "Mantenha TLS 1.2/1.3, certificado válido e cabeçalho HSTS."),
    3306: ("MySQL", "Nunca exponha diretamente à internet; restrinja ao localhost ou rede privada."),
    5432: ("PostgreSQL", "Restrinja o acesso via pg_hba.conf e firewall à rede interna."),
    3389: ("RDP", "Restrinja por VPN/bastion e exija MFA."),
    8000: ("HTTP Dev", "Verifique se um servidor de desenvolvimento não ficou exposto indevidamente."),
    8080: ("HTTP Alt", "Aplique proxy reverso com TLS e controle de acesso."),
}


def resolve_and_validate_host(host: str, authorized: bool) -> str:
    """Resolve o host e bloqueia alvos públicos sem confirmação explícita."""
    try:
        ip_str = socket.gethostbyname(host)
    except socket.gaierror as exc:
        raise ValueError(f"Não foi possível resolver o host '{host}': {exc}") from exc

    ip_obj = ipaddress.ip_address(ip_str)
    is_local_or_private = ip_obj.is_loopback or ip_obj.is_private

    if not is_local_or_private and not authorized:
        raise PermissionError(
            f"O endereço {ip_str} não é local/privado. Por segurança ética, "
            "use este script apenas em localhost/laboratório ou confirme "
            "autorização formal com --authorized."
        )

    return ip_str


def parse_ports(ports_arg: str) -> list[int]:
    """Converte string de portas separadas por vírgula em lista validada."""
    ports: list[int] = []
    for item in ports_arg.split(","):
        item = item.strip()
        if not item:
            continue
        port = int(item)
        if not 1 <= port <= 65535:
            raise ValueError(f"Porta inválida: {port}. Use valores entre 1 e 65535.")
        ports.append(port)
    return ports


def check_port(ip: str, port: int, timeout: float) -> bool:
    """Tenta completar um handshake TCP simples na porta informada."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((ip, port)) == 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verificador educativo de portas TCP para laboratórios autorizados."
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Host de destino (padrão: 127.0.0.1).",
    )
    parser.add_argument(
        "--ports",
        default="21,22,23,80,443,3306,5432,8000,8080",
        help="Lista de portas separadas por vírgula.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=0.5,
        help="Tempo limite em segundos por porta (padrão: 0.5).",
    )
    parser.add_argument(
        "--authorized",
        action="store_true",
        help="Confirma autorização formal caso o host não seja local/privado.",
    )
    args = parser.parse_args()

    try:
        ip = resolve_and_validate_host(args.host, args.authorized)
        ports = parse_ports(args.ports)
    except (ValueError, PermissionError) as err:
        print(f"[BLOQUEADO/ERRO] {err}", file=sys.stderr)
        return 1

    print(f"=== Auditoria Educativa de Portas TCP ===")
    print(f"Alvo: {args.host} ({ip}) | Portas verificadas: {len(ports)}\n")

    open_ports: list[int] = []
    for port in ports:
        if check_port(ip, port, args.timeout):
            open_ports.append(port)
            service, tip = COMMON_PORTS.get(
                port,
                ("Desconhecido", "Confirme se o serviço é necessário e restrinja no firewall."),
            )
            print(f"[ABERTA] Porta {port}/TCP ({service})")
            print(f"         Mitigação: {tip}")

    if not open_ports:
        print("Nenhuma das portas verificadas respondeu como aberta.")
    else:
        print(f"\nResumo: {len(open_ports)} porta(s) aberta(s) encontrada(s).")
        print("Boas práticas: feche serviços sem uso e aplique política restritiva de firewall.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

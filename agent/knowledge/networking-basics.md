# Fundamentos de Redes e Segurança de Redes

Base de conhecimento do DIO Agent para explicar conceitos de redes de computadores, protocolos, diagnóstico e defesa de perímetro.

## Modelos de referência

### Modelo TCP/IP (4 camadas)
1. **Acesso à Rede:** Ethernet, Wi-Fi, endereços MAC, ARP.
2. **Internet:** endereçamento IP (IPv4/IPv6), roteamento, ICMP.
3. **Transporte:** entrega fim a fim com TCP (confiável, orientado à conexão) ou UDP (rápido, sem garantia de entrega).
4. **Aplicação:** protocolos usados pelos softwares (HTTP/HTTPS, DNS, SSH, SMTP, FTP).

### Modelo OSI (7 camadas)
Física → Enlace → Rede → Transporte → Sessão → Apresentação → Aplicação.
Útil para diagnosticar onde ocorre um problema (ex.: cabo/Wi-Fi na camada 1-2, rota/IP na camada 3, porta bloqueada na camada 4, erro HTTP na camada 7).

## Endereçamento e conceitos essenciais

- **IPv4 e IPv6:** identificam dispositivos na rede.
- **Faixas privadas IPv4 (RFC 1918):** `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` e loopback `127.0.0.0/8` (`localhost`).
- **CIDR e Sub-redes:** a máscara (ex.: `/24`) define quantos endereços pertencem à mesma rede local e qual parte é o prefixo da rede.
- **NAT:** traduz IPs privados internos para um IP público na saída para a internet.
- **DNS:** traduz nomes legíveis (ex.: `dio.me`) em endereços IP.
- **DHCP:** distribui automaticamente IP, máscara, gateway e DNS para dispositivos na rede.

## Handshake TCP e portas comuns

### Three-Way Handshake (TCP)
1. Cliente envia **SYN** (pedido de conexão).
2. Servidor responde **SYN-ACK** (aceite e confirmação).
3. Cliente responde **ACK** (conexão estabelecida).

Entender esse fluxo ajuda a compreender tanto diagnóstico de conectividade quanto técnicas de varredura de portas e ataques de esgotamento (como SYN Flood).

### Portas bem conhecidas
| Porta | Protocolo | Uso comum | Ponto de atenção em segurança |
|-------|-----------|-----------|-------------------------------|
| 21 | TCP | FTP | Tráfego em texto claro; preferir SFTP (22) |
| 22 | TCP | SSH | Usar autenticação por chave, desabilitar root direto e limitar tentativas |
| 23 | TCP | Telnet | Inseguro (texto claro); substituir por SSH |
| 25 / 587 | TCP | SMTP | Configurar SPF, DKIM e DMARC contra spoofing |
| 53 | UDP/TCP | DNS | Proteger contra DNS spoofing/amplificação; usar DNSSEC quando aplicável |
| 80 | TCP | HTTP | Redirecionar para HTTPS (443) |
| 443 | TCP | HTTPS | TLS atualizado (1.2/1.3), certificados válidos e HSTS |
| 3306 / 5432 | TCP | MySQL / PostgreSQL | Nunca expor diretamente à internet pública sem restrição |
| 3389 | TCP | RDP | Restringir via VPN/bastion e exigir MFA |

## Controles de Segurança em Redes

- **Firewall:** filtra tráfego de entrada e saída por IP, porta, protocolo ou estado da conexão (stateful).
- **WAF (Web Application Firewall):** inspeciona tráfego HTTP/HTTPS na camada 7 para mitigar ataques web (SQLi, XSS, bots abusivos).
- **IDS / IPS:** sistemas de detecção (IDS) e prevenção (IPS) de intrusões baseados em assinaturas ou anomalias de tráfego.
- **Segmentação e VLANs:** separam redes (ex.: rede de visitantes, servidores internos, banco de dados) para conter movimentação lateral.
- **DMZ (Zona Desmilitarizada):** sub-rede intermediária para serviços públicos (como servidores web), isolando a rede interna.
- **VPN:** cria um túnel criptografado para acesso remoto seguro a redes privadas.
- **TLS / Criptografia em trânsito:** impede leitura e alteração de dados no caminho (mitigando sniffing e Man-in-the-Middle).

## Diagnóstico e análise de tráfego (uso legítimo)

Ferramentas comuns para estudo e operação de redes:
- `ping` / `traceroute` (`tracert` no Windows): conectividade e rota até o destino.
- `nslookup` / `dig`: consulta e diagnóstico de registros DNS.
- `ss` / `netstat`: listar portas abertas e conexões ativas no próprio sistema.
- `curl -I`: inspecionar cabeçalhos HTTP e redirecionamentos TLS.
- `tcpdump` / **Wireshark**: captura e inspeção de pacotes em redes autorizadas ou laboratórios para entender protocolos e investigar incidentes.

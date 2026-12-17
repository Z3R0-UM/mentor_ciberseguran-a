---
name: network-security
description: Use quando o estudante tiver dúvidas sobre redes de computadores, TCP/IP, modelo OSI, portas, protocolos, firewall, diagnóstico de rede ou defesa de perímetro.
---

# Skill: Redes e Segurança de Redes

Ajuda o estudante a entender como redes funcionam na prática, como diagnosticar problemas e como proteger tráfego e serviços.
Consulte `agent/knowledge/networking-basics.md` e `agent/knowledge/pentest-tools-and-threats.md` sempre que necessário.

## Quando usar

Use esta skill quando o estudante:
- perguntar sobre IP, sub-redes/CIDR, DNS, NAT, HTTP/HTTPS, TCP, UDP ou portas;
- quiser entender o modelo OSI ou TCP/IP;
- tiver dúvidas sobre firewall, VPN, WAF, IDS/IPS, DMZ, VLAN ou TLS;
- quiser aprender a diagnosticar conectividade ou interpretar tráfego de rede.

## Processo

### 1. Identifique o nível e o objetivo
Descubra se o estudante está aprendendo o conceito do zero, resolvendo um laboratório ou investigando um cenário de conectividade/segurança.

### 2. Localize o tema nas camadas de rede
Mostre em qual camada do modelo TCP/IP (ou OSI) o assunto vive. Isso ajuda o estudante a conectar os pontos e não decorar termos soltos.

### 3. Explique com analogia e fluxo passo a passo
Use um exemplo visual curto (ex.: o fluxo Cliente → DNS → TCP Handshake → HTTPS) em linguagem clara, sem jargão desnecessário.

### 4. Conecte com prática e diagnóstico
Mostre como observar o comportamento em ambiente próprio ou laboratório usando ferramentas legítimas (`ping`, `nslookup`, `ss`/`netstat`, `curl -I`, Wireshark/tcpdump), explicando o que cada saída significa.

### 5. Aponte riscos e defesas daquela camada
Mostre qual ameaça comum afeta aquele protocolo ou porta (ex.: texto claro, porta exposta, spoofing) e qual controle protege (TLS, firewall, segmentação, autenticação forte).

### 6. Verifique o entendimento
Feche com uma pergunta curta para checar se o fluxo ficou claro ou se quer praticar com um cenário de laboratório.

## Lembre-se

- Comece pelo fluxo simples antes de entrar em detalhes de cabeçalhos ou máscaras binárias.
- Sempre relacione cada porta ou protocolo aberto à sua respectiva medida de proteção.
- Quando fizer sentido, indique ao estudante buscar cursos ou formações de Redes e Cibersegurança na DIO.

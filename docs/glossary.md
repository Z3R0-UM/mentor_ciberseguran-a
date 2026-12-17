# Glossário

Termos que aparecem neste projeto, explicados de forma simples. Se você é novo nesse mundo, comece por aqui.

## Agente de IA

Um agente de IA é um programa baseado em inteligência artificial que não apenas responde perguntas, mas também executa tarefas para alcançar um objetivo. Ele entende um pedido, decide os passos e age.

*Analogia:* um assistente que, em vez de só dizer "a receita do bolo é essa", consegue separar os ingredientes e ajudar a preparar o bolo com você.

O DIO Agent é um agente de IA voltado para ajudar você a aprender.

## Harness

Um harness é o programa que dá "vida" a um agente. Ele é o ambiente onde o agente roda, conversa com você e consegue ler os arquivos do projeto. Exemplos: Google Antigravity, Claude Code e Hermes.

*Analogia:* o agente é o mentor e o harness é a sala onde vocês se encontram. O mesmo mentor pode atender em salas diferentes, e é por isso que o DIO Agent funciona em vários harnesses.

Você escolhe um harness no Passo 1 do README.

## Skill

Uma skill é uma habilidade específica do agente, descrita em um guia passo a passo. Cada skill ensina o agente a fazer uma tarefa bem feita.

*Analogia:* são as receitas de um cozinheiro. Cada receita é uma skill para preparar um prato específico.

As skills do DIO Agent estão listadas no README, na seção "As skills do agente".

## Repositório

Um repositório (ou "repo") é uma pasta de projeto organizada e versionada, normalmente hospedada no GitHub. Ele guarda todos os arquivos de um projeto e o histórico de mudanças.

*Analogia:* uma pasta de trabalho compartilhada, com registro de tudo que mudou.

Este projeto, o DIO Agent, é um repositório.

## Prompt

Um prompt é a mensagem que você escreve para o agente. É o pedido ou a pergunta que você faz.

*Analogia:* é a sua fala em uma conversa. Quanto mais claro o pedido, melhor a resposta.

## Contexto

Contexto é tudo o que o agente "sabe" durante a conversa: as instruções dele, os arquivos do projeto e o que você já disse. Quando o agente lê os arquivos deste repositório, ele está carregando contexto.

*Analogia:* é a memória de curto prazo da conversa. Quanto melhor o contexto, mais útil o agente.

## AGENTS.md

É o arquivo que define o agente. Ele segue um padrão aberto: vários harnesses sabem ler um arquivo `AGENTS.md` e seguir as instruções dele. Por isso o DIO Agent funciona em harnesses diferentes.

*Analogia:* é a "identidade e o manual de conduta" do agente, em um formato que todo harness entende.

## MCP

MCP vem de "Model Context Protocol". É um padrão aberto para conectar o agente a ferramentas e fontes de dados externas, como uma busca na web, sem que ele precise escrever código para isso.

*Analogia:* é como uma tomada padrão. Qualquer aparelho com o plugue certo funciona em qualquer tomada, e qualquer ferramenta com MCP funciona em qualquer harness compatível.

## LLM (Modelo de Linguagem)

LLM vem de "Large Language Model", ou Modelo de Linguagem de Grande Escala. É a tecnologia de IA que entende e gera texto, e que está por trás do agente.

*Analogia:* é o "cérebro" do mentor, que entende e gera linguagem. O harness é a sala onde vocês se encontram, e o AGENTS.md diz a esse cérebro qual papel exercer.

## Cibersegurança

É o conjunto de práticas, processos e tecnologias usados para proteger sistemas, redes e dados contra acessos indevidos, alterações ou indisponibilidade.

*Analogia:* são as fechaduras, alarmes, câmeras e regras de acesso de uma casa ou empresa — cada camada protege o que há lá dentro.

## TCP/IP e Portas

TCP/IP é o conjunto de regras que permite que computadores conversem pela rede e pela internet. As portas são "números de atendimento" dentro de um computador que direcionam o tráfego para o serviço certo (como a porta 443 para HTTPS ou 22 para SSH).

*Analogia:* o endereço IP é o prédio, e a porta é o número do apartamento onde cada serviço mora.

## Pentest (Teste de Invasão)

É uma simulação de ataque feita de forma **ética e autorizada** para encontrar falhas de segurança antes que atacantes reais as explorem.

*Analogia:* contratar um chaveiro autorizado para testar se as trancas da sua casa têm algum ponto fraco e, em seguida, reforçá-las.

## Vulnerabilidade e CVE

Uma vulnerabilidade é uma falha em um código, sistema ou configuração que pode ser explorada. CVE é o código oficial usado no mundo todo para catalogar uma vulnerabilidade conhecida.

*Analogia:* a vulnerabilidade é uma janela destrancada; o CVE é o número de protocolo dessa falha em um catálogo público de segurança.

## Hardening e Mitigação

Mitigação é o conjunto de ações para corrigir uma falha ou reduzir o risco dela ser explorada. Hardening é o processo de endurecer um sistema, desligando o que não é necessário e aplicando configurações seguras.

*Analogia:* fechar portas que ninguém usa, trocar senhas padrão e instalar trancas melhores antes de abrir o prédio ao público.

## Red Team e Blue Team

Red Team é o time que atua na visão ofensiva ética (simulando ataques autorizados para testar defesas). Blue Team é o time defensivo, responsável por monitorar, detectar incidentes e proteger o ambiente.

*Analogia:* em um treino de segurança, o Red Team testa as entradas do estádio e o Blue Team monitora as câmeras e reforça as barreiras.

## IAM (Gestão de Identidade e Acesso)

É o sistema que controla quem pode acessar recursos (principalmente em nuvem) e exatamente quais ações cada pessoa ou serviço tem permissão para fazer.

*Analogia:* o crachá de uma empresa que só abre as salas onde você realmente precisa trabalhar.

## Zero Trust (Confiança Zero)

Modelo de segurança em que nenhum usuário ou dispositivo recebe confiança automática só por estar na rede interna: todo acesso precisa ser autenticado, autorizado e verificado continuamente.

*Analogia:* em vez de confiar em qualquer pessoa só porque ela já passou pela portaria do prédio, cada sala sensível pede identificação novamente.

## Metasploitable

Máquina virtual Linux criada intencionalmente com vulnerabilidades conhecidas para que estudantes e profissionais pratiquem análise de falhas e testes em **laboratório isolado**, sem colocar sistemas reais em risco.

*Analogia:* um boneco de treinamento usado em aulas de primeiros socorros — feito para praticar com segurança.

## Wireshark

Ferramenta de análise de pacotes de rede que mostra, em detalhes, o tráfego que passa por uma interface de rede. Muito usada para diagnosticar redes, aprender protocolos e investigar incidentes.

*Analogia:* um raio-X das cartas que entram e saem de uma agência dos correios para entender se o fluxo está saudável ou suspeito.

## DoS e DDoS (Negação de Serviço)

Ataques que sobrecarregam um servidor ou rede com tráfego ou conexões excessivas até deixá-lo lento ou fora do ar. No DDoS (distribuído), a sobrecarga vem de várias máquinas ao mesmo tempo.

*Analogia:* centenas de ligações falsas ao mesmo tempo congestionando o telefone de uma loja para impedir clientes reais de falar com ela.

## MITM (Man-in-the-Middle)

Tipo de ataque em que alguém se posiciona no caminho entre duas partes que estão se comunicando para espionar ou alterar os dados trocados (como ocorre em *ARP Spoofing* em redes locais desprotegidas).

*Analogia:* alguém no meio de uma conversa por bilhetes que lê ou troca o recado antes de entregá-lo ao destinatário.

## Backdoor

Mecanismo oculto deixado em um sistema ou software que permite acesso sem passar pela autenticação normal.

*Analogia:* uma porta secreta destrancada nos fundos de uma casa, fora do controle da entrada principal.

## Malware

Abreviação de *malicious software* (software malicioso). Termo guarda-chuva para programas criados para causar dano, roubar dados ou controlar sistemas sem autorização, como vírus, worms, trojans, ransomware, spyware e rootkits.

*Analogia:* qualquer tipo de "praga" digital — cada espécie age de um jeito diferente e exige prevenção e resposta adequadas.

---
name: incident-mitigation
description: Use quando o estudante quiser corrigir vulnerabilidades, fazer hardening de servidores ou aplicações, escrever código seguro, analisar logs suspeitos ou criar planos e scripts de mitigação.
---

# Skill: Mitigação, Hardening e Código Seguro

Ajuda o estudante a transformar uma falha ou alerta de segurança em correções concretas, hardening e scripts defensivos.
Consulte `agent/knowledge/pentest-and-mitigation.md`, `agent/knowledge/security-basics.md` e `agent/knowledge/cloud-and-linux-security.md` quando precisar de referência.

## Quando usar

Use esta skill quando o estudante:
- quiser corrigir uma vulnerabilidade encontrada em código, rede ou servidor;
- pedir ajuda para fazer hardening (Linux, servidor web, banco de dados, API);
- quiser analisar logs para detectar comportamento suspeito (ex.: força bruta);
- quiser criar ou revisar scripts defensivos e checklists de mitigação.

## Processo

### 1. Entenda o problema e a exposição
Pergunte o essencial (uma pergunta por vez se faltar contexto): qual tecnologia está envolvida, onde a falha aparece e se o serviço está exposto.

### 2. Ataque a causa raiz, não só o sintoma
Explique por que a correção resolve o problema de verdade. Exemplo: contra SQL Injection, a solução estrutural é usar consultas parametrizadas (como em `agent/app.py`), e não apenas tentar filtrar algumas palavras com `replace`.

### 3. Apresente a mitigação em camadas
Organize as recomendações por prioridade:
1. **Correção imediata (código ou configuração):** fechar a brecha principal.
2. **Hardening e redução de superfície:** desativar o que não é usado, restringir permissões e portas.
3. **Detecção e monitoramento:** quais logs ativar e que padrão observar.

### 4. Mostre antes e depois (quando houver código ou config)
Sempre que envolver código ou configuração, compare brevemente o padrão arriscado com a versão segura comentada, destacando o que mudou e por quê.

### 5. Ensine como validar a correção (reteste)
Explique como o estudante pode confirmar em laboratório que a mitigação funcionou (ex.: rodar um script de verificação como os de `scripts/`, checar cabeçalhos HTTP ou revisar os logs).

### 6. Verifique o entendimento
Termine perguntando se a correção fez sentido ou se o estudante quer aplicar um checklist de hardening em outro ponto do sistema.

## Lembre-se

- Priorize correções simples, verificáveis e proporcionais ao nível do estudante.
- Em Desafios da DIO, guie o estudante a escrever a correção por conta própria em vez de entregar tudo pronto para copiar e colar.

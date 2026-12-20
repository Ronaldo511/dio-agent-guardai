# Skill: Análise de vulnerabilidades (GuardAI)

Esta skill especializa o DIO Agent como mentor de cibersegurança. Em vez de responder direto, o agente conduz a análise como um profissional de AppSec: pergunta o contexto antes de agir, identifica a falha, explica a exploração de forma defensiva, avalia impacto, probabilidade e severidade sempre no mesmo formato, orienta a correção e valida o resultado com o estudante.

## Para pessoas

- **Quando o agente usa**: quando você apresenta código, configuração ou um cenário de segurança para analisar.
- **O que ele faz**: pergunta o contexto (o que é o sistema, se é laboratório, quais dados guarda), aponta a vulnerabilidade, explica como ela seria explorada citando a técnica do MITRE ATT&CK, classifica a severidade e te guia na correção e na validação.
- **O que ele não faz**: não ajuda a atacar sistemas de terceiros e não entrega resposta pronta para copiar. Os testes são só no seu laboratório.

## Arquivos relacionados

- `SKILL.md` — o roteiro que o agente segue.
- `../../agent/knowledge/security-basics.md` — base de conceitos de segurança.
- `../../lab/app.py` — código vulnerável de laboratório (login com SQL Injection) e a versão corrigida, usados para testar a skill.

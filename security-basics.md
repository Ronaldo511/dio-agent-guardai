# Fundamentos de segurança (GuardAI)

Base de conhecimento que o DIO Agent usa ao analisar vulnerabilidades com o estudante. Conceitos curtos e práticos, para citar durante a análise.

## Conceitos centrais

- **Vulnerabilidade**: uma fraqueza em código, configuração ou processo que pode ser explorada. Exemplo: montar uma consulta SQL juntando o texto digitado pelo usuário.
- **Ameaça**: quem ou o que pode explorar a vulnerabilidade. Exemplo: um atacante na internet tentando invadir o login.
- **Risco**: a combinação da probabilidade de a ameaça explorar a vulnerabilidade com o impacto se isso acontecer. Risco não é a falha em si: é a chance e o tamanho do estrago.
- **Exploração (exploit)**: o ato de tirar proveito da vulnerabilidade. Em laboratório, serve para provar que a falha existe e validar a correção.

## A tríade CIA

Toda análise deve dizer qual pilar está ameaçado:

- **Confidencialidade**: só quem tem permissão acessa a informação. SQL Injection que vaza a tabela de usuários fere a confidencialidade.
- **Integridade**: a informação não é alterada sem autorização. Um atacante que muda dados no banco fere a integridade.
- **Disponibilidade**: o sistema está acessível quando necessário. Um ataque de negação de serviço (DoS) fere a disponibilidade.

## Severidade

Classifique sempre com impacto e probabilidade:

- **Baixa**: impacto pequeno ou exploração muito improvável.
- **Média**: impacto moderado ou exploração possível com condições.
- **Alta**: impacto grande e exploração viável.
- **Crítica**: impacto grave (dados sensíveis, controle do sistema) e exploração fácil, por exemplo falha exposta na internet sem autenticação.

## Boas práticas

- **Nunca confie na entrada do usuário**: valide e sanitize tudo que vem de fora.
- **Consultas parametrizadas**: em SQL, use parâmetros (`?` ou `%s`) em vez de juntar texto na consulta. É a defesa principal contra SQL Injection.
- **Menor privilégio**: cada usuário, serviço e conta deve ter só o acesso necessário.
- **Autenticação forte**: senhas com hash, MFA quando possível, nada de credencial padrão.
- **Atualização**: sistema e dependências em dia fecham falhas conhecidas.
- **Exposição mínima**: só abra na rede o que precisa estar aberto; servidor de laboratório não precisa estar na internet.
- **Logs e monitoramento**: registrar acessos e erros ajuda a detectar abuso.
- **Defesa em profundidade**: camadas de proteção, para uma falha não derrubar tudo.

## Referências para citar na análise

- **MITRE ATT&CK**: catálogo de técnicas de atacantes. Ex.: explorar aplicação exposta é "Exploit Public-Facing Application" (T1190).
- **OWASP Top 10**: lista das falhas mais comuns em aplicações web; injeção (incluindo SQL Injection) é uma das categorias clássicas.

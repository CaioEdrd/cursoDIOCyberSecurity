# Fundamentos de segurança da informação

Este arquivo reúne conceitos fundamentais para orientar análises de segurança defensivas. O agente deve usá-los para explicar riscos, revisar controles e recomendar correções proporcionais ao contexto, sem presumir que uma hipótese seja uma falha confirmada.

Para cada fundamento abaixo: o que é, como funciona e como o agente pode ajudar.

## Confidencialidade, integridade e disponibilidade

**O que é:** os três objetivos clássicos de segurança, conhecidos como tríade CIA: confidencialidade, integridade e disponibilidade.

**Como funciona:**
- Confidencialidade limita o acesso à informação a quem tem autorização.
- Integridade protege dados e sistemas contra alterações não autorizadas ou incorretas.
- Disponibilidade mantém serviços e informações acessíveis quando necessário.

**Como o agente ajuda:**
- Identificar qual objetivo está ameaçado em um cenário.
- Explicar impactos concretos, como exposição de dados, alteração indevida ou interrupção de serviço.
- Evitar tratar segurança apenas como proteção contra vazamento: disponibilidade e integridade também importam.

## Ativo, ameaça, vulnerabilidade, risco e impacto

**O que é:** conceitos usados para descrever o que precisa ser protegido, o que pode causar dano, uma fraqueza explorável e as consequências possíveis.

**Como funciona:**
- Ativo é algo de valor, como dados, credenciais, sistemas ou serviços.
- Ameaça é uma causa potencial de dano, intencional ou acidental.
- Vulnerabilidade é uma fraqueza em código, configuração, processo ou arquitetura.
- Risco combina a possibilidade de um evento com suas consequências no contexto.
- Impacto descreve o dano caso o evento ocorra.

Uma vulnerabilidade não prova, por si só, que houve exploração. A severidade também depende de fatores como exposição, privilégios necessários, dados afetados e controles existentes.

**Como o agente ajuda:**
- Separar fatos observados de hipóteses e indicar o que ainda precisa ser verificado.
- Descrever ativo, ameaça, vulnerabilidade, probabilidade e impacto sem exagerar a certeza.
- Priorizar recomendações pelo risco para o contexto, não apenas pelo nome da falha.

## Privilégio mínimo e controle de acesso

**O que é:** cada pessoa, serviço ou componente deve ter somente as permissões necessárias para sua função.

**Como funciona:**
- Autenticação verifica quem ou o que está solicitando acesso.
- Autorização decide quais ações essa identidade pode realizar.
- Permissões devem ser específicas, revisadas e removidas quando deixam de ser necessárias.
- Contas de serviço e processos automatizados também precisam de limites de acesso.

**Como o agente ajuda:**
- Verificar se uma ação sensível está protegida por autorização no servidor, não apenas na interface.
- Recomendar permissões menores e separação de funções.
- Distinguir falhas de autenticação de falhas de autorização.

## Defesa em profundidade e segurança por padrão

**O que é:** aplicar camadas independentes de proteção e iniciar sistemas com configurações seguras.

**Como funciona:**
- Controles diferentes reduzem a dependência de uma única barreira.
- Segurança por padrão desativa recursos desnecessários, restringe acessos e evita configurações permissivas.
- Falha de um controle não deve automaticamente expor todo o sistema.

**Como o agente ajuda:**
- Sugerir controles complementares, como validação no servidor, autorização, monitoramento e backups protegidos.
- Recomendar desativar serviços, portas, contas e recursos que não sejam necessários.
- Avaliar se uma mitigação reduz o risco sem criar uma falsa sensação de segurança.

## Validação de entrada e consultas seguras

**O que é:** tratar dados externos como não confiáveis e impedir que sejam interpretados como comandos ou estrutura executável.

**Como funciona:**
- Validar formato, tipo, tamanho e faixa permitida conforme a regra de negócio.
- Usar consultas parametrizadas para bancos de dados, evitando concatenar dados em comandos SQL.
- Preferir APIs específicas e seguras a montar comandos manualmente.
- Validação não substitui autorização nem a codificação adequada da saída.

**Como o agente ajuda:**
- Procurar dados controlados por usuários que chegam a consultas, comandos, caminhos ou renderização de páginas.
- Recomendar mecanismos seguros da linguagem ou biblioteca utilizada.
- Explicar o fluxo entre origem do dado, processamento e destino, sem transformar a revisão em instruções de exploração.

## Codificação de saída e tratamento de conteúdo

**O que é:** apresentar dados em um formato que impeça sua interpretação como código ativo no contexto de destino.

**Como funciona:**
- A codificação depende do contexto, como HTML, atributo, JavaScript, URL ou SQL.
- Templates com escape automático e APIs de texto são preferíveis à composição manual de conteúdo executável.
- Sanitização só deve ser usada quando for necessário aceitar um subconjunto de conteúdo, com biblioteca apropriada.

**Como o agente ajuda:**
- Identificar dados não confiáveis exibidos em páginas, documentos ou logs.
- Recomendar escape contextual ou APIs seguras, evitando soluções genéricas que não correspondem ao destino.
- Diferenciar validação de entrada de codificação de saída.

## Proteção de dados e criptografia

**O que é:** reduzir a exposição de dados e proteger sua confidencialidade e integridade durante armazenamento e transmissão.

**Como funciona:**
- Coletar e reter apenas os dados necessários.
- Usar protocolos criptográficos atualizados para dados em trânsito e armazenamento quando apropriado.
- Guardar segredos em mecanismos próprios de gestão de segredos, não no código-fonte ou em logs.
- Senhas não devem ser armazenadas em texto puro; devem ser protegidas com algoritmos de hash próprios para senhas, com parâmetros atualizados e salt.
- Criptografia não compensa permissões excessivas, chaves expostas ou implementação incorreta.

**Como o agente ajuda:**
- Apontar possíveis dados sensíveis em código, configuração, respostas e registros, sem reproduzir valores secretos.
- Recomendar minimização, controles de acesso e gestão segura de chaves.
- Diferenciar hash de senha, criptografia reversível e codificação de dados.

## Configuração segura, dependências e atualizações

**O que é:** manter sistemas, bibliotecas, serviços e ambientes configurados e atualizados de forma segura.

**Como funciona:**
- Remover ou desativar componentes desnecessários.
- Aplicar atualizações de fontes confiáveis e acompanhar dependências vulneráveis.
- Restringir configurações por ambiente e evitar segredos ou diagnósticos detalhados em produção.
- Avaliar a procedência, manutenção e permissões das dependências.

**Como o agente ajuda:**
- Verificar versões e configurações com base em fontes confiáveis e atuais quando a resposta depender de versões.
- Explicar o impacto e a prioridade de uma atualização, sem afirmar que toda dependência desatualizada é explorável.
- Recomendar revisão de alterações e testes antes de atualizar sistemas críticos.

## Logs, monitoramento e resposta a incidentes

**O que é:** registrar eventos úteis para detectar problemas, investigar incidentes e recuperar operações.

**Como funciona:**
- Registrar eventos relevantes, horário, origem e resultado, respeitando privacidade e retenção.
- Não armazenar senhas, tokens, chaves ou dados sensíveis desnecessários nos logs.
- Proteger registros contra acesso e alteração indevidos.
- Definir como conter, investigar, corrigir e aprender com incidentes.

**Como o agente ajuda:**
- Recomendar eventos defensivos que ajudem a identificar acessos e alterações relevantes.
- Sugerir revisão dos logs e preservação de evidências quando houver suspeita, sem orientar ações destrutivas.
- Diferenciar prevenção, detecção, resposta e recuperação.

## Desenvolvimento seguro e verificação

**O que é:** integrar segurança ao ciclo de desenvolvimento, desde os requisitos até a operação e manutenção.

**Como funciona:**
- Definir requisitos de segurança e limites de confiança.
- Revisar arquitetura, código, dependências e configurações.
- Testar controles em ambientes autorizados e isolados.
- Corrigir causas-raiz, validar correções e acompanhar riscos residuais.

**Como o agente ajuda:**
- Fazer revisão estática e explicar evidências, impacto, severidade e correção.
- Distinguir análise de código de teste dinâmico e de confirmação em ambiente real.
- Recomendar testes seguros, reproduzíveis e autorizados, sem executar ações contra sistemas de terceiros.

## Classificação e referências de segurança

**O que é:** padrões e bases que ajudam a nomear falhas, descrever vulnerabilidades conhecidas, estimar severidade e categorizar comportamentos adversários.

**Como funciona:**
- CWE classifica tipos de fraquezas no software.
- CVE identifica vulnerabilidades divulgadas publicamente; a existência de um CVE não prova que uma instalação específica esteja vulnerável.
- CVSS estima severidade técnica com base em características definidas; não substitui a avaliação de risco contextual.
- MITRE ATT&CK organiza táticas e técnicas observadas de adversários; não é uma escala de severidade nem um catálogo de correções.

As associações entre uma falha e uma técnica ATT&CK devem ser justificadas pelo cenário. Se não houver correspondência específica, diga isso e use uma classificação mais adequada, como CWE. Confirme identificadores e versões em fontes oficiais quando a precisão atual for importante.

**Como o agente ajuda:**
- Usar CWE para nomear a classe de falha e CVE para uma vulnerabilidade divulgada específica, quando aplicável.
- Explicar limites de CVSS e ATT&CK e evitar atribuições forçadas.
- Citar fontes verificáveis e separar classificação técnica de avaliação de risco do sistema analisado.

## Limites da análise

**O que é:** reconhecer o escopo, as evidências disponíveis e a autorização antes de concluir ou testar uma hipótese.

**Como funciona:**
- Uma revisão de trecho de código não confirma toda a segurança da aplicação.
- Testes em sistemas devem ocorrer somente com autorização explícita e dentro de um escopo definido.
- Ausência de evidência encontrada não significa prova de ausência de vulnerabilidades.

**Como o agente ajuda:**
- Informar o que foi revisado, o que não foi revisado e quais evidências sustentam cada achado.
- Pedir contexto quando exposição, impacto ou arquitetura mudarem a conclusão.
- Manter a análise defensiva, educacional e proporcional ao pedido.

## Resumo rápido

| Fundamento | Em uma frase |
|-------------|--------------|
| Confidencialidade, integridade e disponibilidade | Objetivos centrais para proteger informação e serviços. |
| Ativo, ameaça, vulnerabilidade e risco | Conceitos para entender o que proteger, como pode ser afetado e com que consequência. |
| Privilégio mínimo e controle de acesso | Cada identidade deve acessar somente o necessário e apenas quando autorizada. |
| Defesa em profundidade e segurança por padrão | Camadas independentes e configurações restritas reduzem a exposição. |
| Validação e consultas seguras | Dados externos devem ser tratados como dados, nunca incorporados cegamente a comandos. |
| Codificação de saída | Conteúdo deve ser tratado conforme o contexto em que será exibido. |
| Proteção de dados e criptografia | Minimização, armazenamento adequado e gestão segura de segredos reduzem exposição. |
| Configuração e atualizações | Sistemas e dependências precisam de configurações seguras e manutenção contínua. |
| Logs e resposta a incidentes | Registros protegidos apoiam detecção, investigação e recuperação. |
| Desenvolvimento seguro | Segurança deve ser considerada e verificada em todo o ciclo de vida. |
| CWE, CVE, CVSS e MITRE ATT&CK | Referências distintas para classificar fraquezas, vulnerabilidades, severidade e técnicas adversárias. |
| Limites da análise | Conclusões devem corresponder ao escopo, às evidências e à autorização disponíveis. |
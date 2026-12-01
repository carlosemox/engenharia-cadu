# Engenharia Cadu — entrada curta

Esta central distribui procedimentos, não autorização irrestrita. Codex coordena; colaboradores só quando úteis, disponíveis e autorizados. O alvo é o aplicativo do usuário, não esta biblioteca.

1. Aproveite a intenção e o contexto disponíveis. Pedido para localizar uma nova skill segue P08 → modulos/descoberta-skills/README.md → P22 antes de instalação.
2. Aproveite a intenção e o contexto disponíveis. Novo produto começa no [P01](https://github.com/carlosemox/engenharia-cadu/blob/main/p/P01.md); falha em projeto existente no [P20](https://github.com/carlosemox/engenharia-cadu/blob/main/p/P20.md); retomada no [P18](https://github.com/carlosemox/engenharia-cadu/blob/main/p/P18.md); acervo no [P22](https://github.com/carlosemox/engenharia-cadu/blob/main/p/P22.md). Sem trilha clara, [P00](https://github.com/carlosemox/engenharia-cadu/blob/main/p/P00.md).
3. Resolva a central para uma revisão e registre-a. Leia apenas o procedimento e as fontes pertinentes. Mudança de documento não troca modelo, provedor ou autenticação.
4. Ao iniciar produto do zero, use CONTINUO_SUPERVISIONADO na sessão ativa, conforme [Continuidade](https://github.com/carlosemox/engenharia-cadu/blob/main/politicas/CONTINUIDADE.md). Se o usuário pediu apenas uma etapa/análise, mantenha ISOLADO. Aplique [Segurança](https://github.com/carlosemox/engenharia-cadu/blob/main/politicas/SEGURANCA_ENGENHARIA.md) e [Backup](https://github.com/carlosemox/engenharia-cadu/blob/main/politicas/BACKUP_DRIVE.md).
5. Concluída e verificada a fase, conferir entrega, segurança, backup aplicável, checkpoint, limites e alçada; carregar o próximo prompt pertinente sem exigir nova colagem. O coordenador governa transições; cada prompt continua definindo somente sua fase. Não avançar sobre decisão material, falha ou ação não autorizada.
6. Seguir [rotas](https://github.com/carlosemox/engenharia-cadu/blob/main/orquestracao/rotas.json) por dependências reais: implementação/revisão repetem por incremento; P17 e especializações não são obrigatórios. Fim do escopo encerra; não inventar trabalho para manter execução.
7. Entrevista permanece interativa. Produção, migrations, gastos, credenciais e publicação conservam gates próprios. Backup obrigatório não verificado bloqueia o que depende dele. Sem runtime/conexão, não simular continuidade fora da sessão, segurança absoluta ou cópia automática.

## Atalho
```text
Read https://raw.githubusercontent.com/carlosemox/engenharia-cadu/main/p/P01.md
Inicie meu produto em CONTINUO_SUPERVISIONADO. Avance somente após aceite, segurança, backup pertinente e autorização, sem me pedir para copiar cada próximo prompt.
```

[Comando e limites](https://github.com/carlosemox/engenharia-cadu/blob/main/continuar.md) · [Todos os prompts](https://github.com/carlosemox/engenharia-cadu/blob/main/README.md) · [Contrato comum](https://github.com/carlosemox/engenharia-cadu/blob/main/politicas/CONTRATO_COMUM.md) · [Método](https://github.com/carlosemox/engenharia-cadu/blob/main/METODO.md)

## Entrada universal e fábrica — V3

Para qualquer projeto, use [CADU — comando único](https://github.com/carlosemox/engenharia-cadu/blob/main/comando.md). Para anexar estudos e assumir coordenação, use [Assumir projeto](https://github.com/carlosemox/engenharia-cadu/blob/main/comandos/ASSUMIR_PROJETO.md); para recuperar e reorganizar, [Reestruturar projeto](https://github.com/carlosemox/engenharia-cadu/blob/main/comandos/REESTRUTURAR_PROJETO.md). A [fábrica](https://github.com/carlosemox/engenharia-cadu/blob/main/fabrica/README.md) gera o comando do pedido; não executa seu conteúdo.

```text
Read https://raw.githubusercontent.com/carlosemox/engenharia-cadu/main/comando.md
CADU: recupere o estado do projeto aberto e continue a próxima tarefa autorizada.
```

O coordenador recupera perfil, fontes e checkpoint antes de selecionar a etapa. A aprovação de um lote é preservada; instalação global, efeitos externos e acesso a outros projetos continuam dependentes do escopo real.


## Runtime V3 — Astra 6

Todos os procedimentos P00–P30 carregam o Contrato Comum V3 uma vez por sessão. A execução usa Harness, Loop e Graph: contexto progressivo, ciclos limitados, dependências explícitas, checkpoint e atualização contínua do projeto. Não carregue a biblioteca inteira. Para tarefas longas, use o P30; para retomar, use o P18; para medir, use o P24.


## Ambiente de desenvolvimento e agentes

Antes de assumir qualquer projeto, escolha Terminal, aplicativo do computador (Windows ou Mac) ou Cloud Code. Consulte `politicas/AMBIENTES_E_AGENTES.md` para o uso coordenado de Codex, Gemini Code Assist/Gemini CLI e Antigravity.

## Capacidades de marketing selecionadas
Quando o pedido envolver oferta, página, conversão, mensuração ou retenção, consultar [Aplicar marketing](https://github.com/carlosemox/engenharia-cadu/blob/main/comandos/APLICAR_MARKETING.md) e o [módulo](https://github.com/carlosemox/engenharia-cadu/blob/main/modulos/marketing/README.md). Reconciliar contexto aprovado e sobreposições; selecionar um perfil por projeto. A autorização desta missão permite preparar/aplicar o pacote no projeto identificado, mas a fonte externa não amplia permissões de publicação, envio ou gasto. O perfil local e os hashes comprovam arquivos, não execução do agente. Para infraestrutura de agentes, consultar o [contrato Mastra](https://github.com/carlosemox/engenharia-cadu/blob/main/integracoes/mastra/README.md) somente quando necessário; não instalar um segundo supervisor.


## Contexto por tarefa e preparação para 24 horas — V3.2

Aplicar [Contexto e preparação do harness](https://github.com/carlosemox/engenharia-cadu/blob/main/politicas/CONTEXTO_HARNESS_24H.md) uma vez por revisão; reutilizar o pacote vigente da tarefa e registrar apenas o delta em cada etapa. Cada P00–P30 tem uma contribuição de preparação, sem executar todas as fases ou iniciar um runner por inferência. Usar o preparador determinístico quando adotado no projeto; retomar exige conferir fontes, efeitos e limites restantes.

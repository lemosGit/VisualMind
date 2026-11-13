# Modelo de Gestão de Tarefas — Estrutura de Documentação

=modeo de criacao de tarefa=
Este documento define **três peças** que trabalham juntas:

1. **Cartão de Tarefa** — como descrever uma tarefa antes de a fazer.
2. **Registo de Conclusão** — como documentar o que foi feito, para retomar sem perder contexto.
3. **Estrutura de pastas/ficheiros** — como organizar tudo isto num projeto.

---

## 1. Cartão de Tarefa (Modelo)

Usar este modelo sempre que criares uma nova tarefa. Copia o bloco abaixo para um ficheiro novo ou para a secção de tarefas do projeto.

```markdown
## [ID-XXX] Nome da Tarefa

**Estado:** 🔴 A Fazer | 🟡 Em Progresso | 🔵 Bloqueado | 🟢 Concluído
**Responsável:**
**Prioridade:** Alta | Média | Baixa
**Fase/Módulo:** (ex: Fase 2 - Integração SMB)
**Data de criação:**
**Data limite (se houver):**

### Descrição
O que é esta tarefa, em 2-4 frases. O "quê" e o "porquê" — não o "como".

### Contexto / Motivação
Porque é que esta tarefa existe agora. Que problema resolve ou que decisão a originou.

### Ficheiro(s) Entregável(is)
- Caminho exato do(s) ficheiro(s) a criar ou alterar (ex: `src/infra/smb/pysmb_client.py`)
- Documentação associada a produzir (ex: `FASE2_STEP4.md`)

### Dependências
- Tarefas que precisam estar concluídas antes desta (ID)
- Recursos externos necessários (acessos, credenciais, serviços a correr)

### Critérios de Aceitação (Definição de "Pronto")
- [ ] Critério 1 (testável/verificável)
- [ ] Critério 2
- [ ] Testes passam / documentação atualizada / revisão feita

### Notas Técnicas
Decisões de arquitetura, restrições, convenções a seguir (ex: "uma conexão por operação — thread-safety do Celery").

### Próximo Passo Sugerido (ao criar a tarefa)
Por onde começar, se for a primeira vez a atacá-la.
```

---

## 2. Registo de Conclusão (Modelo)

**Esta é a peça mais importante para retomar trabalho.** Preencher **sempre** ao terminar (ou pausar) uma tarefa — mesmo que não esteja 100% concluída.

```markdown
## [ID-XXX] Registo de Conclusão — Nome da Tarefa

**Data:**
**Estado final:** Concluído | Parcialmente concluído | Bloqueado

### O que foi feito
Lista objetiva do que foi implementado/decidido. Não é um resumo vago — são factos verificáveis.
- Implementado X em `ficheiro.py`
- Corrigido bug de Y
- Testada integração com Z

### Ficheiros alterados/criados
- `caminho/ficheiro1.py` — o que mudou
- `caminho/ficheiro2.md` — novo, documenta W

### Comandos executados (se relevante)
Comandos de migração, instalação, testes, etc., que outra pessoa (ou tu no futuro) precisaria repetir ou saber que já correram.
```bash
alembic upgrade head
pytest tests/
```

### Problemas encontrados e como foram resolvidos
Qualquer bug, decisão de troubleshooting ou "armadilha" que valha a pena não repetir.

### O que falta (se não concluído)
Descrição exata do que resta. Não escrever "falta terminar" — escrever o passo concreto.

### Próximo passo exato
A frase que dirias a ti mesmo na próxima sessão para retomar sem reler tudo:
> "Continuar em `pysmb_client.py`, linha X, falta tratar o timeout de conexão quando o share `ARTIGOS` está indisponível."

### Ligação com outras tarefas
Esta tarefa desbloqueia ou impacta que outras tarefas (IDs)?
```

---

## 3. Estrutura de Pastas/Ficheiros no Projeto

Sugestão de organização, compatível com o padrão que já usas (`FASE2_STEPN.md`):

```
projeto/
├── docs/
│   ├── TAREFAS.md              ← índice central de todas as tarefas (ver secção 4)
│   ├── STATUS_ATUAL.md         ← "onde estou agora" (ver secção 5)
│   ├── FASE1/
│   │   ├── FASE1_STEP1.md      ← cartão de tarefa + registo de conclusão juntos
│   │   ├── FASE1_STEP2.md
│   │   └── FASE1_RESUMO.md     ← resumo da fase quando fechada
│   ├── FASE2/
│   │   ├── FASE2_STEP1.md
│   │   ├── FASE2_STEP2.md
│   │   └── ...
│   └── DECISOES.md             ← decisões de arquitetura transversais (ADR simplificado)
```

**Regra prática:** cada ficheiro `FASEn_STEPm.md` contém **os dois blocos** (Cartão de Tarefa no topo + Registo de Conclusão no fim do mesmo ficheiro). Assim, ao abrir o ficheiro, vês de imediato o que era suposto fazer e o que efetivamente foi feito — sem precisar de saltar entre documentos.

---

## 4. `TAREFAS.md` — Índice Central (Modelo)

Uma tabela simples no topo do projeto, para veres o panorama geral sem abrir cada ficheiro:

```markdown
# Índice de Tarefas

| ID  | Tarefa                        | Fase | Estado | Ficheiro                  | Responsável |
|-----|--------------------------------|------|--------|----------------------------|-------------|
| 001 | Configurar Alembic             | F2   | 🟢     | FASE2/FASE2_STEP1.md       | João        |
| 002 | Implementar PySMBClient         | F2   | 🟢     | FASE2/FASE2_STEP2.md       | João        |
| 003 | Ligar Celery à ingestão SMB     | F2   | 🟡     | FASE2/FASE2_STEP3.md       | João        |
| 004 | Testes de integração SMB real   | F2   | 🔴     | FASE2/FASE2_STEP4.md       | João        |
```

Atualizar esta tabela é o **primeiro** e o **último** passo de qualquer sessão de trabalho.

---

## 5. `STATUS_ATUAL.md` — "Onde Estou Agora" (Modelo)

Este ficheiro é atualizado no fim de **cada sessão** de trabalho, independentemente da tarefa. É o primeiro ficheiro a abrir quando retomas o projeto.

```markdown
# Status Atual do Projeto

**Última atualização:** DD/MM/AAAA

## Tarefa em curso
[ID-XXX] Nome da tarefa — ver `FASE2/FASE2_STEP3.md`

## Onde parei exatamente
Frase direta e concreta (copiar do "Próximo passo exato" do registo de conclusão mais recente, ou do estado intermédio se ainda não terminaste).

## Bloqueios ativos
- Nenhum / Descrever o que está a impedir avançar

## Ambiente / Estado técnico
Qualquer coisa que precises de saber para o ambiente funcionar (ex: "servidor SMB 172.16.25.176 tem de estar acessível", "Redis a correr para Celery").
```

---

## Porquê esta estrutura funciona

- **Cartão de Tarefa** = contrato claro do que fazer antes de começar (evita ambiguidade).
- **Registo de Conclusão** = memória externa do que aconteceu (evita "porque é que eu fiz isto assim?").
- **`TAREFAS.md`** = visão macro, útil para planeamento e para GET'ON/apresentações.
- **`STATUS_ATUAL.md`** = ponto de entrada único — abres um ficheiro e sabes exatamente por onde continuar, sem reconstruir contexto mentalmente.

Isto é essencialmente uma versão leve de Kanban + ADR (Architecture Decision Records), adaptada ao teu fluxo de documentação em Markdown por fase/step.

# Convites Inteligentes — Ideia, Estrutura e Roteiro de Implementação

> Plataforma para criar, distribuir, controlar e validar convites de eventos (digitais e impressos) com QR Code único, pensada para o contexto angolano e com o **WhatsApp** como canal principal.

---

## 1. O problema (como é hoje)

Fluxo tradicional:

1. Cliente vai à gráfica e explica o modelo.
2. Designer cria o convite.
3. Cliente define a quantidade a imprimir.
4. Gráfica imprime.
5. Cliente entrega à mão.

**Dores reais:**

### site para modelo de convites
[[  https://www.magnific.com/br]]

| Dor | Consequência |
|---|---|
| Convites não ligados a pessoa/mesa/categoria | Confusão na distribuição de lugares |
| Ninguém sabe a quem já foi entregue cada convite | Convites duplicados ou esquecidos |
| Convites perdidos | Não há como anular nem reemitir com segurança |
| Controlo manual na porta | Filas, discussões, convidados falsos / cópias |
| Sem contagem em tempo real | Organizador não sabe quantos já chegaram |

---

## 2. A solução em uma frase

> O organizador cria o evento, define categorias e lugares, regista os convidados; o sistema gera **um convite com ID único e QR Code por convidado**, envia por **WhatsApp**, permite **imprimir** com o mesmo QR, e na porta o QR é **validado e marcado como usado**.

---

## 3. Contexto angolano — o que a pesquisa indica

Dados encontrados (valores aproximados; confirmar antes de usar em apresentações):

- **Internet:** cerca de 17,6 milhões de utilizadores no fim de 2025, penetração de ~44,8 % (DataReportal/Kepios). Ou seja, **mais de metade da população ainda não usa internet regularmente**.
- **Smartphones:** estimativa de ~13,9 milhões de utilizadores em 2025 (Statista, valor modelado).
- **Conexões móveis vs. internet:** há um grande desfasamento entre pessoas com telemóvel e pessoas com internet — muitos convidados terão telemóvel básico ou dados limitados.
- **WhatsApp:** é a app de mensagens dominante em Angola (um levantamento de quota de mercado em sites angolanos aponta ~85 %; é um indicador indireto, mas coerente com o uso corrente).
- **WhatsApp Business Platform (API oficial):** a Meta cobra **por mensagem de template entregue**, com preço por categoria (marketing, utilidade, autenticação) e por país/região; a partir de **1 de outubro de 2026** também passa a cobrar mensagens enviadas dentro da janela de 24 h. Convém consultar a tabela de preços atual antes de fixar o preço ao cliente.

### Implicações práticas para o desenho

1. **WhatsApp primeiro.** O convidado já tem a app; não é preciso instalar nada.
2. **Convite leve.** Ligação internet fraca/cara → página pequena, sem vídeos pesados, QR também como **imagem** enviada diretamente (funciona mesmo sem abrir link).
3. **Validação na porta tem de funcionar com internet fraca ou sem internet** (salões, quintas, igrejas). → Modo offline é requisito, não luxo.
4. **Nem todos têm smartphone.** → Convite impresso com QR + lista de contingência por nome/código curto.
5. **Pagamentos locais:** Multicaixa Express (referência/pagamento), transferência bancária e dinheiro/comprovativo manual na fase inicial; carteiras móveis e gateways locais numa fase posterior (verificar disponibilidade e custos atuais).

---

## 4. App ou site? Recomendação

| Opção | Prós | Contras | Veredito |
|---|---|---|---|
| **Site responsivo / PWA** | Um só código; sem Play Store; atualiza na hora; abre por link no WhatsApp; PWA instala no ecrã inicial e pode funcionar offline | Câmera/offline exigem cuidado; menos "peso" percebido | **Melhor ponto de partida** |
| **App nativa (Android)** | Câmera e offline robustos; boa para porteiros | Custo de publicação/manutenção; iOS é minoria, mas existe; instalação pesa em dados | Fase posterior, só para o **scanner** se o PWA não bastar |
| **Só WhatsApp (chatbot)** | Zero fricção para convidado | Pouco controlo visual para o organizador; custo por mensagem | Complemento, não substituto |
| **USSD / SMS** | Funciona em telemóvel básico | Integração com operadoras é burocrática e cara | Só se houver parceria futura |

### Decisão sugerida

- **Organizador:** painel web (PWA) — criar evento, convidados, mesas, estatísticas, pedir impressão.
- **Convidado:** **link único** abrindo uma página leve com o convite + QR (recebido por WhatsApp). Sem login.
- **Porta:** o mesmo PWA com **modo scanner** (câmera do telemóvel), com **cache offline** da lista de convites do evento.
- **Mais tarde:** app Android dedicada ao scanner, se necessário.

---

## 5. Utilizadores e papéis

| Papel | O que faz |
|---|---|
| **Organizador (cliente)** | Cria evento, define categorias/mesas, carrega convidados, envia convites, acompanha presenças |
| **Convidado** | Recebe convite, vê detalhes, confirma presença (RSVP), apresenta QR |
| **Porteiro / Recepção** | Lê QR, valida entrada, regista chegada |
| **Gráfica / Designer** (opcional) | Recebe pedido de impressão com ficheiros prontos e quantidades |
| **Administrador da plataforma** | Gere contas, planos, suporte |

---

## 6. Funcionalidades por fase

### Fase 1 — MVP (o mínimo que já resolve o problema)

1. Criar conta / login do organizador (telefone + código por WhatsApp ou e-mail).
2. Criar **evento**: nome, tema, data, hora, local, descrição.
3. Definir **categorias** (Família noiva, Família noivo, Amigos, VIP, Staff…) com **nº de lugares** cada.
4. Registar **convidados**: nome, telefone, categoria, nº de acompanhantes permitidos, mesa (opcional). Importação por **Excel/CSV**.
5. Gerar **convite digital** por convidado: ID único + QR + página do convite (modelo escolhido).
6. **Enviar por WhatsApp** de forma simples (link `wa.me` com mensagem pré-preenchida — ver §9.1).
7. Painel: **estado de cada convite** (criado → enviado → visto → confirmado → entrou / cancelado).
8. **Scanner na porta**: ler QR → "Válido / Já usado / Cancelado / Inválido".
9. Contagem: convidados totais, enviados, confirmados, presentes, lugares livres por categoria.
10. **Cancelar / reemitir** convite (o QR antigo deixa de valer).

### Fase 2 — Operação real

- Modo **offline** no scanner com sincronização posterior.
- **RSVP** (confirmar/recusar) com limite de acompanhantes.
- Atribuição visual de **mesas** (arrastar convidados para mesas) e lista de mesas para impressão.
- **Pedido de impressão** dentro do sistema: escolher modelo, quantidade, papel; exportar **PDF com QR** (um por página ou em folha A4 de vários) e CSV de numeração.
- Vários porteiros em simultâneo, com registo de quem validou e a que hora.
- Relatório pós-evento (PDF/Excel).
- Lembretes automáticos por WhatsApp (véspera do evento).

### Fase 3 — Crescimento

- **WhatsApp Business API oficial** (envio em massa automatizado, estados de entrega/leitura, respostas "Confirmo"/"Não vou").
- **Marketplace de modelos** de convite (casamento, aniversário, batizado, corporativo, fim de ano).
- **Parcerias com gráficas**: a gráfica recebe o pedido, produz e atualiza o estado.
- Pagamentos integrados e planos pagos.
- Convite com mapa/localização, lista de presentes, galeria pós-evento.
- Check-in por **código curto** (ex.: `K7M-29X`) para quem perdeu o QR.
- Pulseiras / cartões NFC (opcional, eventos grandes).

---

## 7. Fluxos principais

### 7.1 Criação e envio

```
Organizador cria evento
   → define categorias e lugares
   → importa/adiciona convidados
   → sistema gera convite + QR por convidado
   → organizador escolhe: [Enviar WhatsApp] ou [Imprimir] ou ambos
   → estado do convite é atualizado
```

### 7.2 Dia do evento

```
Convidado mostra QR (ecrã ou papel)
   → porteiro lê com o PWA
   → sistema verifica assinatura + estado
   → VÁLIDO: mostra nome, categoria, mesa, nº de pessoas → "Registar entrada"
   → JÁ USADO: mostra hora da 1.ª entrada → alerta
   → CANCELADO / INVÁLIDO: bloqueia
```

### 7.3 Convite perdido

```
Organizador abre o convidado → "Cancelar e reemitir"
   → QR antigo passa a CANCELADO
   → novo QR é gerado e reenviado
```

---

## 8. Modelo de dados (simples)

```
User            (id, nome, telefone, email, papel)
Event           (id, owner_id, nome, tema, data_hora, local, descricao, estado)
Category        (id, event_id, nome, lugares_total, cor)
Table           (id, event_id, nome/numero, capacidade)
Guest           (id, event_id, category_id, table_id?, nome, telefone,
                 max_pessoas, notas)
Invitation      (id, guest_id, token_publico, codigo_curto, estado,
                 enviado_em, visto_em, confirmado_em, cancelado_em,
                 versao)                 -- versao sobe ao reemitir
CheckIn         (id, invitation_id, scanner_user_id, hora, pessoas_entraram,
                 dispositivo, offline: bool)
PrintOrder      (id, event_id, modelo, quantidade, estado, ficheiro_pdf,
                 gráfica_id?)
MessageLog      (id, invitation_id, canal, estado, hora)
```

**Estados do convite:** `criado → enviado → visto → confirmado → utilizado` e ramos `cancelado`, `expirado`, `recusado`.

---

## 9. Pontos técnicos importantes

### 9.1 WhatsApp — duas vias

| Via | Como funciona | Quando usar |
|---|---|---|
| **Link `wa.me` / partilha** | O sistema abre o WhatsApp do organizador com texto + link do convite já preenchidos; o organizador carrega em "enviar" | **MVP**: zero custo por mensagem, zero aprovação da Meta |
| **WhatsApp Business Platform (API oficial / Cloud API)** | Envio automático por templates aprovados; estados de entrega/leitura; respostas do convidado entram no sistema | **Fase 3**: custa por mensagem entregue; exige conta Business verificada e templates aprovados |

Evitar soluções **não oficiais** (automação de contas pessoais): risco de bloqueio do número e quebra dos termos do WhatsApp.

### 9.2 QR seguro (anti-fraude)

- O QR **não** deve conter dados do convidado em texto simples.
- Conteúdo recomendado: `https://teudominio.ao/c/<token>` **ou** um **token assinado** (HMAC/JWT curto) com `invitation_id` + `versao`.
- A **assinatura** permite ao scanner offline confirmar que o QR foi emitido pelo sistema, mesmo sem internet.
- O **estado "já usado"** é a segunda defesa: o primeiro scan marca a entrada; repetições alertam.
- **Reemissão** incrementa `versao` → QRs antigos falham.
- Opcional: limite de scans por convite (ex.: casal = 2 entradas com 1 QR).

### 9.3 Modo offline do scanner

1. Antes do evento, o PWA descarrega a lista (IDs, nomes, categorias, estado) e guarda em IndexedDB.
2. Na porta, valida localmente; grava check-ins em fila.
3. Quando houver rede, sincroniza e resolve conflitos (regra: **primeiro check-in por hora vence**).
4. Se houver mais de um porteiro offline, conflitos de "entrada dupla" são sinalizados no relatório (não bloqueados na hora).

### 9.4 Impressão com QR

- Gerar **PDF em alta resolução** (300 dpi) com QR em vetor, margem de segurança e contraste alto (preto sobre fundo claro).
- Tamanho mínimo recomendado do QR impresso: ~2,5 × 2,5 cm.
- Numeração visível junto ao QR (código curto) para contingência.
- Fornecer à gráfica: PDF + CSV (nº, nome, mesa) para impressão com **dados variáveis**.
- Testar **sempre** uma amostra impressa antes da tiragem completa.

### 9.5 Contingências na porta

- Lista impressa/tabela por nome como plano B.
- Pesquisa por nome ou telefone no scanner.
- Código curto digitado manualmente.
- Perfil "supervisor" para autorizar entradas excecionais (com registo).

---

## 10. Stack tecnológica sugerida (simples e barata)

| Camada | Sugestão | Porquê |
|---|---|---|
| Front-end | **Next.js** (React) como PWA | Um só projeto para painel, convite público e scanner |
| Back-end / BD | **Supabase** (Postgres + Auth + Storage + Realtime) *ou* FastAPI + PostgreSQL | Rápido para MVP; tempo real para contadores |
| QR | Biblioteca `qrcode` (gerar) e `html5-qrcode` / `zxing-js` (ler) | Funcionam no browser |
| PDF | `pdf-lib` / `reportlab` / HTML→PDF | Convites imprimíveis |
| Assinatura | HMAC-SHA256 com chave secreta no servidor | Token verificável |
| WhatsApp | Links `wa.me` (MVP) → Cloud API (Fase 3) | Custo gradual |
| Alojamento | Vercel/Render/VPS; domínio `.ao` ou `.com` | Simples; avaliar latência para Angola |
| Armazenamento | Imagens otimizadas (WebP), convite < 300 KB | Poupa dados do convidado |

> Dado o teu histórico com Next.js, Supabase e FastAPI, qualquer das duas combinações encaixa.

---

## 11. Modelo de negócio (ideias)

- **Por evento / por convite**: ex. pacotes até 50, 100, 300, 500 convites.
- **Extras pagos**: impressão com QR, modelo personalizado, lembretes por WhatsApp, equipa de porteiros, relatório.
- **Comissão de gráficas parceiras** em pedidos de impressão.
- **Plano para recorrentes**: salões de festas, igrejas, empresas de eventos, assessores de casamento.
- **Primeiros clientes ideais:** casamentos, batizados, aniversários de 18/50, eventos corporativos e igrejas.

---

## 12. Riscos e como mitigar

| Risco | Mitigação |
|---|---|
| Sem internet no local | Scanner offline + lista de contingência |
| Convidado sem smartphone | Convite impresso com QR + código curto |
| Fraude (print do QR partilhado) | Estado "usado" + assinatura + (opcional) validar nome ao entrar |
| Custo de mensagens WhatsApp | Começar com `wa.me`; só migrar para API quando o volume compensar |
| Dados pessoais (nomes, telefones) | Consentimento do organizador, acesso por papel, não expor lista no convite público, política de apagar dados após o evento |
| Gráfica imprime com QR ilegível | Guia de impressão + prova obrigatória |
| Bateria do telemóvel do porteiro | Dois dispositivos + power bank |

---

## 13. Plano de execução sugerido

| Semana | Entrega |
|---|---|
| 1 | Modelo de dados, autenticação, CRUD de evento/categorias/convidados |
| 2 | Geração de convite + QR assinado + página pública do convite |
| 3 | Envio por `wa.me`, estados do convite, painel com contadores |
| 4 | Scanner PWA (online) + cancelar/reemitir |
| 5 | Exportação PDF para impressão + importação Excel |
| 6 | Modo offline + teste real num evento pequeno (piloto) |

**Piloto:** escolher 1 evento real (família/amigos), medir tempo na porta, erros de leitura e feedback do organizador.

---

## 14. Primeiros passos práticos

1. Validar o problema com **3–5 organizadores e 2 gráficas** (perguntas: quanto gastam, quantos convites, o que mais falha).
2. Desenhar 2–3 **modelos de convite** simples e bonitos (casamento, aniversário, corporativo).
3. Construir o **MVP da Fase 1** sem pagamentos nem API oficial.
4. Testar o scanner em condições reais (pouca luz, ecrã riscado, QR impresso).
5. Só depois: automatizar WhatsApp, pagamentos e parcerias.

---

## 15. Nome e identidade (sugestões para brainstorming)

`Convitei` · `QRConvite` · `Entrada Certa` · `Convite+` · `PortaAberta` · `Kuvita`

*(verificar disponibilidade de domínio e marca em Angola antes de decidir)*

---

### Fontes consultadas
- DataReportal / Kepios — *Digital 2026: Angola* (utilizadores de internet)
- Statista — *Smartphones – Angola* (estimativa de utilizadores)
- Meta for Developers — *Pricing on the WhatsApp Business Platform*
- Guias de preços WhatsApp Business (Courier, SleekFlow) — alteração de cobrança em 1 de outubro de 2026
- Forbes África Lusófona — dados sobre conexões móveis vs. internet em Angola



	-onde ficam salval as configurações do claude code a nivel global?

` Existem ficheiro como ` *~./claude/settings.json * ~/.claude.json: sendo que *


	-settings.json : voce edita para configurar como o claude se comporta 
	-.claude.json : gerenciado automaticamente pela CLI, nao edite manualmente
#### Aplicão a nivel de Projeto
```
# exemplo de aplicação de um projeto

.claude
	- agents/
	- rules/
	- skills/
	- worktress/
```
---
### 3 - Claude.md
---
`arquivo markdown que persiste algumas regras de utilização em todo uso
Normalmente utilizado para descrever o sistema de forma Geral`

---
#### 4 - Janela de Contexto
---
quantidade: `a quantidade de informação que o modelo pode se lembrar em Tokens `
*para o claude Code -> 200 000 Tokens*
`inclusive podemos Consultar`/context : para o `Claude Code`
` recomendações: Pesquisar Skill para limpezas de Janelas de Contextos `

---
#### 5 - Skills
---
`certas capacidade reutilizaveis` ler a documentação da `skills.sh`
`existe uma possibilidade para criação de skills com o proprio claude_Code`

*Bonus: *
```.c 
# comandos de Skill:
/btw: fazer uma questão enquanto esta a resolver algumas tarefas
/plan -> 
/model -> ver o modelo utilizado
/efforce -> selecionar o esforco de uma determinada tarefa
---
```

---
#### 6 - MCP
---
` um modelo ou protocolo de comunicação de uma IA com outros servidores`

`/MCP - Mostrar todos os MCPs configurado  `
`adicionando MCP:`
```
claude mcp add -- "pesquisar como adicionar a cada mcp"
```

---
  #### 7 - CLI
  ---
  `utilizar CLI para comunicação exterior das aplicações `
  


##### referencias
	https://www.youtube.com/watch?v=sT2Zs7EonyU






	
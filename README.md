# Roteiro: buscar, editar e deletar alunos

Dec 11, 2026 · @Gabriel

Projeto: cadastro da academia **Pano Bianco** (arquivo `cadastro_academia.py`). Este roteiro explica o que cada nova função precisa fazer, passo a passo, com exemplos de como o programa deve se comportar no terminal. A ideia é que você escreva o código sozinho — aqui não tem código pronto.

## 1. O que você já tem

- Uma lista chamada `alunos`, onde cada aluno é um **dicionário** com as chaves `matricula`, `nome`, `idade`, `plano` e `modalidade`.
- Os dicionários `planos` e `modalidades`, que traduzem o número digitado ("1", "2"...) para o nome ("mensal", "musculação"...).
- A função `cadastrar()`, que pede os dados e adiciona um aluno novo na lista.

Todas as funções novas vão trabalhar em cima da lista `alunos`. Para os exemplos abaixo, imagine que já cadastramos estes três alunos:

| Matrícula | Nome | Idade | Plano | Modalidade |
| --- | --- | --- | --- | --- |
| 1 | Ana Souza | 25 | mensal | musculação |
| 2 | Bruno Lima | 30 | anual | yoga |
| 3 | Carla Dias | 19 | trimestral | dança |

## O que você vai usar

Tudo neste roteiro usa só o que foi visto nas aulas 1 a 10. Nada de comando novo.

| Conceito | Para que serve aqui | Aula |
| --- | --- | --- |
| `input()` e `int()` | Ler a matrícula e converter para número | 1 |
| `if`, `elif`, `else`, `==`, `!=` | Comparar matrículas, escolher a opção do menu, confirmar s/n | 2, 3 e 7 |
| `for` sobre a lista e `append` | Percorrer os alunos e montar listas novas | 4 |
| Contador, "maior valor" e `None` | Contar resultados, achar a maior matrícula, marcar "não encontrei" | 5 |
| `while` com menu | Repetir o menu até o usuário sair | 7 |
| `def`, parâmetros e `return` | Funções que devolvem um aluno ou uma lista | 8 e 9 |
| Dicionário: `aluno["nome"]` e `in` | Ler e trocar dados do aluno, ver se um plano existe | 10 |

## Como entregar cada funcionalidade (Git)

Cada funcionalidade deste roteiro é feita numa **branch própria**, criada a partir da `master`. Assim, se algo der errado em uma funcionalidade, as outras não são afetadas.

| Funcionalidade | Nome da branch |
| --- | --- |
| Menu | `feature/menu` |
| Buscar aluno | `feature/buscar-aluno` |
| Editar aluno | `feature/editar-aluno` |
| Deletar aluno | `feature/deletar-aluno` |

Para cada funcionalidade, siga sempre esta ordem:

1. Volte para a `master` e atualize: `git checkout master` e depois `git pull origin master`.
2. Crie a branch da funcionalidade: `git checkout -b <branch>`.
3. Escreva e teste a funcionalidade.
4. Adicione os arquivos alterados: `git add .`
5. Registre as mudanças: `git commit -m "commit"`. Troque "commit" por uma mensagem que diga o que foi feito, como "adiciona busca de aluno por matrícula".
6. Envie a branch para o GitHub: `git push origin <branch>`.

Exemplo completo para a busca:

```
git checkout master
git pull origin master
git checkout -b feature/buscar-aluno
(escreve e testa a função de buscar)
git add .
git commit -m "adiciona busca de aluno por matrícula"
git push origin feature/buscar-aluno
```

Só comece a próxima funcionalidade depois de enviar a anterior. Se a branch nova precisar do que foi feito na anterior (por exemplo, editar usa a função auxiliar da busca), ela precisa estar na `master` antes: combine com o professor o merge.

## 2. Antes de tudo: um menu

Hoje o programa chama `cadastrar()` duas vezes e termina. Para testar buscar, editar e deletar, crie um **menu que se repete** até o usuário escolher sair.

Passo a passo:

1. Mostre as opções na tela.
2. Leia a opção digitada.
3. Conforme a opção, chame a função certa.
4. Volte a mostrar o menu, até o usuário digitar 0.

Exemplo no terminal:

```
=== Academia Pano Bianco ===
1 - Cadastrar aluno
2 - Listar alunos
3 - Buscar aluno
4 - Editar aluno
5 - Deletar aluno
0 - Sair
Escolha uma opção: 3
```

Dica: pense em qual estrutura de repetição continua rodando "enquanto" a opção for diferente de 0.

## 3. Buscar aluno

**Objetivo:** encontrar um aluno na lista e mostrar os dados dele.

Faça a busca **por matrícula** (obrigatório) e, se quiser ir além, **por nome**.

### Busca por matrícula — passo a passo

1. Peça ao usuário o número da matrícula.
2. Lembre que o `input` sempre devolve texto, e a matrícula foi guardada como número. Converta antes de comparar.
3. Percorra a lista `alunos`, um aluno por vez.
4. Para cada aluno, compare a matrícula dele com a digitada.
5. Se for igual, mostre os dados e pare de procurar.
6. Se terminar a lista sem achar, mostre "Aluno não encontrado".

Exemplo — aluno encontrado:

```
Digite a matrícula: 2
Matrícula: 2
Nome: Bruno Lima
Idade: 30
Plano: anual
Modalidade: yoga
```

Exemplo — aluno não encontrado:

```
Digite a matrícula: 7
Aluno não encontrado.
```

### Busca por nome (desafio)

- Percorra a lista e compare o nome de cada aluno com o nome digitado usando `==`.
- Lembre da aula 2: `"ana" == "Ana"` dá `False`. O nome precisa ser digitado exatamente como foi cadastrado.
- Pode haver mais de um aluno com o mesmo nome, então não pare no primeiro: mostre todos.
- Use uma variável contadora (aula 5) para saber quantos achou. Se no fim ela continuar 0, mostre "Nenhum aluno encontrado".

Exemplo:

```
Digite o nome: Ana Souza
Matrícula 1 - Ana Souza | 25 anos | mensal | musculação

Digite o nome: ana souza
Nenhum aluno encontrado.
```

### Dica importante: uma função auxiliar

Editar e deletar também precisam **achar o aluno pela matrícula** antes de fazer qualquer coisa. Em vez de repetir esse trecho três vezes, crie uma função que recebe uma matrícula e **devolve** (com `return`) o dicionário do aluno — ou `None` se não encontrar. Depois, buscar, editar e deletar usam essa mesma função.

## 4. Editar aluno

**Objetivo:** alterar um ou mais dados de um aluno que já existe. A matrícula **não** pode ser alterada.

Passo a passo:

1. Peça a matrícula e use a função auxiliar para encontrar o aluno.
2. Se não encontrar, avise e volte ao menu.
3. Mostre os dados atuais do aluno.
4. Pergunte qual campo ele quer alterar: nome, idade, plano ou modalidade.
5. Peça o novo valor e troque o valor daquela chave no dicionário.
6. Mostre os dados atualizados para confirmar.

Cuidados:

- **Idade** precisa ser número, igual no cadastro.
- **Plano** e **modalidade**: mostre as opções e peça o número, como no cadastro. Guarde o **nome** ("anual"), não o número ("3").
- Como o aluno é um dicionário dentro da lista, alterar o dicionário já altera o aluno dentro da lista. Não precisa remover e adicionar de novo.

Exemplo no terminal:

```
Digite a matrícula do aluno: 1
Dados atuais: Ana Souza | 25 anos | mensal | musculação

O que deseja alterar?
1 - Nome
2 - Idade
3 - Plano
4 - Modalidade
Opção: 3
Planos da academia: 1 - mensal, 2 - trimestral, 3 - anual
Novo plano: 3

Aluno atualizado: Ana Souza | 25 anos | anual | musculação
```

Desafio: em vez de perguntar o campo, pergunte todos os dados em sequência e deixe o usuário apertar Enter (sem digitar nada) para **manter** o valor antigo.

```
Nome [Ana Souza]: 
Idade [25]: 26
Plano [mensal]: 
Modalidade [musculação]: 
Aluno atualizado: Ana Souza | 26 anos | mensal | musculação
```

## 5. Deletar aluno

**Objetivo:** remover um aluno da lista, com confirmação para evitar acidentes.

Passo a passo:

1. Peça a matrícula e use a função auxiliar para encontrar o aluno.
2. Se não encontrar, avise e volte ao menu.
3. Mostre os dados do aluno que será removido.
4. Pergunte se tem certeza (s/n).
5. Se a resposta for "s", remova o aluno da lista e avise. Se for outra coisa, cancele.

Exemplo — confirmando:

```
Digite a matrícula do aluno: 3
Aluno: Carla Dias | 19 anos | trimestral | dança
Tem certeza que deseja deletar? (s/n): s
Aluno removido com sucesso!
```

Exemplo — cancelando:

```
Digite a matrícula do aluno: 3
Aluno: Carla Dias | 19 anos | trimestral | dança
Tem certeza que deseja deletar? (s/n): n
Operação cancelada.
```

Como tirar o aluno da lista usando só o que você já viu: monte uma **lista nova** sem ele.

1. Crie uma lista vazia antes do `for` ("nasce fora, cresce dentro", aula 5).
2. Percorra `alunos` com `for`.
3. Para cada aluno, se a matrícula dele for **diferente** (`!=`) da que vai ser deletada, adicione-o na lista nova com `append`.
4. No fim, a função devolve a lista nova com `return`.
5. No menu, guarde o que a função devolveu na própria variável `alunos`. Assim a lista antiga é trocada pela nova, já sem o aluno.

Se o usuário cancelar, ou a matrícula não existir, a função devolve a lista `alunos` do jeito que estava.

### Atenção: um bug escondido na matrícula

Hoje a matrícula é calculada pelo **tamanho da lista mais 1**. Veja o que acontece depois de deletar:

1. Temos Ana (1), Bruno (2) e Carla (3).
2. Deletamos o Bruno. Sobram 2 alunos na lista.
3. Cadastramos o Diego: o tamanho da lista é 2, então ele recebe a matrícula **3**.
4. Agora Carla e Diego têm a matrícula 3!

Como resolver: em vez do tamanho da lista, use a **maior matrícula que existe, mais 1**. Para achar a maior, use o padrão da aula 5: comece uma variável com 0, percorra os alunos com `for` e, sempre que a matrícula de um aluno for maior que essa variável, guarde a matrícula nela. No exemplo acima, depois de deletar o Bruno a maior matrícula é 3, então o Diego recebe a 4.

## 6. Listar alunos (bônus)

Para conferir se editar e deletar funcionaram, é útil ter a opção de listar todos. Percorra a lista e mostre um aluno por linha. Se a lista estiver vazia, mostre "Nenhum aluno cadastrado".

```
Matrícula | Nome       | Idade | Plano      | Modalidade
1         | Ana Souza  | 25    | mensal     | musculação
2         | Bruno Lima | 30    | anual      | yoga
```

## 7. Checklist de testes

Antes de entregar, teste cada situação abaixo:

- [ ] Buscar uma matrícula que existe.
- [ ] Buscar uma matrícula que não existe.
- [ ] Buscar com a lista vazia.
- [ ] Editar o nome e conferir na listagem.
- [ ] Editar o plano e conferir que aparece o nome do plano (e não o número).
- [ ] Editar uma matrícula que não existe.
- [ ] Deletar respondendo "s" e conferir que sumiu da listagem.
- [ ] Deletar respondendo "n" e conferir que o aluno continua lá.
- [ ] Deletar um aluno, cadastrar outro e conferir que **nenhuma matrícula se repete**.

## 8. Desafios extras

- E se o usuário escolher o plano "7", que não existe? Hoje o programa quebra com `KeyError` (aula 10). Antes de usar a escolha, verifique com `in` se ela existe no dicionário `planos`. Se não existir, mostre "Plano inválido".
- Faça a mesma verificação para a modalidade.
- Mostre todos os alunos de uma modalidade, por exemplo, todos que fazem yoga.
- Mostre quantos alunos há em cada plano, usando contadores (aula 5).

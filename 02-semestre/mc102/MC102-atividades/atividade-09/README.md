# Inventário de Jogo RPG

Em um jogo RPG, além de derrotar inimigos, é importante gerenciar o inventário do personagem, negociando itens com comerciantes e transformando materiais básicos em equipamentos. No desenvolvimento de um desses jogos, você ficou responsável por implementar as ações do inventário.

O inventário pode conter três tipos de itens:

- **Materiais**: itens não equipáveis utilizados na criação de equipamentos por meio de um processo chamado **forja**, como ferro e madeira.
- **Equipamentos**: itens que podem ser produzidos por meio da forja, como armaduras e espadas.
- **Ouro**: dinheiro disponível para o personagem, representado no inventário pela chave `"Ouro"`.

Além de comprar e vender itens, o personagem pode coletar materiais sem gastar ouro. Cada equipamento possui uma **receita de forja**, que determina os materiais e as respectivas quantidades necessárias para produzi-lo. Um equipamento também pode ser desmanchado, recuperando apenas parte dos materiais de sua receita.

Para processar as ações, o jogo mantém três conjuntos de informações:

- `precos_materiais`: para cada material, armazena seu preço de compra (`preco_compra`) e seu preço de venda (`preco_venda`);
- `receitas_forja`: para cada equipamento que pode ser forjado, armazena os materiais e as respectivas quantidades necessárias;
- `inventario`: armazena as quantidades de materiais, equipamentos e ouro que o personagem possui.

Se um item não estiver presente no dicionário `inventario`, considere que sua quantidade é zero.

## Ações

As ações devem ser processadas sequencialmente, na ordem em que aparecem na entrada. Cada ação é executada sobre o inventário resultante da ação anterior.

#### `COLETAR material quantidade`

Adiciona `quantidade` unidades do material ao inventário. Essa ação não altera a quantidade de ouro.

#### `FORJAR equipamento`

Considere a receita do equipamento em `receitas_forja`.

- Se o personagem já possuir todos os materiais necessários nas quantidades exigidas, esses materiais são consumidos e uma unidade do equipamento é adicionada ao inventário. Nenhum ouro é gasto.
- Caso faltem materiais, calcule, para cada material da receita, somente a quantidade que falta. O custo total da compra é a soma de:

``` text
quantidade_faltante * preco_compra
```

para todos os materiais faltantes.

- Se a quantidade de `"Ouro"` for suficiente para pagar todo esse custo, o valor é descontado do ouro, todos os materiais necessários são consumidos e uma unidade do equipamento é adicionada ao inventário. Os materiais comprados para completar a receita são consumidos imediatamente e, portanto, não permanecem no inventário.

- Se o ouro não for suficiente para comprar **todos** os materiais faltantes, a ação falha e nenhuma alteração é realizada.

#### `DESMANCHAR equipamento`

- Se o personagem possuir pelo menos uma unidade do equipamento, remova uma unidade e devolva, para cada material de sua receita, a quantidade:

``` text
quantidade_necessaria // 2
```

em que `//` representa a divisão inteira.

- Se o resultado for zero para determinado material, nenhuma unidade desse material é devolvida.

- Se o personagem não possuir o equipamento, a ação falha e nenhuma alteração é realizada.

#### `COMPRAR material quantidade`

O custo total da compra é:

``` text
preco_compra * quantidade
```

- Se o personagem possuir ouro suficiente, o custo é descontado de `"Ouro"` e `quantidade` unidades do material são adicionadas ao inventário.

- Se o ouro for insuficiente, a ação falha e nenhuma alteração é realizada.

#### `VENDER nome_do_item quantidade`

- A venda somente pode ser realizada se o personagem possuir pelo menos `quantidade` unidades de `nome_do_item`. Caso contrário, a ação falha e nenhuma alteração é realizada.

- Se a venda for realizada, as unidades vendidas são removidas do inventário e o valor correspondente é adicionado a `"Ouro"`.

O preço de venda de **uma unidade** depende do tipo do item:

- se for um material, seu preço é `preco_venda`;
- se for um equipamento, seu preço é calculado a partir de sua receita de forja. Para cada material da receita, multiplique a quantidade necessária por seu `preco_venda` e some os resultados:

``` text
preco_equipamento = soma(quantidade_necessaria * preco_venda)
```

Para vender várias unidades, multiplique o preço de venda de uma unidade pela quantidade vendida.

## Falha de uma ação

Sempre que uma ação falhar, **nenhuma** das alterações associadas a ela deve ser realizada. Em particular, não devem ser descontados parcialmente ouro, materiais ou equipamentos.

## Entrada

A entrada é fornecida linha por linha, na seguinte ordem.

### Preços dos materiais

- Um número inteiro `N_materiais`, indicando a quantidade de materiais cadastrados.
- `N_materiais` linhas no formato:

<!-- -->

    material preco_compra preco_venda

### Receitas de forja

- Um número inteiro `N_equipamentos`, indicando a quantidade de equipamentos que podem ser forjados.

- Para cada equipamento:

- uma linha no formato:

  `equipamento n_materiais`

  em que `n_materiais` é a quantidade de materiais distintos da receita;

- `n_materiais` linhas no formato:

  `material quantidade_necessaria`

### Inventário inicial

- Um número inteiro `N_inventario`, indicando a quantidade de itens listados no inventário inicial.
- `N_inventario` linhas no formato:

<!-- -->

    item quantidade

`item` pode ser `"Ouro"`, um material ou um equipamento. Considere que `"Ouro"` aparece no inventário inicial.

### Sequência de ações

- Um número inteiro `N_acoes`, indicando a quantidade de ações que devem ser executadas.
- `N_acoes` linhas, cada uma contendo um dos comandos descritos anteriormente.

Considere que todos os nomes de materiais e equipamentos usados nas ações estão cadastrados nas estruturas correspondentes e que todas as quantidades fornecidas nas receitas, no inventário e nas ações são números inteiros não negativos.

## Saída

Após processar todas as ações, o programa deve imprimir, em uma única linha, o dicionário correspondente ao inventário final, usando o formato padrão de dicionários do Python, como nos exemplos.

Itens com quantidade igual a zero não devem aparecer no dicionário final, com exceção de `"Ouro"`, que deve ser exibido mesmo que sua quantidade seja zero.

As chaves devem aparecer nesta ordem:

1.  `"Ouro"`;
2.  todos os demais itens com quantidade diferente de zero, em ordem alfabética pelo nome.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/09/dados/arq01.in)

    3
    ferro 10 5
    madeira 4 2
    couro 6 3
    2
    espada 2
    ferro 3
    madeira 1
    armadura 2
    ferro 5
    couro 3
    3
    Ouro 50
    ferro 2
    madeira 5
    4
    COLETAR couro 2
    FORJAR espada
    VENDER madeira 3
    DESMANCHAR espada

[Saída](https://susy.ic.unicamp.br:9999/mc102/09/dados/arq01.out)

    {'Ouro': 46, 'couro': 2, 'ferro': 1, 'madeira': 1}

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/09/dados/arq03.in)

    3
    ferro 10 5
    madeira 4 2
    couro 6 3
    2
    espada 2
    ferro 3
    madeira 1
    armadura 2
    ferro 5
    couro 3
    1
    Ouro 5
    1
    FORJAR espada

[Saída](https://susy.ic.unicamp.br:9999/mc102/09/dados/arq03.out)

    {'Ouro': 5}

### Teste 05

[Entrada](https://susy.ic.unicamp.br:9999/mc102/09/dados/arq05.in)

    4
    cristal 8 4
    essencia 12 6
    pergaminho 5 2
    prata 15 7
    3
    cajado 2
    cristal 2
    essencia 1
    anel 2
    prata 3
    cristal 1
    pocao 1
    essencia 2
    3
    Ouro 200
    cristal 5
    essencia 3
    6
    FORJAR cajado
    FORJAR cajado
    FORJAR anel
    VENDER cajado 1
    FORJAR pocao
    COLETAR pergaminho 4

[Saída](https://susy.ic.unicamp.br:9999/mc102/09/dados/arq05.out)

    {'Ouro': 157, 'anel': 1, 'cajado': 1, 'pergaminho': 4, 'pocao': 1}

## Código Base

No arquivo auxiliar `lab09.py`, você encontrará um código base para iniciar o desenvolvimento do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/09) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab09.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux09.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 3.
- O prazo final para submissão é dia 25/10/2026 (domingo).

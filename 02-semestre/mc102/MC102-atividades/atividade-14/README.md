# Fórmulas Químicas

<figure>
<em>Figura não incluída no HTML enviado.</em>
</figure>

## Descrição

Escreva um programa que processe uma string representando uma fórmula química e calcule a quantidade total de átomos de cada elemento presente.

Para este laboratório, uma fórmula válida é formada apenas por símbolos de elementos, números inteiros positivos e parênteses, de acordo com as regras abaixo.

1.  O símbolo de um elemento é formado por:

    - uma letra maiúscula;
    - opcionalmente, uma letra minúscula logo em seguida.

    Portanto, cada símbolo possui um ou dois caracteres. Não é necessário verificar se o símbolo corresponde a um elemento real da Tabela Periódica: qualquer símbolo que respeite esse formato deve ser processado como um elemento.

2.  Um símbolo de elemento pode ser seguido imediatamente por um número inteiro positivo, formado por um ou mais dígitos. Esse número indica a quantidade de átomos daquele elemento.

    Se nenhum número aparecer após o símbolo, a quantidade implícita é 1.

    Exemplos:

    - `H2: 2 átomos de H`
    - `O: 1 átomo de O`
    - `C12: 12 átomos de C`

3.  A fórmula pode conter grupos delimitados por parênteses, e esses grupos podem estar aninhados.

    Um parêntese de fechamento `)` pode ser seguido imediatamente por um número inteiro positivo, formado por um ou mais dígitos. Esse número multiplica a quantidade de **todos** os elementos contidos no grupo correspondente, incluindo os resultados de eventuais grupos aninhados.

    Se nenhum número aparecer após `)`, o fator de multiplicação do grupo é 1.

4.  Quando um mesmo elemento aparece em mais de uma parte da fórmula, todas as suas contribuições devem ser somadas.

Considere que a fórmula fornecida na entrada é sempre sintaticamente válida segundo essas regras:

- todos os parênteses estão corretamente balanceados;
- não há parênteses vazios;
- números aparecem somente depois de um símbolo de elemento ou de um `)`;
- todo número usado como quantidade ou multiplicador é maior que zero;
- a fórmula contém pelo menos um elemento.

## Entrada

A entrada contém uma única linha com uma string sem espaços representando a fórmula química.

## Saída

Para cada elemento presente na fórmula, imprima uma linha no formato:

    simbolo quantidade

em que `simbolo` é o símbolo do elemento e `quantidade` é sua quantidade total de átomos.

Os elementos devem ser impressos em ordem alfabética crescente pelo símbolo completo.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/14/dados/arq03.in)

    K4(ON(SO3)2)2

[Saída](https://susy.ic.unicamp.br:9999/mc102/14/dados/arq03.out)

    K 4
    N 2
    O 14
    S 4

**Passo a passo:**

1.  O algoritmo identifica `K4`. O elemento `K` contribui com 4 átomos.
2.  O grupo externo `(ON(SO3)2)2` possui multiplicador 2.
3.  Dentro desse grupo, `O` e `N` possuem quantidade implícita 1. Com o multiplicador externo:
4.  `O`: `1 * 2 = 2`;
5.  `N`: `1 * 2 = 2`.
6.  O subgrupo `(SO3)2` possui multiplicador 2 e também está dentro do grupo externo, cujo multiplicador é 2. Portanto, o fator total aplicado a seus elementos é `2 * 2 = 4`.
7.  Dentro de `(SO3)`:
8.  `S` possui quantidade 1, resultando em `1 * 4 = 4`;
9.  `O3` possui quantidade 3, resultando em `3 * 4 = 12`.
10. As contribuições do elemento `O` são somadas:
11. `2 + 12 = 14`.
12. Por fim, os elementos são impressos em ordem alfabética.

### Teste 06

[Entrada](https://susy.ic.unicamp.br:9999/mc102/14/dados/arq06.in)

    C12H22O11

[Saída](https://susy.ic.unicamp.br:9999/mc102/14/dados/arq06.out)

    C 12
    H 22
    O 11

### Teste 09

[Entrada](https://susy.ic.unicamp.br:9999/mc102/14/dados/arq09.in)

    ((SO3)2)

[Saída](https://susy.ic.unicamp.br:9999/mc102/14/dados/arq09.out)

    O 6
    S 2

## Código Base

No arquivo auxiliar `lab14.py`, você encontrará um código base para iniciar o desenvolvimento do programa. Esse código apresenta o cabeçalho da função `processa_formula`, que deve ser obrigatoriamente implementada de forma recursiva.

A implementação deve realizar chamadas recursivas de fato durante o processamento da fórmula; apenas definir uma função com esse nome, sem utilizar recursão, não atende ao requisito do laboratório.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/14) a página de submissão da tarefa.
- A submissão de um programa sem uma **função recursiva** válida implementada será considerada **tentativa de fraude**.
- O arquivo a ser submetido deve se chamar `lab14.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux14.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por **10 testes abertos** e **10 testes fechados**.
- O limite máximo será de **20 submissões**.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da **última submissão**.
- Esta tarefa tem **peso 5**.
- O prazo final para submissão é dia **29/11/2026 (domingo)**.

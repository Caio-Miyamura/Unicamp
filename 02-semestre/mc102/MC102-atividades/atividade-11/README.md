# Sistema de Câmeras

<figure>
<em>Figura não incluída no HTML enviado.</em>
</figure>

Você foi contratado para simular o mapa bidimensional de um sistema de vigilância e calcular a eficácia da cobertura de suas câmeras. O ambiente é representado por uma matriz com `M` linhas e `N` colunas. Cada célula contém exatamente um dos seguintes caracteres:

- `#`: obstáculo físico;
- `.`: espaço livre;
- `^`: câmera apontada para cima;
- `v`: câmera apontada para baixo;
- `<`: câmera apontada para a esquerda;
- `>`: câmera apontada para a direita.

## Regras de visão

Cada câmera observa sua própria célula e também as células que estão à sua frente, na direção para a qual aponta.

A linha de visão se propaga uma célula por vez, sempre na mesma linha ou coluna, até ocorrer uma das seguintes situações:

- a próxima célula está fora da matriz;
- a próxima célula contém um obstáculo (`#`).

O obstáculo não é considerado observado e a linha de visão não continua depois dele.

As células ocupadas por outras câmeras **não bloqueiam** a linha de visão. Portanto, uma câmera pode observar a célula de outra câmera e continuar enxergando as células seguintes na mesma direção.

Uma célula ocupada por câmera pode ser observada por sua própria câmera e também por outras câmeras. Assim, sua contagem de incidência pode ser maior que 1.

Chamaremos de **espaços úteis** todas as células que originalmente contêm:

- um espaço livre (`.`);
- uma câmera (`^`, `v`, `<` ou `>`).

Os obstáculos (`#`) não são espaços úteis.

## Matriz processada

Para cada espaço útil, determine quantas câmeras observam aquela célula segundo as regras anteriores. Na matriz de saída:

- cada obstáculo deve permanecer como `#`;
- cada espaço útil deve ser substituído pela quantidade de câmeras que observam aquela célula.

Uma célula não observada por nenhuma câmera deve ser representada por `0`.

Os valores de uma mesma linha devem ser impressos sem espaços ou outros separadores entre as células, exatamente como nos exemplos. Se uma contagem possuir mais de um dígito, imprima normalmente sua representação decimal.

## Cobertura

A porcentagem de cobertura é definida por:

    100 * quantidade_de_espacos_uteis_observados / quantidade_total_de_espacos_uteis

Um espaço útil é considerado observado quando sua contagem de incidência é maior que zero, independentemente de quantas câmeras o observem.

Considere que a matriz possui pelo menos um espaço útil.

## Entrada

A primeira linha contém dois números inteiros `M` e `N`, separados por um espaço, indicando, respectivamente, a quantidade de linhas e de colunas da matriz.

As `M` linhas seguintes contêm exatamente `N` caracteres cada, sem espaços entre eles, representando a topologia do ambiente.

Considere que `M >= 1` e `N >= 1`.

## Saída

Primeiro, imprima as `M` linhas da matriz processada.

Em seguida, imprima uma linha no formato:

    Cobertura: XX.XX%

em que `XX.XX` é a porcentagem de cobertura, apresentada com exatamente duas casas decimais.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/11/dados/arq01.in)

    8 12
    .#^#.#...v.#
    ^..>..#.v.#v
    ........^#.#
    ##>#v.#..v.<
    v#.#v#...###
    ..#.#.....#v
    >.#v#.##.>..
    ..#.#<^.....

[Saída](https://susy.ic.unicamp.br:9999/mc102/11/dados/arq01.out)

    1#1#0#00110#
    100111#021#1
    000000002#0#
    ##1#10#12211
    1#0#2#001###
    10#0#00010#1
    21#1#0##1112
    10#1#1101001
    Cobertura: 55.07%

### Teste 02

[Entrada](https://susy.ic.unicamp.br:9999/mc102/11/dados/arq02.in)

    9 15
    ...#>.......#..
    ..#.....>#...^.
    ...#.<###......
    ##..^#.#.#...v.
    #...##.#>##^...
    ......#.....<.^
    ..#..##....#..#
    .##>.>#..v....v
    ...###..#..#<#.

[Saída](https://susy.ic.unicamp.br:9999/mc102/11/dados/arq02.out)

    000#21111112#11
    00#010001#01011
    000#21###001001
    ##001#0#0#01011
    #000##0#1##1011
    000000#11111111
    00#00##0000#01#
    0##112#00100011
    000###00#10#1#1
    Cobertura: 44.55%

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/11/dados/arq03.in)

    12 10
    ##<...>.#.
    #..#>^...#
    ##.##..#^.
    .#.....<.>
    #<v..#...#
    ##.v.#.#.#
    ....#..#..
    ...#.....#
    .v.^....<.
    ^v#.....<.
    ...#...v..
    .......>..

[Saída](https://susy.ic.unicamp.br:9999/mc102/11/dados/arq03.out)

    ##100111#0
    #00#12112#
    ##0##00#10
    0#11111101
    #1100#000#
    ##110#0#0#
    1011#00#00
    101#00000#
    2222111110
    12#1111110
    020#000100
    0200000211
    Cobertura: 52.13%

## Código Base

No arquivo auxiliar `lab11.py`, você encontrará um código base para iniciar o desenvolvimento do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/11) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab11.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux11.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 4.
- O prazo final para submissão é dia 08/11/2026 (domingo).

# Reflorestamento

<figure>
<em>Figura não incluída no HTML enviado.</em>
</figure>

As queimadas ilegais estão devastando o país e destruindo áreas florestais. Para auxiliar na recuperação do ecossistema, você desenvolverá um algoritmo para mapear o crescimento de diferentes espécies de plantas em uma área de replantio com dinâmicas de competição e cooperação biológica.

O terreno é representado por uma matriz com `M` linhas e `N` colunas, inicialmente preenchida com zeros. Cada valor da matriz indica a quantidade de plantas presentes naquela célula.

Você receberá `K` ações de plantio, que devem ser executadas sequencialmente, na ordem em que aparecem na entrada. Portanto, cada ação utiliza o estado do terreno resultante das ações anteriores.

Cada ação é definida por uma posição central `(i, j)`, um raio de dispersão `R` e um tipo de semente.

## Quadrado de alcance

Para uma posição central `(i, j)` e um raio `R`, o **quadrado de alcance** é formado pelas células cujas coordenadas `(l, c)` satisfazem:

``` text
i - R <= l <= i + R
j - R <= c <= j + R
```

Somente células que pertencem à matriz são consideradas. Assim, se parte do quadrado ultrapassar os limites do terreno, essa parte é simplesmente ignorada.

As regras de cada tipo de semente são descritas a seguir.

### `comum`

Soma 1 planta em cada célula válida do quadrado de alcance.

Representação visual para `R = 2`:

``` text
+1 +1 +1 +1 +1
+1 +1 +1 +1 +1
+1 +1 +1 +1 +1
+1 +1 +1 +1 +1
+1 +1 +1 +1 +1
```

### `pioneira`

Soma 2 plantas apenas na célula central `(i, j)`.

Além disso, atua sobre o **contorno do quadrado original de raio `R`**, isto é, sobre as células que satisfazem pelo menos uma das condições:

``` text
l = i - R
l = i + R
c = j - R
c = j + R
```

Novamente, somente as células desse contorno que estiverem dentro da matriz são consideradas. As bordas da matriz não criam um novo contorno quando parte do quadrado fica fora do terreno.

Para cada célula válida do contorno:

- se seu valor for maior que 1, ele é reduzido para exatamente 1;
- se seu valor for 0 ou 1, ele permanece inalterado.

Como `R > 0`, a célula central não pertence ao contorno.

Representação visual para `R = 2`, em que `=1` indica que valores maiores que 1 são reduzidos para 1:

``` text
=1 =1 =1 =1 =1
=1  0  0  0 =1
=1  0 +2  0 =1
=1  0  0  0 =1
=1 =1 =1 =1 =1
```

### `leguminosa`

Percorre todas as células válidas do quadrado de alcance.

Em cada célula:

- se a quantidade de plantas já for maior que zero, soma 1;
- se a quantidade for zero, a célula permanece inalterada.

Portanto, a semente `leguminosa` não germina em solo estéril.

Representação visual para `R = 2`, em que `?1` significa somar 1 apenas se o valor atual da célula for maior que zero:

``` text
?1 ?1 ?1 ?1 ?1
?1 ?1 ?1 ?1 ?1
?1 ?1 ?1 ?1 ?1
?1 ?1 ?1 ?1 ?1
?1 ?1 ?1 ?1 ?1
```

### `eolica`

Soma 1 planta nas células válidas de uma cruz centrada em `(i, j)`:

- na própria célula central;
- até `R` células ao norte;
- até `R` células ao sul;
- até `R` células a leste;
- até `R` células a oeste.

Somente as posições que estiverem dentro da matriz são consideradas.

A célula central recebe `+1` **uma única vez**, embora pertença simultaneamente às direções horizontal e vertical.

Representação visual para `R = 2`:

``` text
 0  0 +1  0  0
 0  0 +1  0  0
+1 +1 +1 +1 +1
 0  0 +1  0  0
 0  0 +1  0  0
```

## Entrada

A primeira linha contém três inteiros separados por espaços:

``` text
M N K
```

em que:

- `M` é o número de linhas do terreno;
- `N` é o número de colunas do terreno;
- `K` é a quantidade de ações de plantio.

As `K` linhas seguintes possuem o formato:

``` text
i j R tipo
```

em que:

- `i` é o índice da linha da posição central;
- `j` é o índice da coluna da posição central;
- `R` é o raio de dispersão;
- `tipo` é uma das strings `comum`, `pioneira`, `leguminosa` ou `eolica`.

Os índices começam em zero. Considere que:

- `M >= 1` e `N >= 1`;
- `K >= 0`;
- `0 <= i < M` e `0 <= j < N`;
- `R > 0`;
- todas as ações possuem um tipo válido.

## Saída

Após executar todas as ações de plantio, determine:

- `E`: a quantidade de células estéreis, isto é, com valor igual a zero;
- `P`: o maior número de plantas encontrado em uma única célula;
- `(i, j)`: a posição da célula que contém esse valor máximo.

Se várias células possuírem o mesmo valor máximo, escolha primeiro a de menor índice de linha. Persistindo o empate, escolha a de menor índice de coluna.

O programa deve imprimir exatamente duas linhas, no seguinte formato:

``` text
Número de células estéreis: E
Número máximo de plantas: P na posição (i, j)
```

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/12/dados/arq01.in)

    5 5 3
    1 1 1 comum
    4 2 1 comum
    1 0 2 comum

[Saída](https://susy.ic.unicamp.br:9999/mc102/12/dados/arq01.out)

    Número de células estéreis: 9
    Número máximo de plantas: 2 na posição (0, 0)

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/12/dados/arq03.in)

    15 8 20
    10 2 3 leguminosa
    9 5 2 comum
    7 0 6 eolica
    5 3 6 leguminosa
    1 4 7 pioneira
    6 3 5 leguminosa
    10 1 7 comum
    8 0 2 comum
    9 7 1 comum
    8 1 3 leguminosa
    14 5 1 comum
    14 0 2 leguminosa
    6 5 2 leguminosa
    12 2 7 eolica
    7 4 3 eolica
    10 6 2 eolica
    12 6 3 pioneira
    2 1 3 pioneira
    5 3 5 leguminosa
    12 4 7 comum

[Saída](https://susy.ic.unicamp.br:9999/mc102/12/dados/arq03.out)

    Número de células estéreis: 20
    Número máximo de plantas: 10 na posição (7, 2)

### Teste 05

[Entrada](https://susy.ic.unicamp.br:9999/mc102/12/dados/arq05.in)

    20 20 50
    13 0 3 leguminosa
    3 18 3 comum
    11 4 7 comum
    18 14 10 leguminosa
    10 5 7 comum
    12 7 2 pioneira
    16 1 4 leguminosa
    6 11 9 eolica
    6 10 9 pioneira
    14 7 9 comum
    10 14 2 eolica
    13 7 1 pioneira
    1 14 6 leguminosa
    7 16 10 eolica
    7 16 10 eolica
    3 12 5 pioneira
    13 2 10 leguminosa
    8 3 5 leguminosa
    7 15 2 leguminosa
    10 2 7 leguminosa
    7 4 9 pioneira
    6 4 5 leguminosa
    10 14 6 eolica
    19 16 5 leguminosa
    4 13 10 leguminosa
    6 2 2 leguminosa
    7 17 5 comum
    13 9 4 pioneira
    17 13 8 leguminosa
    7 5 9 leguminosa
    8 12 3 eolica
    4 10 5 pioneira
    6 5 8 leguminosa
    9 10 6 pioneira
    4 6 9 pioneira
    14 4 1 eolica
    9 3 5 comum
    8 16 10 eolica
    0 13 5 leguminosa
    3 15 5 pioneira
    7 10 4 comum
    6 19 5 comum
    12 17 2 pioneira
    16 1 8 leguminosa
    2 7 9 leguminosa
    7 15 5 comum
    13 9 10 leguminosa
    15 6 8 pioneira
    10 2 8 comum
    4 8 8 pioneira

[Saída](https://susy.ic.unicamp.br:9999/mc102/12/dados/arq05.out)

    Número de células estéreis: 48
    Número máximo de plantas: 18 na posição (4, 8)

## Código Base

No arquivo auxiliar `lab12.py`, você encontrará um código base para iniciar o desenvolvimento do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/12) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab12.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux12.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 4.
- O prazo final para submissão é dia 15/11/2026 (domingo).

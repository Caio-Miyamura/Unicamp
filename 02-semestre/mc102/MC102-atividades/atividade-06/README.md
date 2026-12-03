# Picos de Febre 🤒

Você está preocupado com um surto de gripe em sua cidade e decidiu criar um programa para analisar medições de temperatura corporal e identificar picos de febre.

Para este laboratório, considere que uma pessoa está com febre quando sua temperatura corporal é maior ou igual a 37,5 °C.

## Definição dos picos de febre

Os picos de febre devem ser identificados de acordo com as seguintes regras:

- Se a primeira medição tiver temperatura maior ou igual a 37,5 °C, um pico de febre começa no instante dessa medição.
- Caso contrário, um pico de febre começa quando uma medição tiver temperatura maior ou igual a 37,5 °C e a medição anterior tiver temperatura menor que 37,5 °C.
- Se, durante um pico de febre, uma medição tiver temperatura menor que 37,5 °C, o pico termina no instante da medição imediatamente anterior.
- Enquanto a temperatura permanecer maior ou igual a 37,5 °C, pode haver mais de um pico. Depois que ocorrer uma diminuição da temperatura entre duas medições consecutivas de um mesmo pico, a primeira elevação posterior da temperatura determina a separação entre dois picos: o pico atual termina no instante da medição imediatamente anterior à elevação, e um novo pico começa nesse mesmo instante.
- Ao iniciar um novo pico pela regra anterior, a análise de aumentos e diminuições da temperatura deve recomeçar a partir desse novo pico.
- Se um pico de febre ainda estiver em andamento ao final das medições, considere que ele termina no instante da última medição.
- Você pode supor que nenhum pico terá duração igual a 0 minuto.

Os instantes das medições não precisam ser consecutivos. Por exemplo, uma medição pode ocorrer no minuto 4 e a seguinte no minuto 7. Sempre que o enunciado se referir a medições consecutivas, trata-se de duas linhas consecutivas da entrada.

A duração de um pico é dada pela diferença, em minutos, entre seu instante de término e seu instante de início.

## Entrada

A primeira linha contém um número inteiro `N`, que representa a quantidade de medições de temperatura. Em seguida, são fornecidas `N` linhas, cada uma contendo dois valores separados por espaço:

    i t

em que:

- `i` é um número inteiro que representa o instante da medição, em minutos após o início do acompanhamento;
- `t` é um número real que representa a temperatura corporal, em graus Celsius, no instante `i`.

Considere que `N >= 1` e que os instantes das medições são fornecidos em ordem estritamente crescente.

## Saída

Para cada pico de febre identificado, o programa deve imprimir uma linha no seguinte formato:

    Pico de febre k: D minutos

em que `k` é o número do pico de febre, começando em 1, e `D` é sua duração em minutos.

Os picos devem ser impressos na ordem em que ocorrerem.

Caso não haja nenhum pico de febre, o programa deve imprimir:

    Sem picos de febre

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/06/dados/arq01.in)

    5
    1 36.0
    2 37.6
    3 38.0
    4 37.8
    5 35.7

[Saída](https://susy.ic.unicamp.br:9999/mc102/06/dados/arq01.out)

    Pico de febre 1: 2 minutos

Neste exemplo, há um pico de febre que começa no tempo 2 e termina no tempo 4. Portanto, sua duração é de 2 minutos.

### Teste 02

[Entrada](https://susy.ic.unicamp.br:9999/mc102/06/dados/arq02.in)

    6
    6  35.0
    12 36.4
    13 35.3
    17 35.6
    18 36.2
    21 36.4

[Saída](https://susy.ic.unicamp.br:9999/mc102/06/dados/arq02.out)

    Sem picos de febre

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/06/dados/arq03.in)

    8
    2  36.5
    4  37.6
    6  37.8
    8  38.2
    10 37.9
    11 38.0
    14 38.4
    15 39.0

[Saída](https://susy.ic.unicamp.br:9999/mc102/06/dados/arq03.out)

    Pico de febre 1: 6 minutos
    Pico de febre 2: 5 minutos

Neste exemplo, há dois picos de febre. O primeiro começa no tempo 4 e termina no tempo 10. Como a temperatura diminui entre os tempos 8 e 10 e volta a aumentar entre os tempos 10 e 11, um novo pico começa no tempo 10. O segundo pico termina no tempo 15, correspondente à última medição.

## Código Base

No arquivo auxiliar `lab06.py`, você encontrará um código base para iniciar o desenvolvimento do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/06) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab06.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux06.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 2.
- O prazo final para submissão é dia 04/10/2026 (domingo).

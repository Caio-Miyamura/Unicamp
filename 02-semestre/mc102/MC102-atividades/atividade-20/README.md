# A Odisseia II

<figure>
<em>Figura não incluída no HTML enviado.</em>
</figure>

Você acordou de um transe após o encontro de sua tripulação com um grupo de sereias e, aos poucos, começa a recuperar suas memórias. Um pensamento do passado ([A Odisseia I](https://susy.ic.unicamp.br:9999/mc102/10)) volta até você:

> Você é Odisseu, o grande herói da Guerra de Troia, e está tentando voltar para casa, na ilha de Ítaca. No entanto, você enfureceu Poseidon, o deus dos mares, que está determinado a impedir seu retorno. Para isso, ele criou um labirinto de ilhas e monstros marinhos que você precisa atravessar...

Dessa vez, Atena não está mais ao seu lado. Ela havia lhe concedido uma bússola que indicava um caminho até Ítaca, mas você a perdeu em uma tempestade. Felizmente, ainda possui o mapa do labirinto e seu conhecimento futurista de programação.

No problema anterior, seus soldados propuseram uma estratégia que alternava movimentos para leste e para sul. Agora, essa estratégia será ampliada: sempre que, após encontrar um obstáculo enquanto seguia para leste, o próximo movimento deveria ser vertical, você poderá escolher entre seguir para **norte** ou para **sul**, desde que a posição nessa direção esteja dentro da matriz.

Cada escolha pode gerar um caminho diferente. Seu programa deve considerar todos os caminhos válidos produzidos por essas escolhas e selecionar o melhor deles.

O objetivo principal é chegar a Ítaca no menor número de anos possível. Se dois ou mais caminhos acumularem o mesmo número de anos, deve ser escolhido aquele com a menor perda total de soldados.

## Entrada

A entrada contém uma matriz que representa o labirinto.

A primeira linha contém um inteiro `N`, que indica o número de linhas da matriz.

Em seguida, são fornecidas `N` linhas com os valores da matriz. Todas possuem a mesma quantidade `C` de elementos, correspondente ao número de colunas.

Cada elemento possui o formato:

    SS,AA

em que:

- `SS` é a quantidade de soldados perdidos ao enfrentar o obstáculo;
- `AA` é a quantidade de anos acrescentada à viagem para superar o obstáculo.

Os dois valores possuem exatamente dois dígitos e estão entre `00` e `99`. Os elementos de uma mesma linha são separados por espaços.

A posição `00,00` representa um espaço livre. Qualquer outro par representa um obstáculo, mesmo que apenas um dos dois valores seja diferente de zero.

Troia está na posição `(0, 0)` e Ítaca está na posição `(N-1, C-1)`. Essas duas posições sempre possuem o valor `00,00`.

As posições são identificadas por `(linha, coluna)`, com índices começando em zero:

- norte: diminui a linha em 1;
- sul: aumenta a linha em 1;
- leste: aumenta a coluna em 1.

Não há movimentos para oeste.

Considere que `N >= 1` e `C >= 1`.

## Regras de movimentação

Cada caminho começa em Troia, na posição `(0, 0)`, com a direção inicial **leste**.

Antes de realizar cada movimento, aplique as regras de borda abaixo:

1.  Se a posição atual já for Ítaca, o caminho terminou.
2.  Se a posição atual estiver na última coluna, o próximo movimento será para **sul**, independentemente da direção atual.
3.  Caso contrário, se a direção atual for norte e a posição estiver na primeira linha, a direção passa a ser leste.
4.  Caso contrário, se a direção atual for sul e a posição estiver na última linha, a direção passa a ser leste.

Depois de aplicar essas regras, avance exatamente uma posição na direção determinada.

Ao entrar na nova posição:

- se ela for livre (`00,00`), mantenha a direção para o próximo movimento;
- se ela contiver um obstáculo, aplique imediatamente a perda de soldados e o acréscimo de anos e determine a próxima direção:
- se o movimento que levou ao obstáculo foi para **norte** ou **sul**, a próxima direção será **leste**;
- se o movimento que levou ao obstáculo foi para **leste**, surgem até duas continuações possíveis: **norte** e **sul**.

No último caso, uma continuação só é válida se a célula imediatamente adjacente ao obstáculo naquela direção estiver dentro da matriz. Portanto:

- um obstáculo alcançado por leste na primeira linha não gera uma continuação para norte;
- um obstáculo alcançado por leste na última linha não gera uma continuação para sul.

Uma direção inválida nesse momento deve ser simplesmente descartada; ela **não** deve ser corrigida posteriormente pelas regras de borda para criar um novo caminho.

As posições livres não provocam mudança de direção.

Como cada escolha após um obstáculo pode gerar dois caminhos, o programa deve explorar recursivamente todas as continuações válidas até Ítaca.

## Cálculo de cada caminho

Cada caminho é avaliado independentemente, sempre começando com:

- 600 soldados;
- 0 anos acumulados.

Ao entrar em uma posição com obstáculo:

- some `AA` ao total de anos;
- some `SS` ao total de soldados perdidos.

Mesmo que as perdas ultrapassem 600 soldados, o caminho continua normalmente até Ítaca.

Ao final, o número de soldados restantes é:

    soldados_restantes = max(0, 600 - total_de_soldados_perdidos)

## Escolha do melhor caminho

Entre todos os caminhos válidos que chegam a Ítaca:

1.  escolha o que possui o **menor total de anos**;
2.  em caso de empate no total de anos, escolha o que possui a **menor perda total de soldados**.

Observe que o segundo critério deve comparar a perda total de soldados, e não apenas o valor já limitado a zero na saída. Assim, entre dois caminhos que terminem com `0` soldados, aquele que tiver perdido menos soldados deve vencer o desempate.

## Saída

O programa deve imprimir exatamente duas linhas, sem rótulos:

    soldados
    anos

em que:

- `soldados` é o número de soldados restantes no melhor caminho;
- `anos` é o total de anos acumulados nesse caminho.

Os dois valores são inteiros.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/20/dados/arq01.in)

    5
    00,00 70,10 00,00 10,05 11,04
    04,10 00,00 00,00 22,03 00,00
    15,05 00,00 08,10 01,05 06,04
    00,00 09,07 00,00 00,00 00,00
    87,07 07,02 00,00 00,00 00,00

[Saída](https://susy.ic.unicamp.br:9999/mc102/20/dados/arq01.out)

    521
    17

### Teste 02

[Entrada](https://susy.ic.unicamp.br:9999/mc102/20/dados/arq02.in)

    5
    00,00 64,07 91,05 00,00 00,00 93,11
    55,04 62,08 80,06 49,06 00,00 90,04
    57,04 00,00 70,10 70,04 41,11 82,10
    36,02 47,07 63,09 00,00 65,09 46,03
    39,04 00,00 52,07 90,04 54,10 00,00

[Saída](https://susy.ic.unicamp.br:9999/mc102/20/dados/arq02.out)

    0
    54

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/20/dados/arq03.in)

    5
    00,00 29,14 31,05 04,02 04,15 05,13 06,06
    00,00 14,09 04,10 08,10 11,12 10,02 10,06
    00,00 00,00 05,16 36,18 00,00 00,00 00,00
    00,00 16,19 07,06 13,01 00,00 00,00 00,00
    00,00 09,03 00,00 00,00 00,00 15,05 00,00

[Saída](https://susy.ic.unicamp.br:9999/mc102/20/dados/arq03.out)

    499
    68

## Código Base

No arquivo auxiliar `lab20.py`, você encontrará um código base para iniciar o desenvolvimento do programa. Esse código apresenta o cabeçalho da **função recursiva** `planeja_caminho`, que deve ser **obrigatoriamente** implementada.

A implementação deve realizar chamadas recursivas de fato durante a exploração dos diferentes caminhos.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/20) a página de submissão da tarefa.
- A submissão de um programa sem uma **função recursiva** válida implementada será considerada **tentativa de fraude**.
- O arquivo a ser submetido deve se chamar `lab20.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux20.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 3.
- O prazo final para submissão é dia 13/12/2026 (domingo).

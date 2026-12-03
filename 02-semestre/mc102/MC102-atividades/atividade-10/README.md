# A Odisseia I

<figure>
<em>Figura não incluída no HTML enviado.</em>
</figure>

Você é Odisseu, o grande herói da Guerra de Troia, e está tentando voltar para casa, na ilha de Ítaca. No entanto, você enfureceu Poseidon, o deus dos mares, que está determinado a impedir seu retorno. Para isso, ele criou um labirinto de ilhas e monstros marinhos que você precisa atravessar. Felizmente, Atena, deusa da sabedoria, concedeu a você três presentes:

- um conhecimento que só estará acessível para a humanidade daqui a 2800 anos: a programação, com a qual você poderá criar um programa para simular sua travessia;
- uma bússola mágica que indica, a cada passo, a direção escolhida por Atena e garante que você chegue a Ítaca;
- um mapa do labirinto de ilhas e monstros marinhos.

Apesar de confiar na bússola, seus soldados estão preocupados com os perigos encontrados no caminho. Atena garantiu que você chegaria a Ítaca, mas não disse quantos soldados sobreviveriam. Por isso, eles propuseram uma segunda estratégia.

Na **estratégia dos soldados**, o grupo começa seguindo para o leste. Enquanto a posição seguinte nessa direção estiver dentro da matriz, o grupo avança uma posição por vez. Ao entrar em uma posição que contém um obstáculo, enfrenta esse obstáculo e muda a direção de deslocamento: de leste para sul ou de sul para leste. Se, antes de realizar um movimento, a direção atual levar para fora da matriz, o grupo muda para a outra direção e continua o percurso. Posições livres não provocam mudança de direção. O percurso termina assim que Ítaca é alcançada.

Você decide simular, de forma independente, tanto o caminho indicado pela bússola quanto o caminho obtido pela estratégia dos soldados. Em cada simulação, você parte de Troia com 600 soldados e 0 anos acumulados. Ao entrar em uma posição com um obstáculo, perde a quantidade de soldados indicada no mapa e acrescenta ao tempo de viagem a quantidade de anos correspondente.

## Entrada

A entrada contém uma matriz que representa o labirinto e, em seguida, uma lista de direções que representa o caminho indicado pela bússola.

### Mapa do labirinto

A primeira linha contém um inteiro `N`, que indica o número de linhas da matriz.

Em seguida, são fornecidas `N` linhas com os valores da matriz. Todas possuem a mesma quantidade `C` de elementos, que corresponde ao número de colunas da matriz.

Cada elemento possui o formato:

    SS,AA

em que:

- `SS` é a quantidade de soldados perdidos ao enfrentar o obstáculo;
- `AA` é a quantidade de anos acrescentada à viagem para superar o obstáculo.

Os dois valores possuem exatamente dois dígitos e estão entre `00` e `99`. Os elementos de uma mesma linha são separados por espaços.

A posição `00,00` representa um espaço livre. Qualquer outro par representa um obstáculo, mesmo que apenas um dos dois valores seja diferente de zero.

Troia está na posição `(0, 0)` da matriz e Ítaca está na posição `(N-1, C-1)`. As duas posições sempre possuem o valor `00,00`.

As posições da matriz são identificadas por `(linha, coluna)`, com índices começando em zero. Assim:

- norte corresponde a diminuir a linha em 1;
- sul corresponde a aumentar a linha em 1;
- leste corresponde a aumentar a coluna em 1;
- oeste corresponde a diminuir a coluna em 1.

Sempre que uma das simulações entra em uma posição com obstáculo, os efeitos desse obstáculo são aplicados naquele momento.

### Caminho da bússola

Após a matriz, é fornecido um inteiro `K`, que indica a quantidade de movimentos do caminho determinado pela bússola.

Nas `K` linhas seguintes, cada linha contém uma das seguintes letras:

- `N`: norte;
- `S`: sul;
- `L`: leste;
- `O`: oeste.

Cada direção corresponde a um movimento para uma posição adjacente da matriz.

Considere que nenhum dos movimentos indicados pela bússola leva para fora da matriz e que, após executar os `K` movimentos, você estará em Ítaca.

O caminho da bússola deve seguir exatamente essa lista. Encontrar um obstáculo não altera a próxima direção da lista.

## Estratégia dos soldados

A estratégia dos soldados deve ser simulada separadamente do caminho da bússola e segue estas regras:

1.  O percurso começa em Troia, na posição `(0, 0)`, com a direção inicial **leste**.
2.  Se a próxima posição na direção atual estiver fora da matriz, troque a direção:
    - leste → sul;
    - sul → leste.
3.  Avance uma posição na direção atual.
4.  Se a nova posição for livre (`00,00`), mantenha a direção.
5.  Se a nova posição contiver um obstáculo:
    - aplique a perda de soldados e o acréscimo de anos;
    - troque a direção para o próximo movimento:
      - leste → sul;
      - sul → leste.
6.  Repita o processo até alcançar Ítaca.

Como essa estratégia utiliza apenas movimentos para leste e para sul e Ítaca está no canto inferior direito da matriz, sempre haverá uma direção possível enquanto Ítaca ainda não tiver sido alcançada.

## Cálculo dos resultados

Em cada uma das duas simulações:

- o número inicial de soldados é 600;
- o número inicial de anos é 0;
- posições `00,00` não alteram soldados nem anos;
- cada obstáculo encontrado acrescenta seu valor de anos ao total e reduz o número de soldados pelo valor indicado.

Mesmo que a soma das perdas seja maior que 600, o percurso continua normalmente até Ítaca. Para a saída, o número de soldados restantes deve ser limitado a zero:

    soldados_restantes = max(0, 600 - total_de_soldados_perdidos)

## Saída

O programa deve imprimir exatamente quatro linhas, sem rótulos:

    S_bussola
    A_bussola
    S_soldados
    A_soldados

em que:

- `S_bussola` é o número de soldados restantes ao chegar a Ítaca seguindo a bússola;
- `A_bussola` é o total de anos acumulados seguindo a bússola;
- `S_soldados` é o número de soldados restantes ao chegar a Ítaca seguindo a estratégia dos soldados;
- `A_soldados` é o total de anos acumulados seguindo a estratégia dos soldados.

Todos os quatro valores são números inteiros.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/10/dados/arq01.in)

    5
    00,00 70,10 00,00 10,05 11,04
    04,10 00,00 00,00 22,03 00,00
    15,05 00,00 08,10 01,05 06,04
    00,00 09,07 00,00 00,00 00,00
    87,07 07,02 00,00 00,00 00,00
    8
    L
    L
    S
    S
    S
    S
    L
    L

[Saída](https://susy.ic.unicamp.br:9999/mc102/10/dados/arq01.out)

    522
    20
    521
    17

### Teste 02

[Entrada](https://susy.ic.unicamp.br:9999/mc102/10/dados/arq02.in)

    5
    00,00 64,07 91,05 00,00 00,00 93,11
    55,04 62,08 80,06 49,06 00,00 90,04
    57,04 00,00 70,10 70,04 41,11 82,10
    36,02 47,07 63,09 00,00 65,09 46,03
    39,04 00,00 52,07 90,04 54,10 00,00
    13
    S
    S
    L
    N
    L
    L
    S
    L
    L
    S
    O
    S
    L

[Saída](https://susy.ic.unicamp.br:9999/mc102/10/dados/arq02.out)

    0
    75
    110
    49

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/10/dados/arq03.in)

    5
    00,00 29,14 31,05 04,02 04,15 05,13 06,06
    00,00 14,09 04,10 08,10 11,12 10,02 10,06
    00,00 00,00 05,16 36,18 00,00 00,00 00,00
    00,00 16,19 07,06 13,01 00,00 00,00 00,00
    00,00 09,03 00,00 00,00 00,00 15,05 00,00
    10
    S
    S
    S
    S
    L
    L
    L
    L
    L
    L

[Saída](https://susy.ic.unicamp.br:9999/mc102/10/dados/arq03.out)

    576
    8
    499
    68

## Código Base

No arquivo auxiliar `lab10.py`, você encontrará um código base para iniciar o desenvolvimento do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/10) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab10.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux10.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 4.
- O prazo final para submissão é dia 01/11/2026 (domingo).

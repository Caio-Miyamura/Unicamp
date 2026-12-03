# Playlist Ordenada

Você foi contratado para desenvolver um módulo de um novo aplicativo de streaming de música. O objetivo é ajudar os usuários a montar uma playlist para atividades com tempo limitado.

O catálogo contém as músicas disponíveis. Cada música possui três informações:

- `titulo (str)`: nome da música;
- `duracao (int)`: duração da música, em segundos;
- `bpm (int)`: ritmo da música, em batidas por minuto.

Além do catálogo, o programa receberá um tempo limite `T`, em segundos.

## Ordenação das músicas

Antes de montar a playlist, todas as músicas devem ser ordenadas de acordo com os seguintes critérios, nesta ordem:

1.  `duracao`, em ordem crescente;
2.  em caso de empate na duração, `bpm`, em ordem decrescente;
3.  persistindo o empate, `titulo`, em ordem alfabética crescente, sem diferenciar letras maiúsculas de minúsculas.

Para o último critério, considere a comparação entre os títulos convertidos para letras minúsculas. Em Python, isso corresponde, por exemplo, a usar `titulo.lower()` como parte da chave de ordenação.

A capitalização original do título deve ser preservada na saída.

Considere que não haverá duas músicas com a mesma duração, o mesmo `bpm` e títulos idênticos quando comparados sem diferenciar letras maiúsculas de minúsculas.

## Seleção da playlist

Depois de ordenar o catálogo, percorra as músicas nessa ordem, começando pela primeira.

Uma música deve ser inserida na playlist se sua duração puder ser acrescentada ao tempo total acumulado sem ultrapassar `T`, isto é:

``` text
tempo_total + duracao <= T
```

Quando a primeira música da lista ordenada não couber no tempo restante, a seleção pode ser encerrada. Como as músicas estão em ordem não decrescente de duração, nenhuma música posterior poderá caber.

Assim, a playlist final corresponde ao maior prefixo da lista ordenada cuja soma das durações não ultrapassa `T`.

## Entrada

A primeira linha contém um número inteiro `n`, que representa a quantidade de músicas disponíveis no catálogo.

As `n` linhas seguintes contêm os dados de uma música. Cada linha possui o formato:

``` text
titulo duracao bpm
```

O título pode conter uma ou mais palavras. Portanto, os dois últimos elementos da linha correspondem, respectivamente, a `duracao` e `bpm`, e todo o conteúdo anterior forma o `titulo`.

A última linha contém um número inteiro `T`, que representa o tempo máximo da playlist, em segundos.

Considere que `n >= 0`, `T >= 0`, e que `duracao` e `bpm` são inteiros positivos.

## Saída

O programa deve imprimir:

``` text
Músicas selecionadas: X
Tempo total: Y segundos
Playlist:
```

em que:

- `X` é a quantidade de músicas selecionadas;
- `Y` é a soma das durações das músicas selecionadas.

Em seguida, para cada música da playlist, na ordem em que foi selecionada, imprima uma linha no formato:

``` text
P. titulo duracao bpm
```

em que `P` é a posição da música na playlist, começando em 1.

O título deve ser exibido exatamente com a mesma capitalização usada na entrada.

Se nenhuma música for selecionada, as três primeiras linhas ainda devem ser impressas, com `X = 0` e `Y = 0`, e nenhuma linha adicional deve aparecer após `Playlist:`.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/13/dados/arq01.in)

    10
    Dai dai 240 120
    the cure 240 90
    wonderwall 240 100
    abracadabra 200 150
    Sou Mais Voce 200 110
    inseguranca 180 90
    Ate que durou 195 90
    meia noite 190 110
    messy 200 100
    Nothing Else Matters 360 90
    990

[Saída](https://susy.ic.unicamp.br:9999/mc102/13/dados/arq01.out)

    Músicas selecionadas: 5
    Tempo total: 965 segundos
    Playlist:
    1. inseguranca 180 90
    2. meia noite 190 110
    3. Ate que durou 195 90
    4. abracadabra 200 150
    5. Sou Mais Voce 200 110

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/13/dados/arq03.in)

    5
    Evidencias 240 90
    Anunciacao 240 90
    Cheia de Manias 240 100
    trem Bala 200 110
    Tempo Perdido 200 110
    1000

[Saída](https://susy.ic.unicamp.br:9999/mc102/13/dados/arq03.out)

    Músicas selecionadas: 4
    Tempo total: 880 segundos
    Playlist:
    1. Tempo Perdido 200 110
    2. trem Bala 200 110
    3. Cheia de Manias 240 100
    4. Anunciacao 240 90

### Teste 04

[Entrada](https://susy.ic.unicamp.br:9999/mc102/13/dados/arq04.in)

    8
    Ocean Eyes 210 95
    Believer 180 125
    Thunder 180 125
    Demons 180 90
    Radioactive 240 136
    Adventure 180 125
    Yellow 150 87
    Paradise 210 140
    2000

[Saída](https://susy.ic.unicamp.br:9999/mc102/13/dados/arq04.out)

    Músicas selecionadas: 8
    Tempo total: 1530 segundos
    Playlist:
    1. Yellow 150 87
    2. Adventure 180 125
    3. Believer 180 125
    4. Thunder 180 125
    5. Demons 180 90
    6. Paradise 210 140
    7. Ocean Eyes 210 95
    8. Radioactive 240 136

## Código Base

No arquivo auxiliar `lab13.py`, você encontrará um código base para iniciar o desenvolvimento do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/13) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab13.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux13.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 4.
- O prazo final para submissão é dia 22/11/2026 (domingo).

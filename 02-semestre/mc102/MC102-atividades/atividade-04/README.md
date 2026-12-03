# Leilão Eletrônico

Você foi contratado por uma casa de leilões para informatizar o registro de seus pregões. Em cada pregão, um item é oferecido a partir de um valor inicial, e os participantes disputam esse item por meio de lances sucessivos. Um lance somente é válido quando atinge o valor mínimo exigido naquele momento. Ao final do pregão, a casa precisa saber quem arrematou o item e quantos lances foram válidos e inválidos.

Sua tarefa é desenvolver um programa que processe os lances de um pregão, valide cada um de acordo com as regras descritas a seguir e exiba o resultado final.

## Entrada

A entrada começa com dois valores, fornecidos um por linha, nesta ordem:

- **valor_inicial (float)**: valor inicial do item, em reais.
- **incremento (float)**: valor mínimo, em reais, que deve ser acrescentado ao maior lance válido atual para que um novo lance seja considerado válido.

Em seguida, são fornecidos zero ou mais lances. Cada lance ocupa duas linhas, nesta ordem:

- **identificador (str)**: texto que identifica o participante que fez o lance.
- **valor_lance (float)**: valor ofertado pelo participante, em reais.

Os valores reais são fornecidos com ponto como separador decimal.

A leitura termina quando a linha destinada ao identificador contiver exatamente o texto `FIM`. Nesse caso, não será fornecida uma linha com o valor do lance. O texto `FIM` encerra o pregão e não deve ser contabilizado como um lance.

## Validação dos lances

Cada lance deve ser classificado como válido ou inválido de acordo com as seguintes regras:

- Enquanto ainda não houver nenhum lance válido, um lance será válido se seu valor for maior ou igual ao valor inicial do item.
- Depois que houver pelo menos um lance válido, um novo lance será válido se seu valor for maior ou igual ao maior lance válido atual somado ao incremento.

Sempre que um lance for válido, seu valor passará a ser o maior lance válido atual, e o participante que o fez passará a ser o arrematante.

Um lance inválido não altera o maior lance válido atual nem o arrematante. Portanto, o lance seguinte deve ser comparado com o mesmo maior lance válido que existia antes do lance inválido.

## Saída

Caso pelo menos um lance tenha sido válido, o programa deve imprimir quatro linhas no seguinte formato:

``` text
Comprador: IDENTIFICADOR
Valor final: R$ VALOR
Lances válidos: V
Lances inválidos: I
```

`IDENTIFICADOR` deve ser substituído pelo identificador do arrematante, `VALOR` pelo valor final do item, exibido com exatamente duas casas decimais, e `V` e `I` pelas quantidades de lances válidos e inválidos, respectivamente.

Caso nenhum lance tenha sido válido, o programa deve imprimir três linhas no seguinte formato:

``` text
Não houve comprador
Lances válidos: 0
Lances inválidos: I
```

As mensagens e os rótulos devem ser impressos exatamente como apresentados.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/04/dados/arq01.in)

    1000.00
    10.00
    Ana
    1019.95
    Bruno
    1028.72
    Carlos
    1035.98
    Dominique
    1040.22
    FIM

[Saída](https://susy.ic.unicamp.br:9999/mc102/04/dados/arq01.out)

    Comprador: Carlos
    Valor final: R$ 1035.98
    Lances válidos: 2
    Lances inválidos: 2

### Teste 02

[Entrada](https://susy.ic.unicamp.br:9999/mc102/04/dados/arq02.in)

    1000.00
    2.50
    Ana
    1019.95
    Bruno
    1028.72
    Carlos
    1035.98
    Dominique
    1040.22
    FIM

[Saída](https://susy.ic.unicamp.br:9999/mc102/04/dados/arq02.out)

    Comprador: Dominique
    Valor final: R$ 1040.22
    Lances válidos: 4
    Lances inválidos: 0

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/04/dados/arq03.in)

    500.00
    5.00
    Ana
    499.99
    Bruno
    450.00
    Carlos
    300.00
    FIM

[Saída](https://susy.ic.unicamp.br:9999/mc102/04/dados/arq03.out)

    Não houve comprador
    Lances válidos: 0
    Lances inválidos: 3

## Código Base

No arquivo auxiliar `lab04.py`, você encontrará um código base para iniciar o desenvolvimento do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/04) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab04.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux04.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 2.
- O prazo final para submissão é dia 20/09/2026 (domingo).

# Limpando Ladrilhos

<figure>
<em>Figura não incluída no HTML enviado.</em>
</figure>

Você foi contratado por uma fabricante de robôs de limpeza para desenvolver um programa que avalie o desempenho de seus aparelhos. O robô opera em ambientes cujo piso é dividido em ladrilhos quadrados de mesmo tamanho, identificados por pares de coordenadas inteiras `(x, y)`. O robô sempre inicia a faxina na base de recarga, localizada no ladrilho `(0, 0)`.

Por limitação de seu sensor, o robô não registra diretamente o ladrilho em que se encontra. A cada movimento, ele informa apenas o deslocamento realizado em relação ao ladrilho anterior, isto é, a variação horizontal e a variação vertical de sua posição. A partir desses deslocamentos, seu programa deverá reconstruir a trajetória do robô.

Se o robô estiver no ladrilho `(x, y)` e registrar um deslocamento `(dx, dy)`, sua nova posição será:

    (x + dx, y + dy)

O robô se move em linha reta entre a posição anterior e a nova posição. O comprimento de um movimento com deslocamento `(dx, dy)` é dado pela distância euclidiana:

    sqrt(dx² + dy²)

Ao final da faxina, o programa deverá informar:

- a distância total percorrida pelo robô;
- o comprimento do movimento mais longo;
- o ladrilho mais afastado da base alcançado pelo robô;
- a quantidade de ladrilhos distintos que foram ocupados mais de uma vez.

## Trajetória e ocupação dos ladrilhos

A trajetória do robô começa na base `(0, 0)` e continua com as posições obtidas após a aplicação de cada deslocamento. Portanto, se o robô executar `N` deslocamentos, a trajetória conterá `N + 1` posições, contando a posição inicial. Essas posições podem se repetir.

Somente a posição inicial e os destinos dos deslocamentos são considerados ladrilhos ocupados. Ladrilhos intermediários não são considerados ocupados, mesmo que o segmento percorrido pelo robô passe sobre eles.

Um deslocamento pode ser nulo, isto é, `(0, 0)`. Nesse caso, o movimento tem comprimento zero e o robô ocupa novamente o ladrilho em que já estava.

Para contar os ladrilhos ocupados mais de uma vez, considere cada par de coordenadas apenas uma vez. Assim, um ladrilho ocupado duas, três ou mais vezes contribui com `1` para essa quantidade. A base `(0, 0)` também participa dessa contagem caso seja ocupada mais de uma vez.

A distância de um ladrilho `(x, y)` até a base é a distância euclidiana entre `(x, y)` e `(0, 0)`. Se dois ou mais ladrilhos alcançarem a mesma maior distância da base, deve ser escolhido aquele que tiver sido alcançado primeiro ao longo da trajetória. Para isso, a posição inicial `(0, 0)` também deve ser considerada.

## Entrada

A primeira linha contém um número inteiro `N`, que representa a quantidade de deslocamentos realizados pelo robô.

Nas `N` linhas seguintes, cada linha contém dois números inteiros separados por espaço:

    dx dy

em que:

- `dx` é a variação da coordenada horizontal do robô e pode ser negativa, positiva ou nula;
- `dy` é a variação da coordenada vertical do robô e pode ser negativa, positiva ou nula.

Considere que `N >= 0`.

## Saída

O programa deve imprimir exatamente quatro linhas, no seguinte formato:

    Distância total percorrida: T
    Movimento mais longo: M
    Ladrilho mais afastado da base: (x, y)
    Quantidade de ladrilhos ocupados mais de uma vez: Q

em que:

- `T` é a distância total percorrida, exibida com exatamente duas casas decimais;
- `M` é o comprimento do movimento mais longo, exibido com exatamente duas casas decimais;
- `(x, y)` são as coordenadas inteiras do ladrilho mais afastado da base, com um espaço após a vírgula;
- `Q` é a quantidade de ladrilhos distintos que foram ocupados mais de uma vez.

Se `N = 0`, considere que a distância total percorrida e o movimento mais longo são `0.00`, o ladrilho mais afastado da base é `(0, 0)` e nenhum ladrilho foi ocupado mais de uma vez.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/07/dados/arq01.in)

    5
    2 0
    0 2
    -2 0
    0 -2
    3 4

[Saída](https://susy.ic.unicamp.br:9999/mc102/07/dados/arq01.out)

    Distância total percorrida: 13.00
    Movimento mais longo: 5.00
    Ladrilho mais afastado da base: (3, 4)
    Quantidade de ladrilhos ocupados mais de uma vez: 1

### Teste 02

[Entrada](https://susy.ic.unicamp.br:9999/mc102/07/dados/arq02.in)

    4
    3 4
    0 5
    -3 0
    0 -4

[Saída](https://susy.ic.unicamp.br:9999/mc102/07/dados/arq02.out)

    Distância total percorrida: 17.00
    Movimento mais longo: 5.00
    Ladrilho mais afastado da base: (3, 9)
    Quantidade de ladrilhos ocupados mais de uma vez: 0

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/07/dados/arq03.in)

    5
    1 0
    -1 0
    0 0
    1 0
    -1 0

[Saída](https://susy.ic.unicamp.br:9999/mc102/07/dados/arq03.out)

    Distância total percorrida: 4.00
    Movimento mais longo: 1.00
    Ladrilho mais afastado da base: (1, 0)
    Quantidade de ladrilhos ocupados mais de uma vez: 2

## Código Base

No arquivo auxiliar `lab07.py`, você encontrará um código base para iniciar o desenvolvimento do programa, incluindo um exemplo de como ler diversos valores fornecidos na mesma linha.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/07) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab07.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux07.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 2.
- O prazo final para submissão é dia 11/10/2026 (domingo).

# CNH Eletrônica

Você foi contratado para desenvolver um sistema de cálculo de sanções para uma CNH eletrônica. O programa deve ler as infrações cometidas por um motorista e calcular a pontuação total recebida na CNH e o valor total das multas. Além disso, deve informar se houve crime de trânsito, suspensão da CNH ou nenhuma outra sanção.

## Classificação das infrações

As infrações são classificadas em quatro categorias:

- **leve**: multa de R\$ 88,38 e 3 pontos na CNH;
- **média**: multa de R\$ 130,16 e 4 pontos na CNH;
- **grave**: multa de R\$ 195,23 e 5 pontos na CNH;
- **gravíssima**: multa de R\$ 293,47 e 7 pontos na CNH.

Algumas infrações gravíssimas possuem multiplicador 3 ou 10 no valor da multa. Nesses casos, o multiplicador altera apenas o valor da multa: a infração continua acrescentando 7 pontos e deve ser contada como uma única infração gravíssima.

As seguintes infrações devem ser consideradas:

1.  **Transitar na faixa da direita exclusiva para determinado tipo de veículo**

    Especificação: `Faixa`

    Classificação: infração leve.

2.  **Excesso de velocidade**

    Especificação: `Velocidade X Y`, em que `X` é o limite de velocidade da via e `Y` é a velocidade do veículo. Considere que `X` e `Y` são números inteiros positivos e que `Y > X`.

    O percentual excedido deve ser calculado em relação ao limite da via:

    `percentual_excedido = ((Y - X) / X) * 100`

    A classificação é definida da seguinte forma:

    - percentual excedido menor ou igual a 20%: infração média;
    - percentual excedido maior que 20% e menor ou igual a 50%: infração grave;
    - percentual excedido maior que 50%: infração gravíssima com multiplicador 3 e suspensão automática da CNH.

3.  **Transitar com o veículo com lotação excedente**

    Especificação: `Lotacao`

    Classificação: infração média.

4.  **Dirigir sem CNH**

    Especificação: `CNH`

    Classificação: infração gravíssima com multiplicador 3.

5.  **Estacionar distante do meio-fio**

    Especificação: `Estacionamento Z`, em que `Z` é a distância do veículo ao meio-fio, em centímetros (cm). Considere que `Z` é um número inteiro maior ou igual a 50.

    A classificação é definida da seguinte forma:

    - Distância menor ou igual a 100 cm: infração leve;
    - Distância maior que 100 cm: infração média.

6.  **Condutor ou passageiro sem usar o cinto de segurança**

    Especificação: `Cinto`

    Classificação: infração grave.

7.  **Avançar o sinal vermelho**

    Especificação: `Sinal`

    Classificação: infração gravíssima.

8.  **Aplicação da Lei Seca**

    Especificação: `Alcool W`, em que `W` é a quantidade de álcool detectada, em mg/l. Considere que `W` é um número real maior ou igual a 0,05.

    A classificação é definida da seguinte forma:

    - Álcool menor ou igual a 0,33 mg/l: infração gravíssima com multiplicador 10 e suspensão automática da CNH;
    - Álcool maior a 0,33 mg/l: infração gravíssima com multiplicador 10 e crime de trânsito.

9.  **Transitar pela contramão em via de sentido único**

    Especificação: `Contramao`

    Classificação: infração gravíssima.

## Entrada

A primeira linha contém um número inteiro `N`, que representa a quantidade de infrações cometidas pelo motorista. Em seguida, são fornecidas `N` linhas, cada uma contendo exatamente uma das especificações de infração descritas anteriormente.

Considere que `N` é maior ou igual a zero e que todas as especificações fornecidas são válidas. Os nomes das infrações devem ser interpretados exatamente como aparecem no enunciado, inclusive quanto ao uso de letras maiúsculas e minúsculas.

## Sanção adicional

Depois de calcular a pontuação total, o valor total das multas e a quantidade de infrações gravíssimas, o programa deve determinar a mensagem da segunda linha da saída, obedecendo à seguinte ordem de prioridade:

1.  Se o motorista tiver cometido algum crime de trânsito, imprima:

    `Crime de trânsito`

2.  Caso não tenha ocorrido crime de trânsito, imprima:

    `CNH suspensa`

    se pelo menos uma das condições abaixo for satisfeita:

    - alguma das infrações prevê suspensão automática da CNH;
    - a pontuação total é maior ou igual a 40 pontos e nenhuma infração gravíssima foi cometida;
    - a pontuação total é maior ou igual a 30 pontos e exatamente uma infração gravíssima foi cometida;
    - a pontuação total é maior ou igual a 20 pontos e duas ou mais infrações gravíssimas foram cometidas.

3.  Caso nenhuma das condições anteriores seja satisfeita, imprima:

    `Sem demais sanções`

Para a aplicação dos limites de pontuação, toda infração classificada como gravíssima deve ser contada, independentemente de possuir multiplicador ou suspensão automática.

## Saída

A primeira linha deve conter dois valores separados por um espaço:

    PONTOS VALOR

`PONTOS` deve ser substituído pela pontuação total, apresentada como um número inteiro, e `VALOR` pelo valor total das multas, apresentado sem o símbolo `R$` e com exatamente duas casas decimais.

A segunda linha deve conter exatamente uma das seguintes mensagens:

- `Crime de trânsito`
- `CNH suspensa`
- `Sem demais sanções`

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/05/dados/arq01.in)

    1
    Velocidade 50 80

[Saída](https://susy.ic.unicamp.br:9999/mc102/05/dados/arq01.out)

    7 880.41
    CNH suspensa

Nesse caso, a CNH foi suspensa porque a infração prevê suspensão automática. A multa é de R\$ 880,41, pois a infração é gravíssima com multiplicador 3.

### Teste 02

[Entrada](https://susy.ic.unicamp.br:9999/mc102/05/dados/arq02.in)

    3
    Cinto
    Sinal
    Faixa

[Saída](https://susy.ic.unicamp.br:9999/mc102/05/dados/arq02.out)

    15 577.08
    Sem demais sanções

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/05/dados/arq03.in)

    4
    Velocidade 60 65
    Velocidade 60 80
    Contramao
    CNH

[Saída](https://susy.ic.unicamp.br:9999/mc102/05/dados/arq03.out)

    23 1499.27
    CNH suspensa

Nesse caso, a CNH foi suspensa porque o motorista cometeu duas infrações gravíssimas e a pontuação total foi maior ou igual a 20 pontos.

## Código Base

No arquivo auxiliar `lab05.py`, você encontrará um código base para iniciar o desenvolvimento do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/05) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab05.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux05.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 2.
- O prazo final para submissão é dia 27/09/2026 (domingo).

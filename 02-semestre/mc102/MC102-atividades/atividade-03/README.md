# Estratégias de Segundo Tempo

<figure>
<em>Figura não incluída no HTML enviado.</em>
</figure>

Durante o segundo tempo de um jogo da Copa do Mundo, o treinador de um time precisa decidir rapidamente qual estratégia adotar, sem tempo para análises longas.

Imagine que você foi contratado pela comissão técnica da seleção brasileira para desenvolver um sistema que, a partir de algumas informações sobre o andamento do jogo, recomende a melhor estratégia para o time e emita um alerta sobre o risco de desgaste físico dos jogadores.

## Entrada

A entrada é composta por cinco valores, fornecidos um por linha, nesta ordem:

- **diferenca_gols (int)**: diferença entre o número de gols do time e o número de gols do adversário. Por exemplo, o valor 1 indica que o time está vencendo por um gol, -1 indica que está perdendo por um gol e 0 indica empate.
- **minuto_jogo (int)**: minuto atual da partida, de 45 a 90.
- **time_cansado (bool)**: indica se o time está cansado (`True`) ou não (`False`).
- **mata_mata (bool)**: indica se o jogo é eliminatório (`True`) ou se pertence à fase de grupos (`False`).
- **estilo_adversario (str)**: estilo de jogo do adversário, que pode ser `OFENSIVO`, `DEFENSIVO` ou `EQUILIBRADO`.

Considere que a partida termina no minuto 90, sem acréscimos. Portanto, a quantidade de minutos restantes é dada por `90 - minuto_jogo`.

## Definição da estratégia

A estratégia deve ser definida de acordo com as instruções do treinador:

1.  Quando o time estiver perdendo:

    - Se restarem menos de 15 minutos para o fim do jogo:
      - Em um jogo eliminatório ou contra um adversário defensivo, a estratégia será: `Colocar mais um atacante e pressionar a saída de bola`
      - Nas demais situações, a estratégia será: `Reforçar o ataque e buscar mais finalizações`
    - Se restarem pelo menos 15 minutos para o fim do jogo:
      - Caso o time esteja cansado, a estratégia será: `Substituir os jogadores das pontas e manter a formação`
      - Caso o time não esteja cansado, a estratégia será: `Aumentar a intensidade do meio-campo`

2.  Quando o jogo estiver empatado:

    - Se o jogo for eliminatório:
      - Caso restem menos de 10 minutos para o fim e o time esteja cansado, a estratégia será: `Reduzir o ritmo e preservar o time para uma possível prorrogação`
      - Nas demais situações, a estratégia será: `Fazer uma substituição ofensiva em busca da vitória`
    - Se o jogo for da fase de grupos:
      - Contra um adversário ofensivo, a estratégia será: `Explorar os contra-ataques e reforçar a defesa`
      - Contra um adversário defensivo ou equilibrado, a estratégia será: `Manter a posse de bola e controlar o ritmo do jogo`

3.  Quando o time estiver vencendo:

    - Se a vantagem for de um gol:
      - Caso restem menos de 10 minutos para o fim ou o time esteja cansado, a estratégia será: `Reforçar a defesa e administrar a vantagem`
      - Caso nenhuma dessas situações ocorra, a estratégia será: `Controlar a posse de bola e diminuir o ritmo do jogo`
    - Se a vantagem for de dois ou mais gols:
      - Em um jogo eliminatório, a estratégia será: `Poupar jogadores importantes e evitar riscos desnecessários`
      - Em um jogo da fase de grupos, a estratégia será: `Manter a organização do time`

## Alerta de desgaste físico

Para definir o alerta de desgaste físico dos jogadores, calcule uma pontuação de risco que começa em zero. Acrescente um ponto para cada uma das situações abaixo:

- o time está cansado;
- o jogo é eliminatório;
- restam menos de 10 minutos para o fim do jogo.

Essa pontuação deve ser calculada independentemente da estratégia definida.

A mensagem de alerta deve ser determinada da seguinte forma:

- 0 ou 1 ponto: `Situação controlada`
- 2 pontos: `O time apresenta sinais de desgaste`
- 3 pontos: `Alto risco de desgaste físico, considere realizar substituições`

## Saída

O programa deve imprimir duas linhas:

1.  a estratégia recomendada;
2.  a mensagem correspondente ao risco de desgaste físico.

As mensagens devem ser impressas exatamente como apresentadas neste enunciado.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/03/dados/arq01.in)

    -2
    75
    True
    False
    EQUILIBRADO

[Saída](https://susy.ic.unicamp.br:9999/mc102/03/dados/arq01.out)

    Substituir os jogadores das pontas e manter a formação
    Situação controlada

### Teste 06

[Entrada](https://susy.ic.unicamp.br:9999/mc102/03/dados/arq06.in)

    0
    80
    True
    True
    EQUILIBRADO

[Saída](https://susy.ic.unicamp.br:9999/mc102/03/dados/arq06.out)

    Fazer uma substituição ofensiva em busca da vitória
    O time apresenta sinais de desgaste

### Teste 03

[Entrada](https://susy.ic.unicamp.br:9999/mc102/03/dados/arq03.in)

    3
    70
    False
    True
    DEFENSIVO

[Saída](https://susy.ic.unicamp.br:9999/mc102/03/dados/arq03.out)

    Poupar jogadores importantes e evitar riscos desnecessários
    Situação controlada

## Código Base

No arquivo auxiliar lab03.py, você encontrará um código base para iniciar a elaboração dessa tarefa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/03) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar lab03.py.
- No link "Arquivos auxiliares", há um arquivo compactado (aux03.zip) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo é de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Siga as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 1.
- O prazo final para submissão é 13/09/2026 (domingo).

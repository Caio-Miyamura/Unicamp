# Mobilidade Urbana

<figure>
<em>Figura não incluída no HTML enviado.</em>
</figure>

Você decidiu empreender e está desenvolvendo o **EletrIC**, um novo aplicativo de mobilidade urbana focado em sustentabilidade e no apoio a carros elétricos.

Uma das funcionalidades desse aplicativo é o *Assistente de Rota*, que auxilia motoristas a decidir se conseguem aceitar viagens longas sem comprometer sua agenda pessoal. Para isso, o programa deve calcular o tempo total da viagem, composto pelo tempo de estrada e, quando necessário, pelo tempo de recarga da bateria.

Considere que o consumo de bateria é diretamente proporcional à distância percorrida e que o tempo de recarga é diretamente proporcional ao percentual de bateria recarregado. Se a bateria atual não for suficiente para completar a viagem, o carro poderá realizar uma ou mais recargas ao longo do trajeto. Para simplificar, considere apenas o tempo total necessário para repor o déficit de bateria, que pode corresponder a um percentual superior a 100%. Desconsidere qualquer tempo adicional de acesso, espera ou conexão no eletroposto. O motorista só realizará recargas se o déficit de bateria for maior que zero.

## Entrada

A entrada é composta por seis valores, fornecidos um por linha, nesta ordem:

- **distancia (float)**: distância total da viagem, em quilômetros (valor não negativo).
- **velocidade (float)**: velocidade média durante o trajeto, em km/h (valor positivo).
- **bateria_atual_pct (int)**: porcentagem atual da bateria do veículo (valor entre 0 e 100).
- **autonomia_km_100pct (float)**: distância, em quilômetros, que o carro consegue percorrer com 100% de bateria (valor positivo).
- **tempo_recarga_100pct (int)**: tempo, em minutos, necessário para recarregar o equivalente a 100% da capacidade da bateria (valor não negativo).
- **tempo_disponivel (int)**: tempo total, em minutos, que o motorista tem até o compromisso (valor não negativo).

## Saída

O programa deve imprimir `True` se o tempo total da viagem (tempo de estrada mais tempo de recarga, quando houver) for menor ou igual ao tempo disponível. Caso contrário, deve imprimir `False`.

Exemplos de entradas e saídas esperadas pelo programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/02/dados/arq01.in)

    266.5
    74.5
    41
    445.1
    159
    301

[Saída](https://susy.ic.unicamp.br:9999/mc102/02/dados/arq01.out)

    True

### Teste 02

[Entrada](https://susy.ic.unicamp.br:9999/mc102/02/dados/arq02.in)

    72.9
    72.0
    9
    463.3
    119
    75

[Saída](https://susy.ic.unicamp.br:9999/mc102/02/dados/arq02.out)

    True

### Teste 04

[Entrada](https://susy.ic.unicamp.br:9999/mc102/02/dados/arq04.in)

    298.5
    73.3
    9
    240.0
    222
    477

[Saída](https://susy.ic.unicamp.br:9999/mc102/02/dados/arq04.out)

    False

## Código Base

No arquivo auxiliar lab02.py, você encontrará um código base para iniciar a elaboração do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/02) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar lab02.py.
- No link "Arquivos auxiliares", há um arquivo compactado (aux02.zip) que contém todos os arquivos dos testes abertos (entradas e saídas esperadas).
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo é de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha utilizada para acessar o sistema da DAC.
- Siga as instruções de submissão descritas neste enunciado.
- Serão considerados apenas os resultados da última submissão.
- Esta tarefa tem peso 1.
- O prazo final para submissão é 06/09/2026 (domingo).

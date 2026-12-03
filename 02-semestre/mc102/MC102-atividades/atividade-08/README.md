# Formatação de Legendas

Uma plataforma de vídeos recebe legendas em formato de texto bruto. Antes de serem exibidas, essas legendas precisam ser processadas para identificar o instante de exibição de cada mensagem, validar os marcadores de formatação e ajustar o texto ao limite de caracteres por linha suportado pelo player.

## Entrada

A entrada é composta por duas linhas:

- a primeira linha contém uma string com todas as legendas do trecho de vídeo, sem quebras de linha;
- a segunda linha contém um número inteiro `C`, que representa o número máximo de caracteres permitido em cada linha do texto de uma legenda.

Considere que `C >= 1`.

Cada legenda começa com um marcador de tempo no formato `[mm:ss]`, em que `mm` representa os minutos e `ss` os segundos. As legendas são fornecidas em ordem cronológica.

O texto de uma legenda é o trecho que aparece depois de seu marcador de tempo e antes do marcador de tempo seguinte, ou até o final da string no caso da última legenda. O espaço que aparece imediatamente após o marcador de tempo e eventuais espaços usados apenas para separar o final de uma legenda do marcador de tempo seguinte não fazem parte do texto da legenda.

Por exemplo, tanto

    [00:05] Primeira legenda [00:10] Segunda legenda

quanto

    [00:05] Primeira legenda[00:10] Segunda legenda

representam duas legendas com os textos `Primeira legenda` e `Segunda legenda`.

## Marcadores de formatação

O texto pode conter dois tipos de formatação:

- **negrito**, delimitado por asteriscos simples: `*texto*`;
- **itálico**, delimitado por sublinhados: `_texto_`.

Cada ocorrência de `*` ou `_` deve ser interpretada como um marcador de formatação.

A sintaxe de cada legenda deve ser validada independentemente, percorrendo seus caracteres da esquerda para a direita:

- se não houver nenhuma formatação aberta, um `*` abre uma formatação em negrito e um `_` abre uma formatação em itálico;
- se houver uma formatação aberta, apenas outro marcador do mesmo tipo pode fechá-la;
- se, enquanto uma formatação estiver aberta, aparecer um marcador do outro tipo, a legenda possui erro de sintaxe;
- ao final da legenda, não pode restar nenhuma formatação aberta.

Não é permitido aninhar nem cruzar formatações de tipos diferentes.

Dois marcadores iguais consecutivos abrem e fecham imediatamente uma formatação vazia. Assim, `**` e `__`, isoladamente, não constituem erros de sintaxe.

A validação deve ser feita antes do ajuste de linha. Portanto, uma formatação pode começar em uma linha da saída e terminar em outra linha da mesma legenda.

Se uma legenda tiver erro de sintaxe, seu texto não deve passar pelo ajuste de linha.

## Ajuste de linha

Para cada legenda com sintaxe válida, apenas o texto da legenda deve respeitar o limite de `C` caracteres por linha. O marcador `[mm:ss]` e o espaço impresso depois dele na primeira linha não entram nessa contagem.

Os marcadores `*` e `_` fazem parte do texto e contam como caracteres.

A divisão em linhas deve ser feita apenas nos espaços entre palavras, sem dividir uma palavra. As palavras devem ser processadas na ordem original:

- se a próxima palavra couber na linha atual, considerando também o espaço que a separa da palavra anterior, ela deve ser acrescentada à linha;
- caso contrário, a palavra deve iniciar uma nova linha.

Considere que nenhuma palavra, incluindo eventuais marcadores `*` ou `_` junto a ela, possui mais de `C` caracteres.

## Saída

As legendas devem ser exibidas na mesma ordem em que aparecem na entrada.

Para uma legenda com sintaxe válida, a primeira linha deve começar com o marcador de tempo, seguido de um espaço e da primeira linha do texto:

    [mm:ss] texto

Se houver quebra de linha, as linhas seguintes devem conter apenas a continuação do texto, sem repetir o marcador de tempo.

Para uma legenda com erro de sintaxe, deve ser impressa apenas a mensagem:

    Erro de sintaxe em [mm:ss]

O conteúdo dessa legenda não deve ser exibido.

Exemplos de entradas e saídas esperadas pelo seu programa:

### Teste 01

[Entrada](https://susy.ic.unicamp.br:9999/mc102/08/dados/arq01.in)

    [00:00] Chegamos finalmente ao centro historico! [00:14] O ingresso custa *dez euros* e vale para o dia todo [00:30] Nao esqueca de trazer _garrafa de agua_ no verao.
    40

[Saída](https://susy.ic.unicamp.br:9999/mc102/08/dados/arq01.out)

    [00:00] Chegamos finalmente ao centro historico!
    [00:14] O ingresso custa *dez euros* e vale para
    o dia todo
    [00:30] Nao esqueca de trazer _garrafa de agua_
    no verao.

### Teste 04

[Entrada](https://susy.ic.unicamp.br:9999/mc102/08/dados/arq04.in)

    [00:05] Hoje __vamos aprender uma receita **muito simples.[00:15] Agora vamos *_misturar todos os ingredientes com cuidado_*.[00:25] _Depois disso, coloque a massa no forno e espere aproximadamente trinta minutos.*
    79

[Saída](https://susy.ic.unicamp.br:9999/mc102/08/dados/arq04.out)

    [00:05] Hoje __vamos aprender uma receita **muito simples.
    Erro de sintaxe em [00:15]
    Erro de sintaxe em [00:25]

### Teste 05

[Entrada](https://susy.ic.unicamp.br:9999/mc102/08/dados/arq05.in)

    [07:14] Durante os primeiros meses de vida, os filhotes aprendem diversos comportamentos observando e interagindo com outros indivíduos do grupo[07:35] *As brincadeiras também possuem uma função importante, pois permitem desenvolver habilidades relacionadas à _caça, defesa_ e comunicação*[07:58] Em algumas espécies, os adultos toleram comportamentos que normalmente seriam considerados inadequados quando são realizados por indivíduos muito jovens.[08:21] Esse período de aprendizagem pode durar vários meses e é *fundamental para o desenvolvimento social* dos animais.[08:47] Conforme crescem, os filhotes passam a explorar regiões cada vez mais distantes e começam a demonstrar _maior independência em relação aos adultos_.
    70

[Saída](https://susy.ic.unicamp.br:9999/mc102/08/dados/arq05.out)

    [07:14] Durante os primeiros meses de vida, os filhotes aprendem diversos
    comportamentos observando e interagindo com outros indivíduos do grupo
    Erro de sintaxe em [07:35]
    [07:58] Em algumas espécies, os adultos toleram comportamentos que normalmente
    seriam considerados inadequados quando são realizados por indivíduos
    muito jovens.
    [08:21] Esse período de aprendizagem pode durar vários meses e é *fundamental
    para o desenvolvimento social* dos animais.
    [08:47] Conforme crescem, os filhotes passam a explorar regiões cada vez mais
    distantes e começam a demonstrar _maior independência em relação aos
    adultos_.

## Código Base

No arquivo auxiliar `lab08.py`, você encontrará um código base para iniciar o desenvolvimento do programa.

## Orientações

- Veja [aqui](https://susy.ic.unicamp.br:9999/mc102/08) a página de submissão da tarefa.
- O arquivo a ser submetido deve se chamar `lab08.py`.
- No link **Arquivos auxiliares**, há um arquivo compactado (`aux08.zip`) que contém todos os arquivos dos testes abertos, incluindo as entradas e as saídas esperadas.
- O laboratório é composto por 10 testes abertos e 10 testes fechados.
- O limite máximo será de 20 submissões.
- Acesse o sistema SuSy com seu RA (apenas números) e a senha que você utiliza para acessar o sistema da DAC.
- Você deve seguir as instruções de submissão descritas no enunciado.
- Será considerado apenas o resultado da última submissão.
- Esta tarefa tem peso 3.
- O prazo final para submissão é dia 18/10/2026 (domingo).

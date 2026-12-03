# Projeto final de EA772 · Circuitos Lógicos

O projeto reúne três circuitos digitais desenvolvidos no Logisim: uma memória ROM, uma unidade lógica e aritmética (ULA) e um contador de 4 bits com carga síncrona. O arquivo `relatorio.pdf` apresenta o desenvolvimento teórico e os diagramas de cada circuito.

## Como abrir os circuitos

1. Na página principal do repositório no GitHub, clique em **Code → Download ZIP**.
2. Extraia o arquivo ZIP. No Windows, clique com o botão direito sobre ele e selecione **Extrair tudo**.
3. Abra o **Logisim 2.7.2**, versão usada no projeto, e selecione **Arquivo → Abrir**.
4. Dentro da pasta da disciplina EA772, entre em `projeto-final/logisim/` e escolha um dos arquivos `.circ`.
5. Na barra de ferramentas do Logisim, selecione a ferramenta com o **ícone de mão**. Clique em um pino de entrada para alternar seu valor entre `0` e `1`.

## 1. Memória ROM — `memoria_ROM.circ`

O projeto completo prevê quatro blocos, com quatro palavras de 4 bits em cada bloco. O arquivo do Logisim mostra em detalhe o **bloco 00**. Os dois pinos à esquerda selecionam o bloco. Os dois pinos próximos ao centro selecionam a linha. Na parte inferior, os 16 pinos estão organizados em quatro grupos de quatro, que representam os dados das quatro linhas.

### Teste de leitura

1. Coloque os dois seletores de bloco em `0`. Observe que o fio identificado como **Bloco 00** fica ativo.
2. Na parte inferior, configure o primeiro grupo de quatro pinos como `1010` e o segundo como `0101`, da esquerda para a direita. Usar padrões diferentes facilita identificar qual linha está sendo lida.
3. Coloque os dois seletores de linha em `0`. O fio **Linha 00** deve ficar ativo. Observe os quatro fios horizontais do barramento na parte inferior do circuito. De cima para baixo, eles devem reproduzir `1010`.
4. Mude a seleção de linha até ativar **Linha 01**. O barramento deve passar para `0101`, mesmo que os pinos do primeiro grupo continuem em `1010`.
5. Mantendo **Linha 01** selecionada, altere um pino do primeiro grupo. A saída deve continuar em `0101`. Selecione **Linha 00** novamente para ver a alteração.

Esse último passo verifica se apenas a linha selecionada controla o barramento. Para conferir o decodificador de blocos, experimente também as outras três combinações dos seletores à esquerda e acompanhe qual dos fios **Bloco 01**, **Bloco 02** ou **Bloco 03** fica ativo.

## 2. Unidade lógica e aritmética — `circuito_ULA.circ`

As entradas `X` e `Y` representam os dois operandos. Os pinos `F1`, `F2`, `F3` e `F4` selecionam a operação. À direita ficam os quatro bits do resultado e os indicadores **Negativo**, **Carry**, **Overflow** e **Zero**.

**Como ler os bits:** no desenho, `X0` fica acima de `X1`, `X2` e `X3`. O bit `X0` vale 1, `X1` vale 2, `X2` vale 4 e `X3` vale 8. Assim, para inserir `X = 0011` (3), ligue `X1` e `X0`. A mesma regra vale para `Y`. Leia o resultado na ordem `S3 S2 S1 S0`. Nos testes abaixo, os códigos de função estão na ordem `F1 F2 F3 F4`.

### Teste de soma: 3 + 2

1. Coloque os quatro seletores de função em `0` (`F = 0000`).
2. Configure `X = 0011` (3) e `Y = 0010` (2).
3. O resultado esperado é `0101` (5). No desenho, apenas `S2` e `S0` devem estar em `1`. Os quatro indicadores devem ficar em `0`.

### Teste de subtração: 5 − 3

1. Configure `F = 0101`: ligue `F2` e `F4`.
2. Configure `X = 0101` (5) e `Y = 0011` (3).
3. O resultado esperado é `0010` (2). Apenas `S1` deve estar em `1`.
4. Mantenha a função e troque os operandos: `X = 0011` e `Y = 0101`. Agora o resultado esperado é `1110`, que representa −2 em complemento de dois. O indicador **Negativo** deve acender.

### Teste de complemento bit a bit

1. Configure `F = 1010`: ligue `F1` e `F3`.
2. Coloque `X = 0101`. O resultado esperado é `1010`: cada bit de `X` aparece invertido.
3. Altere `Y` e mantenha `X` fixo. O resultado deve continuar em `1010`, pois essa operação usa apenas `X`.

### Teste dos indicadores Carry, Zero e Overflow

- **Carry e Zero:** selecione soma (`F = 0000`) e faça `1111 + 0001`. A soma completa é `10000`. Os quatro bits de saída ficam em `0000`, então **Zero = 1**. O quinto bit aparece em **Carry = 1**.
- **Overflow e Negativo:** ainda em soma, faça `0111 + 0001`. A saída será `1000`. Em complemento de dois de 4 bits, o maior positivo é 7. Como `7 + 1` ultrapassa esse limite, **Overflow = 1**. O bit `S3` também fica em `1`, acendendo **Negativo**, enquanto **Carry = 0**.

## 3. Contador de 4 bits com carga síncrona — `Somador_4bits.circ`

Este é o circuito do **Projeto 3** do relatório. Os pinos `A`, `B`, `C` e `D` definem o valor a carregar, sendo `A` o bit de peso 8 e `D` o de peso 1. O pino de controle abaixo deles está identificado como `L0` no desenho e corresponde ao `LD` do relatório. Em `0`, ele seleciona a carga do valor. Em `1`, seleciona a contagem.

As quatro saídas estão distribuídas na horizontal. A saída mais à esquerda corresponde ao bit de peso 1. Para ler o número na ordem binária habitual, observe as saídas **da direita para a esquerda**.

### Teste de carga: começar no número 5

1. Deixe os pulsos automáticos do clock desativados para acompanhar cada mudança.
2. Coloque `L0 = 0` e configure `A B C D = 0101`: ligue `B` e `D`.
3. Clique no clock com a ferramenta de mão. O valor é carregado quando o clock passa de `0` para `1`, a **borda de subida**. Se ele já estiver em `1`, clique uma vez para voltar a `0` e outra vez para subir.
4. Após a subida, leia as saídas da direita para a esquerda. O resultado esperado é `0101` (5).

### Teste de contagem: avançar de 5 para 6 e 7

1. Partindo do valor 5, mude `L0` para `1`. A saída deve permanecer em `0101` até a próxima borda de subida.
2. Faça o clock passar de `1` para `0`. A saída deve continuar em `0101`.
3. Faça o clock passar de `0` para `1`. A saída deve avançar para `0110` (6).
4. Repita o ciclo de descida e subida. Na nova subida, a saída deve passar para `0111` (7).

### Teste de retorno ao zero: passar de 15 para 0

1. Coloque `L0 = 0`, ligue `A`, `B`, `C` e `D` e aplique uma borda de subida. A saída deve mostrar `1111` (15).
2. Coloque `L0 = 1` e aplique outra borda de subida. A saída deve passar para `0000`.
3. Aplique mais uma borda de subida. A saída deve passar para `0001`, confirmando que a contagem recomeçou.

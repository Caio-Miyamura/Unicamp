# Tarefa 10 - Combinações com subrotina recursiva

**Disciplina:** Introdução a Sistemas de Computação Digital (EA869)  
**Aluno:** Caio Tatsuo Miyamura - RA 278401  
**Microcontrolador:** ATmega328P

## Sobre o projeto

Programa em Assembly AVR que calcula combinações `C(N,K)` usando uma subrotina recursiva. O programa passa `N` e `K` pela pilha, aplica os casos-base e devolve o resultado pela pilha.

O código-fonte está no arquivo [`Projeto10.asm`](Projeto10.asm), com extensão `.asm` para o GitHub identificar e classificar a linguagem Assembly. Não coloque o código apenas em um bloco do README: mantenha o arquivo `.asm` no repositório.

## Como abrir e executar no AVR-SIM

1. Baixe ou clone este repositório e extraia os arquivos.
2. Abra o AVR-SIM.
3. No menu **Project**, escolha **Open** e selecione `Projeto10.asm`.
4. Clique em **Assemble** para montar o programa.
5. Clique em **Simulate** e depois em **Run/Go** para executar até o loop `fim`.
6. Confira o resultado em `r16`. O ponteiro da pilha deve retornar a `0x08FF` após o programa principal retirar o resultado.

O caso ativo é `N=10`, `K=3`; o resultado esperado é `120` (`0x78`). Para executar outro caso, no bloco `principal` do arquivo `.asm`, comente as duas linhas do caso ativo e descomente as duas linhas do caso desejado. Deixe somente um par `N,K` ativo por vez.

## Regra usada

```text
f(N,K) = N                         se K = 1
f(N,K) = 1                         se K = N
f(N,K) = f(N-1,K) + f(N-1,K-1)    se 1 < K < N
```

## Fluxograma

O arquivo [`fluxograma.mmd`](fluxograma.mmd) contém o código-fonte Mermaid. Para o GitHub exibir o diagrama, o código também precisa ficar em um bloco `mermaid` no README, como abaixo:

```mermaid
flowchart TD
    A([Inicio]) --> B[Inicializar pilha]
    B --> C[Empilhar N e K]
    C --> D[Chamar combina]
    D --> E{K igual a 1?}
    E -- Sim --> F[Resultado igual a N]
    E -- Nao --> G{K igual a N?}
    G -- Sim --> H[Resultado igual a 1]
    G -- Nao --> I[Preparar N menos 1 e K]
    I --> J[Calcular combina recursivamente]
    J --> K[Preparar N menos 1 e K menos 1]
    K --> L[Calcular combina recursivamente]
    L --> M[Somar os dois resultados]
    F --> N[Empilhar resultado e retornar]
    H --> N
    M --> N
    N --> O[Principal recupera o resultado]
    O --> P([Fim])
```

## Relatório

O relatório da atividade será acrescentado posteriormente como `Relatorio_Tarefa10.pdf` na pasta principal deste projeto. Ele documentará os testes executados no AVR-SIM e incluirá as capturas de registradores e da SRAM.

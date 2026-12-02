# EX028 · Oficinas STEM e Aprendizagem Baseada em Projetos

**FEEC · Unicamp** | **Professor Fabiano Fruett** | **2º semestre de 2026**

A EX028 aproxima a universidade de estudantes do Ensino Fundamental II e Médio por meio de oficinas de extensão. A disciplina combina eletrônica, programação e trabalho em equipe. O planejamento parte de uma pergunta que os estudantes podem investigar, e a análise da oficina considera o que eles conseguiram explicar após o experimento.

## Projeto · Tintas e luzes

**Por que vermelho e verde dão uma cor no papel e outra na BitDogLab?** A turma investiga essa pergunta em quartetos. Primeiro mistura tintas, depois prevê o que acontecerá ao ligar duas luzes da placa. Por fim, muda a iluminação de uma mesma cartolina para investigar como a cor percebida depende tanto da fonte quanto do material.

**Equipe:** Caio Miyamura, Enzo e Victor.  
**Material do grupo:** [Roteiro de apresentação organizado por slide](roteiro.html) · Para visualizar com a formatação original, baixe o HTML e abra-o no navegador.

### Documentação da entrega

| Item | Arquivo ou pasta |
|---|---|
| Repositório do projeto | [Pasta da EX028](./) · [Raiz do repositório Unicamp](../../../) |
| Fotos e registros | [Registros da coordenação da escola](fotos/) |
| Materiais e componentes | [Planilha de materiais e custos](materiais/Materiais.xlsx) · [Componentes da placa](montagem/) |
| Softwares, bibliotecas e ferramentas | [Ambientes e dependências](software/) |
| Códigos-fonte e firmware | [Programa RGB em MicroPython](codigo/main.py) · [Configuração](montagem/) |
| Esquemas, montagem e configuração | [Mapa de pinos e instruções de uso](montagem/) |
| Roteiro e materiais de apoio | [Roteiro completo por slide](roteiro.html) · [Sequência da oficina](#sequência-da-oficina) |

O programa RGB foi preparado como material complementar para reproduzir a demonstração em uma BitDogLab v6.3. A validação na placa e a identificação do firmware original da equipe estão pendentes.

### Preparação

Cada quarteto recebe uma folha branca, três pincéis e três tintas (vermelha, verde e azul). Para a demonstração coletiva, separe a cartolina com as faixas coloridas e a BitDogLab com alimentação e controle dos canais RGB. Antes da oficina, teste as combinações de luz e confira se a borda da faixa vermelha é visível do fundo da sala.

### Sequência da oficina

| Slides | Ação da turma | O que observar |
|---|---|---|
| 1 | Conhecer a equipe e conversar sobre a Unicamp. | O que os estudantes já sabem sobre uma universidade pública? |
| 2–3 | Misturar guache vermelho e verde, guardar a amostra e comparar com os colegas. | O tom depende dos pigmentos e das proporções. Pode tender ao marrom ou ao verde-oliva. |
| 4–7 | Prever a cor e observar os canais vermelho e verde ligados juntos na placa. | Com intensidades adequadas, as duas luzes produzem a percepção de amarelo. |
| 8–9 | Observar a faixa vermelha sobre fundo branco sob luz vermelha e depois verde. | Sob vermelho, a borda pode perder contraste. Sob verde, a faixa tende a escurecer em relação ao fundo. |
| 10–11 | Acrescentar o canal azul e identificar quem emite e quem reflete luz. | Os três canais equilibrados podem produzir a percepção de branco. |
| 12–15 | Explicar uma observação e comparar a resposta com a previsão inicial. | Cada quarteto completa “Eu achava que ___, mas descobri que ___”. |

### O que a oficina ensina

Na placa, a luz dos canais ligados chega ao olho em conjunto. No papel, a luz da sala incide sobre a tinta e os pigmentos absorvem parte dela. Ao misturar pigmentos, muda a composição da luz refletida. A cartolina permite testar essa ideia mantendo o material fixo e mudando apenas a luz incidente.

### Avaliação e reflexão após a aplicação

Para verificar a aprendizagem, peça ao quarteto que explique como obter amarelo na placa e por que a faixa vermelha escurece sob luz verde. Registre uma previsão inicial e a explicação final nas palavras da turma. Elas ajudam a identificar se os estudantes relacionaram o resultado à emissão de luz ou à reflexão pelo papel.

| Registro a completar após a oficina | Evidência a registrar |
|---|---|
| Aplicação | Data, escola, ano escolar e número de participantes. |
| Aprendizagem | Uma previsão inicial, uma observação e a explicação final do quarteto. |
| Análise da equipe | Qual etapa funcionou, qual dificuldade apareceu e que mudança testar na próxima edição. |

### Referências

- [EX028 · Ementa e oferecimento na DAC/Unicamp](https://www.dac.unicamp.br/portal/caderno-de-horarios/2026/2/S/G/FEEC/EX028)
- [BitDogLab · Repositório da plataforma educacional](https://github.com/BitDogLab/BitDogLab)


# Montagem e configuração

A demonstração complementar usa os componentes já soldados na BitDogLab v6.3. Confira a revisão impressa na sua placa e a correspondência dos pinos antes de carregar o programa.

| Componente integrado | GPIO | Função |
|---|---|---|
| Botão A | 5 | Avança a cor ao pressionar e soltar |
| LED RGB · vermelho | 13 | Saída PWM |
| LED RGB · verde | 11 | Saída PWM |
| LED RGB · azul | 12 | Saída PWM |

1. Conecte a placa ao computador com um cabo USB de dados. No Thonny, selecione o interpretador MicroPython da placa e a porta USB correspondente. A demonstração pressupõe que o módulo Pico já execute MicroPython.
2. Abra o [main.py](../codigo/main.py) no Thonny e execute com F5. O LED deve começar vermelho. Pressione A para percorrer verde, amarelo, azul e branco. O próximo toque volta ao vermelho.
3. Aponte a luz para a cartolina. Compare a faixa vermelha e o fundo branco sob luz vermelha e depois sob luz verde. Para ajustar o branco, reduza o valor do canal dominante em `maximos` e execute de novo.
4. Para iniciar sem o computador, salve o programa na placa como `main.py` e reinicie. Se a placa já tiver um programa da oficina, preserve uma cópia antes de substituí-lo.

[Pinagem de referência da v6.3](https://github.com/ThiagoSousa81/Datasheet-BitDogLab)

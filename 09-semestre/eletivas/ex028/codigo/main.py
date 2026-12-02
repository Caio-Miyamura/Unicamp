"""Demonstração complementar para BitDogLab v6.3 com MicroPython."""
from machine import Pin, PWM
from time import sleep_ms

# Ordem dos canais: vermelho, verde, azul. Ajuste o máximo de cada canal
# até que a combinação dos três pareça branca no ambiente da oficina.
maximos = (32000, 32000, 32000)
cores = ((1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 1, 1))
canais = [PWM(Pin(pino)) for pino in (13, 11, 12)]
for canal in canais:
    canal.freq(1000)
botao = Pin(5, Pin.IN, Pin.PULL_UP)
indice = 0
while True:
    for canal, ativo, maximo in zip(canais, cores[indice], maximos):
        canal.duty_u16(ativo * maximo)
    while botao.value():
        sleep_ms(10)
    sleep_ms(30)
    if botao.value():
        continue
    while not botao.value():
        sleep_ms(10)
    sleep_ms(30)
    indice = (indice + 1) % len(cores)

import sys
from rich import print
from time import sleep

def print_lyrics():
 lines = [
        ("Em minhas mãos agora", 0.09),
        ("'Tá cada parte desse nossa história", 0.076),
        ("E eu não sei se eu rasgo ou jogo fora", 0.10),
        ("E o que é que eu faço agora?", 0.150),
        ("", 0.4),  # pausa dramática
        ("Cometi a loucura de nossas fotos rasgar", 0.150),
        ("E uma por uma eu vou ter que colar", 0.105),
        ("", 0.3),
        ("Mas foi na hora da raiva", 0.09),
        ("Na hora, na hora da raiva", 0.065)  # acelera no final
    ]
 
 for line, char_delay in lines:
        if line == "":  # pausa entre estrofes
            sleep(char_delay)
            continue
        for char in line:
            print(char, end="", flush=True)
            sleep(char_delay)
        print("")  # pula linha após cada verso
        sleep(0.35)  # pausa entre versos — ajustável

if __name__ == "__main__":
    print_lyrics()
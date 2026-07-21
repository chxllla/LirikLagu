import sys
import time

def lirik():
    lirik = [
        ("And you don't seem to understand", 0.08),
        ("A shame, you seemed an honest man", 0.08),
        ("And all the fears you hold so dear", 0.08),
        ("Will turn to whisper in your ear", 0.1),
        ("And you know what they say might hurt you", 0.07),
        ("And you know that it means so much", 0.07),
        ("And you don't even feel a thing", 0.12)
    ]
    delay = [0.6, 0.7, 0.6, 1.2, 0.4, 0.5, 1.5]

    print("\nDuvet - bôa")
    time.sleep(2)

    for i, (line, delay_karakter) in enumerate(lirik):
        for karakter in line:
            print (karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay[i])
        print('')
    print("\nCode by: Chilla")

lirik()

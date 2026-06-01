class KeyPressSeq:
    def __init__(self, keys: list[str]):
        self.keys = keys
    
    def __repr__(self):
        return f'KeyPressSeq({self.keys})'

class CharConverterSeq(KeyPressSeq): ...

charmap = {
    'A': KeyPressSeq(['Ans']),
    'B': KeyPressSeq(['ALPHA', '(-)']),
    'C': KeyPressSeq(['ALPHA', '°']),
    'D': KeyPressSeq(['ALPHA', 'x^-1']),
    'E': KeyPressSeq(['ALPHA', 'sin']),
    'F': KeyPressSeq(['ALPHA', 'cos']),
    'G': KeyPressSeq(['ALPHA', 'tan']),
    'H': KeyPressSeq(['x']),
    'I': KeyPressSeq(['ALPHA', 'S<=>D']),
    'J': CharConverterSeq(['7', '4', '6']),
    'K': CharConverterSeq(['7', '1', '3']),
    'L': CharConverterSeq(['7', '4', '7']),
    'M': CharConverterSeq(['7', '4', '8']),
    'N': CharConverterSeq(['7', '4', '9']),
    'O': CharConverterSeq(['7', '1', '4']),
    'P': CharConverterSeq(['7', '1', '5']),
    'Q': CharConverterSeq(['7', '2', '4']),
    'R': CharConverterSeq(['7', 'DOWN', '1', '1']),
    'S': CharConverterSeq(['7', '2', '5']),
    'T': CharConverterSeq(['7', '1', '6']),
    'U': CharConverterSeq(['7', 'DOWN', '2', '1']),
    'V': CharConverterSeq(['7', '1', '7']),
    'W': CharConverterSeq(['7', 'DOWN', '1', '2']),
    'X': CharConverterSeq(['7', '1', '8']),
    'Y': CharConverterSeq(['7', '1', '9']),
    'Z': CharConverterSeq(['7', '2', '6']),

    'f': KeyPressSeq([')']),

    'h': KeyPressSeq(['SHIFT', '(']),
    'i': KeyPressSeq(['SHIFT', '0']),
    
    'k': KeyPressSeq(['x^2']),
    'l': KeyPressSeq(['OPTN', 'UP', '1', '1']),
    'm': KeyPressSeq(['OPTN', 'UP', '1', '2']),
    'n': KeyPressSeq(['OPTN', 'UP', '1', '3']),
    'o': KeyPressSeq(['OPTN', 'UP', '1', '4']),
    'p': KeyPressSeq(['OPTN', 'UP', '1', '5']),
    'q': KeyPressSeq(['OPTN', 'UP', '1', '6']),
    'r': KeyPressSeq(['SHIFT', 'ln(']),
    's': KeyPressSeq(['SHIFT', 'log(']),
    't': KeyPressSeq(['√(']),
    'u': KeyPressSeq(['ln(']),
    'v': KeyPressSeq(['SHIFT', '√(']),
    'w': KeyPressSeq(['sin']),
    'x': KeyPressSeq(['cos']),
    'y': KeyPressSeq(['tan']),
    'z': KeyPressSeq(['SHIFT', 'sin']),

    ' ': KeyPressSeq(['ENG']),
    '.': KeyPressSeq(['.']),
    ',': KeyPressSeq([',']),
    '0': KeyPressSeq(['0']),
    '1': KeyPressSeq(['1']),
    '2': KeyPressSeq(['2']),
    '3': KeyPressSeq(['3']),
    '4': KeyPressSeq(['4']),
    '5': KeyPressSeq(['5']),
    '6': KeyPressSeq(['6']),
    '7': KeyPressSeq(['7']),
    '8': KeyPressSeq(['8']),
    '9': KeyPressSeq(['9']),
}

import random

def main():
    text = input('Enter the text you want to display: ')
    if len(text) > 17:
        exit(print('The text must be at most 17 characters long'))
    
    text = text.ljust(17)
    random.seed(text)

    norm_seqs: dict[int, KeyPressSeq] = {}
    conv_seqs: list[CharConverterSeq] = []

    for i, char in enumerate(text):
        seq = charmap.get(char)
        if seq is None:
            exit(print(f'Unsupported character: {char!r}'))
        
        if isinstance(seq, CharConverterSeq):
            conv_seqs.append(seq)
        else:
            norm_seqs[i] = seq
    
    total_keys = [
        'SHIFT', '9', '3', '=', 'AC',
        'MENU', '2',
        'SHIFT', 'MENU', '1', '3',
        '1', 'SHIFT', '8', 'DOWN', '2', '7', '=', 'UP', 'LEFT',
        'SHIFT', '.',
        'LEFT', 'LEFT', 'RIGHT',
        'ENG', 'LEFT', '9', 'DEL', 'DEL', 'RIGHT', 'RIGHT', 'DEL', 'LEFT',
        *[str(random.randint(0, 9)) for _ in range(100)],
        '+',
        *[str(random.randint(0, 9)) for _ in range(9)],
        '=',
    ]

    if conv_seqs:
        total_keys.extend([
            '1', 'SHIFT', '8', 'DOWN', '2', '7', '=',
            'UP', 'LEFT', 'SHIFT', *conv_seqs[-1].keys,
            'LEFT', 'LEFT', 'RIGHT',
        ])
        for seq in reversed(conv_seqs[:-1]):
            keys = seq.keys
            total_keys.append('SHIFT')
            total_keys.extend(keys)
            total_keys.extend(['LEFT', '9', 'DEL', 'LEFT', 'RIGHT'])
        
        total_keys.extend(['DEL', 'DEL'])

        for i in range(max(norm_seqs.keys()) + 1):
            if i in norm_seqs:
                total_keys.extend(norm_seqs[i].keys)
            else:
                total_keys.append('RIGHT')
    
    else:
        for i, seq in sorted(norm_seqs.items(), key=lambda tup: tup[0]):
            total_keys.extend(seq.keys)

    total_keys.extend(str(random.randint(0, 9)) for _ in range(17))
    total_keys.extend(['OPTN', 'UP', '1', '3', 'ALPHA', '∫(', '2', 'x', 'CALC', 'UP', '='])

    print()

    maxlen = len(max(total_keys, key=len))

    for i, key in enumerate(total_keys, 1):
        print(key.ljust(maxlen), end='  ')
        if i % 5 == 0:
            input()

if __name__ == '__main__':
    main()
#!/usr/bin/env python3
import argparse
import logging
import os
from pdgRounding import pdgRound

scriptname = os.path.basename(__file__)
log = logging.getLogger(scriptname)


def main():
    args = parse_args()

    #Do your magic
    log.info(f"Starting {scriptname}")
    with open(args.input) as infile, open(args.output,"w") as outfile:
        for line in infile:
            tokens = line.split()
            numeric_tokens = [t for t in tokens if isfloat(t)]
            if len(numeric_tokens) < 2:
                outfile.write(line)
            elif 'data' in line.lower():
                outfile.write(line)
            elif len(numeric_tokens) %2 ==1:
                print("Line has uneven number of tokens",len(numeric_tokens), line)
            else:
                i, j = 0, 0
                while(i<len(numeric_tokens)):
                    y,e = numeric_tokens[i], numeric_tokens[i+1]
                    y_round, e_round = pdgRound(float(y), float(e), max(float(e), pow(10, 1-args.max_decimals) if args.max_decimals else None))
                    while(tokens[j] != y):
                        j += 1
                    tokens[j] = str(y_round)
                    while(tokens[j] != e):
                        j += 1
                    tokens[j] = str(e_round)
                    i += 2
                newline = " ".join(tokens)+"\n"
                outfile.write(newline)
                
def isfloat(num):
    try:
        float(num)
        return True
    except ValueError:
        return False

def parse_args():
    logchoices = ('DEBUG','INFO','WARNING','ERROR','CRITICAL')
    parser = argparse.ArgumentParser()
    parser.add_argument('--log', choices=logchoices, default='INFO', help='Set log level')
    parser.add_argument('-i','--input', help='Input tex file')
    parser.add_argument('-o','--output', help='Output tex file')
    parser.add_argument('--max-decimals',type=int, default=99, help='Maximum decimals to quote, might get zeroes')
    
    args = parser.parse_args()
    logging.basicConfig(level=args.log)
    return args

if __name__ == "__main__":
    main()

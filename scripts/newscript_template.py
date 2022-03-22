#!/usr/bin/env python3
import argparse
import logging
import os

scriptname = os.path.basename(__file__)
logger = logging.getLogger(scriptname)


def main():
    args = parse_args()

    #Do your magic
    logger.info(f"Starting {scriptname}")

def parse_args():
    logchoices = ('DEBUG','INFO','WARNING','ERROR','CRITICAL')
    parser = argparse.ArgumentParser()
    parser.add_argument('--log', choices=logchoices, default='WARNING', help='Set log level')
    
    args = parser.parse_args()
    logging.basicConfig(level=args.log)
    return args

if __name__ == "__main__":
    main()

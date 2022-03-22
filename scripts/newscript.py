#!/usr/bin/env python3
import argparse
import logging
import os
import shutil

scriptname = os.path.basename(__file__)
logger = logging.getLogger(scriptname)
mygit = os.environ['MYGIT']
template_name = 'newscript_template.py'


def main():
    args = parse_args()

    #Do your magic
    logger.info(f"Starting {scriptname}")
    source = os.path.join(mygit,'scripts',template_name)
    shutil.copy(source, args.scriptname)

def parse_args():
    logchoices = ('DEBUG','INFO','WARNING','ERROR','CRITICAL')
    parser = argparse.ArgumentParser()
    parser.add_argument('--log', choices=logchoices, default='WARNING', help='Set log level')
    parser.add_argument('scriptname', help='Name of the new script')
    
    args = parser.parse_args()
    if not args.scriptname.endswith(".py"):
        args.scriptname += ".py"
    logging.basicConfig(level=args.log)

    return args

if __name__ == "__main__":
    main()


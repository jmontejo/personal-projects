#!/usr/bin/env python3
import argparse
import logging
import os
import shutil
import stat

ownname = os.path.basename(__file__)
logger = logging.getLogger(ownname)
mygit = os.environ['MYGIT']
template = os.path.join(mygit,'scripts','newscript_template.py')
template_stat = os.stat(template)


def main():
    args = parse_args()

    #Do your magic
    logger.info(f"Starting {args.scriptname}")
    if os.path.exists(args.scriptname):
        if args.force:
            logger.warning(f"Will overwrite {args.scriptname}")
        else:
            logger.warning(f"File exists, will not overwrite. Use --force if desired")
            return

    shutil.copy(template, args.scriptname)
    os.chmod(args.scriptname, template_stat.st_mode | stat.S_IEXEC)

def parse_args():
    logchoices = ('DEBUG','INFO','WARNING','ERROR','CRITICAL')
    parser = argparse.ArgumentParser()
    parser.add_argument('--log', choices=logchoices, default='WARNING', help='Set log level')
    parser.add_argument('--force', action="store_true", help='Overwrite file if it already exists')
    parser.add_argument('scriptname', help='Name of the new script')
    
    args = parser.parse_args()
    if not args.scriptname.endswith(".py"):
        args.scriptname += ".py"
    logging.basicConfig(level=args.log)

    return args

if __name__ == "__main__":
    main()


import argparse

parser = argparse.ArgumentParser(prog=__name__,
    description='Creates virtual Python '
    'environments in one or '
    'more target '
    'directories.')
parser.add_argument('dirs', metavar='ENV_DIR', nargs='+',
    help='A directory in which to create the '
    'virtual environment.')
parser.add_argument('--no-setuptools', default=False,
    action='store_true', dest='nodist',
    help="Don't install setuptools or pip in the "
    "virtual environment.")

options = parser.parse_args()
print(options)
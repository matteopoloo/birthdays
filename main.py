#! /usr/bin/env python3
import argparse
from bdpackage.bdmodule import return_birthday

parser = argparse.ArgumentPArser()

return_birthday(sys.argv[1]+" "+sys.argv[2])

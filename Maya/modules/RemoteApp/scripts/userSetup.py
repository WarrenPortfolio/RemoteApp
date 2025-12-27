import os
import sys

import maya

import w

def __init__():
    maya_location = os.path.dirname(sys.executable)
    maya_python_interpreter = os.path.join(maya_location, 'mayapy.exe')

    w.debugger.set_port(w.config.debugger_port_maya)
    w.debugger.set_interpreter(maya_python_interpreter)

if __name__ == '__main__':
    maya.utils.executeDeferred(__init__)
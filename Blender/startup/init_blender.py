import os
import sys

########################################################################
#                     install shared site-packages                     #
########################################################################

def install_shared_site_pacakages():
    current_file_dir = os.path.dirname(os.path.abspath(__file__))
    shared_site_packages_dir = os.path.join(current_file_dir, '..', 'Python', 'site-packages')
    shared_site_packages_dir = os.path.normpath(shared_site_packages_dir)
    sys.path.append(shared_site_packages_dir)

install_shared_site_pacakages()

########################################################################

import bpy
import w

# +--------------------------------------------------------------------+
# |                          RPC Task Manager                          |
# +--------------------------------------------------------------------+

def tick():
    w.rpc.TaskManager.process()
    return 0.1

def init():
    bpy.app.timers.register(tick, persistent=True)
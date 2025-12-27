bl_info = {
    "name": "RemoteApp"
}

import bpy
import w

from . import rpc_blender

def tick():
    w.rpc.TaskManager.process()
    return 0.1


def register():
    rpc_blender.init()
    bpy.app.timers.register(tick, persistent=True)


def unregister():
    pass


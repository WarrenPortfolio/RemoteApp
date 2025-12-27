import unreal

import w

from . import rpc_unreal

def tick(delta_time):
    w.rpc.TaskManager.process()

def init():
    rpc_unreal.init()
    unreal.register_slate_post_tick_callback(tick)
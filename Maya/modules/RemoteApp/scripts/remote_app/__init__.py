from maya.api import OpenMaya

import w

from . import rpc_maya

def tick(client_data):
    w.rpc.TaskManager.process()


def init():
    rpc_maya.init()
    OpenMaya.MEventMessage.addEventCallback('idleVeryLow', tick)

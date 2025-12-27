import w

class BlenderServer(w.rpc.Server):
    def __init__(self):
        super().__init__('Blender', w.config.rpc_port_blender)

def init():
    w.rpc.init_server(BlenderServer)
    w.rpc.init_clients(w.rpc.Apps.BLENDER)
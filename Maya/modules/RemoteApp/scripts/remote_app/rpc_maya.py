import w

class MayaServer(w.rpc.Server):
    def __init__(self):
        super().__init__('Maya', w.config.rpc_port_maya)

def init():
    w.rpc.init_server(MayaServer)
    w.rpc.init_clients(w.rpc.Apps.MAYA)
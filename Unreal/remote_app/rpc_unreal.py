import w

class UnrealServer(w.rpc.Server):
    def __init__(self):
        super().__init__('Unreal', w.config.rpc_port_unreal)

def init():
    w.rpc.init_server(UnrealServer)
    w.rpc.init_clients(w.rpc.Apps.UNREAL)
# simple_topology_v2.py
from mininet.topo import Topo
from mininet.net import Mininet
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel
from mininet.node import Controller

class SingleSwitchTopo(Topo):
    "Single switch connected to two hosts."
    def build(self):
        # Add switch
        s1 = self.addSwitch('s1')
        
        # Add hosts with specific MACs and IPs
        host1 = self.addHost('h1', 
                             ip='10.0.0.1/24', 
                             mac='00:00:00:00:00:01')
        host2 = self.addHost('h2', 
                             ip='10.0.0.2/24', 
                             mac='00:00:00:00:00:02')
        
        # Create links
        self.addLink(host1, s1)
        self.addLink(host2, s1)

def run():
    # Create topology
    topo = SingleSwitchTopo()
    
    # Create network with no controller (we'll use POX)
    net = Mininet(topo=topo, link=TCLink, controller=None)
    
    # Start the network
    net.start()
    
    # Get references to hosts for easier testing
    h1 = net.get('h1')
    h2 = net.get('h2')
    
    print("\n" + "="*50)
    print("SDN Network with POX Controller Ready")
    print("="*50)
    print(f"h1: {h1.IP()} ({h1.MAC()})")
    print(f"h2: {h2.IP()} ({h2.MAC()})")
    print("\nCommands to run in separate terminal:")
    print("1. cd pox")
    print("2. source pox-venv/bin/activate") 
    print("3. ./pox.py --verbose openflow.of_01 arp_handler")
    print("\nThen in Mininet CLI:")
    print("mininet> s1 ovs-vsctl set-controller s1 tcp:127.0.0.1:6633")
    print("mininet> h1 ping h2")
    print("="*50 + "\n")
    
    # Start CLI
    CLI(net)
    
    # Cleanup
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    run()
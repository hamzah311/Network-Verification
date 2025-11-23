from mininet.net import Mininet
from mininet.topolib import TreeTopo
from mininet.node import Controller
import pytest

@pytest.fixture(scope="module")
def network():
    """Setup and teardown Mininet network"""
    topo = TreeTopo(depth=2, fanout=2)  # simple tree topology
    net = Mininet(topo=topo, controller=Controller)
    net.start()
    yield net
    net.stop()

def test_ping(network):
    """Test connectivity between two hosts"""
    h1, h2 = network.hosts[0], network.hosts[1]
    result = h1.cmd("ping -c 1 %s" % h2.IP())
    assert "1 packets transmitted, 1 received" in result

def test_throughput(network):
    """Test bandwidth using iperf"""
    h1, h2 = network.hosts[0], network.hosts[2]
    result = network.iperf((h1, h2))
    bw = float(result[0].split()[0])  # Extract bandwidth value
    assert bw > 0.1  # at least 0.1 Mbps

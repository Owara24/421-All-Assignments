# /*
#  * This program is free software; you can redistribute it and/or modify
#  * it under the terms of the GNU General Public License version 2 as
#  * published by the Free Software Foundation;
#  *
#  * This program is distributed in the hope that it will be useful,
#  * but WITHOUT ANY WARRANTY; without even the implied warranty of
#  * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  * GNU General Public License for more details.
#  *
#  * You should have received a copy of the GNU General Public License
#  * along with this program; if not, write to the Free Software
#  * Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA
#  */

from ns import ns

# // Default Network Topology
# //
# //       10.1.1.0
# // n0 -------------- n1
# //    point-to-point
# //


# Packet sizes to test
packet_sizes = [128, 256, 512, 1024, 2048]

throughputs = {}

for size in packet_sizes:
    print("\n==============================")
    print("Running simulation for PacketSize =", size)
    print("==============================")

    nodes = ns.network.NodeContainer()
    nodes.Create(2)

    pointToPoint = ns.point_to_point.PointToPointHelper()
    pointToPoint.SetDeviceAttribute("DataRate", ns.core.StringValue("5Mbps"))
    pointToPoint.SetChannelAttribute("Delay", ns.core.StringValue("2ms"))
    devices = pointToPoint.Install(nodes)

    stack = ns.internet.InternetStackHelper()
    stack.Install(nodes)

    address = ns.internet.Ipv4AddressHelper()
    address.SetBase(ns.network.Ipv4Address("10.1.1.0"),
                    ns.network.Ipv4Mask("255.255.255.0"))
    interfaces = address.Assign(devices)

    echoServer = ns.applications.UdpEchoServerHelper(9)
    serverApps = echoServer.Install(nodes.Get(1))
    serverApps.Start(ns.core.Seconds(1.0))
    serverApps.Stop(ns.core.Seconds(20.0))

    server_ip = interfaces.GetAddress(1).ConvertTo()
    echoClient = ns.applications.UdpEchoClientHelper(server_ip, 9)
    echoClient.SetAttribute("MaxPackets", ns.core.UintegerValue(1))
    echoClient.SetAttribute("Interval", ns.core.TimeValue(ns.core.Seconds(1.0)))
    echoClient.SetAttribute("PacketSize", ns.core.UintegerValue(size))

    clientApps = echoClient.Install(nodes.Get(0))
    clientApps.Start(ns.core.Seconds(2.0))
    clientApps.Stop(ns.core.Seconds(20.0))

    flowmon_helper = ns.flow_monitor.FlowMonitorHelper()
    monitor = flowmon_helper.InstallAll()

    ns.core.Simulator.Stop(ns.core.Seconds(20.0))
    ns.core.Simulator.Run()

    monitor.CheckForLostPackets()
    classifier = flowmon_helper.GetClassifier()

    for flow_id, st in monitor.GetFlowStats():
        flow = classifier.FindFlow(flow_id)
        if st.rxBytes > 0:
            throughput = (st.rxBytes * 8) / 18      
            throughputs[size] = throughput
            print(f"Throughput for Packet Size {size}: {throughput} bps")

    ns.core.Simulator.Destroy()

print("\n======= FINAL RESULTS =======")
for size, thr in throughputs.items():
    print(f"Packet Size {size} bytes -> Throughput = {thr} bps")
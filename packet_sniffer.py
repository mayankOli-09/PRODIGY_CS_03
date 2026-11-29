"""
Educational Packet Sniffer Tool
--------------------------------
Captures and analyzes network packets for learning purposes.

IMPORTANT:
Use this tool only on networks and devices you own or have
explicit permission to monitor. Do not capture traffic on
public, shared, school, or workplace networks without authorization.
"""

from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw, conf
import sys


MAX_PAYLOAD_BYTES = 64
MAX_PACKETS = 20


def get_interfaces():
    """Return available network interfaces."""
    try:
        return conf.ifaces.values()
    except Exception:
        return []
def choose_interface():
    """Let the user select a network interface."""
    interfaces = list(get_interfaces())

    if not interfaces:
        print("No network interfaces found.")
        sys.exit(1)

    print("\nAvailable Network Interfaces:")
    print("-" * 60)

    for index, interface in enumerate(interfaces, start=1):
        name = getattr(interface, "name", None) or str(interface)
        description = getattr(interface, "description", "")
        print(f"{index}. {name}")

        if description:
            print(f"   {description}")

    print("-" * 60)

    try:
        choice = int(input("Select interface number: "))

        if choice < 1 or choice > len(interfaces):
            raise ValueError

    except ValueError:
        print("Invalid interface selection.")
        sys.exit(1)

    return interfaces[choice - 1]

def clean_payload(payload):
    """Convert packet payload into a readable preview."""
    if not payload:
        return "No payload data"

    try:
        raw_bytes = bytes(payload)
    except Exception:
        return "Unable to decode payload"

    preview = raw_bytes[:MAX_PAYLOAD_BYTES]

    readable = "".join(
        chr(byte) if 32 <= byte <= 126 else "."
        for byte in preview
    )

    if len(raw_bytes) > MAX_PAYLOAD_BYTES:
        readable += f"... ({len(raw_bytes) - MAX_PAYLOAD_BYTES} more bytes)"

    return readable


def analyze_packet(packet):
    """Display useful information from a captured packet."""
    print("\n" + "=" * 70)
    print("PACKET CAPTURED")
    print("=" * 70)

    if IP in packet:
        ip_layer = packet[IP]

        print(f"Source IP:       {ip_layer.src}")
        print(f"Destination IP:  {ip_layer.dst}")
        print(f"IP Protocol:     {ip_layer.proto}")
        print(f"Packet Length:   {len(packet)} bytes")

        if TCP in packet:
            tcp_layer = packet[TCP]
            print(f"Protocol:        TCP")
            print(f"Source Port:     {tcp_layer.sport}")
            print(f"Destination Port:{tcp_layer.dport}")
            print(f"TCP Flags:       {tcp_layer.flags}")

        elif UDP in packet:
            udp_layer = packet[UDP]
            print(f"Protocol:        UDP")
            print(f"Source Port:     {udp_layer.sport}")
            print(f"Destination Port:{udp_layer.dport}")

        elif ICMP in packet:
            icmp_layer = packet[ICMP]
            print(f"Protocol:        ICMP")
            print(f"ICMP Type:       {icmp_layer.type}")
            print(f"ICMP Code:       {icmp_layer.code}")

        else:
            print("Protocol:        Other IP-based protocol")

    else:
        print("Non-IP packet captured.")
        print(f"Packet Summary:  {packet.summary()}")
        print(f"Packet Length:   {len(packet)} bytes")

    if Raw in packet:
        print(f"Payload Preview: {clean_payload(packet[Raw])}")
    else:
        print("Payload Preview: No payload data")

    print("=" * 70)


def main():
    print("==============================================")
    print("       EDUCATIONAL PACKET SNIFFER TOOL")
    print("==============================================")
    print("Use only on authorized networks and devices.")
    print("This tool is intended for learning and analysis.")
    print("==============================================")

    interface = choose_interface()

    print("\nSelect protocol filter:")
    print("1. All protocols")
    print("2. TCP only")
    print("3. UDP only")
    print("4. ICMP only")

    choice = input("Enter choice (1-4): ").strip()

    filters = {
        "1": None,
        "2": "tcp",
        "3": "udp",
        "4": "icmp"
    }

    if choice not in filters:
        print("Invalid choice.")
        sys.exit(1)

    packet_filter = filters[choice]

    print(f"\nCapturing {MAX_PACKETS} packets...")
    print("Press Ctrl + C to stop early.\n")

    try:
        packets = sniff(
            iface=interface,
            filter=packet_filter,
            count=MAX_PACKETS,
            prn=analyze_packet,
            store=False
        )

        print(f"\nCapture complete. {len(packets)} packets analyzed.")

    except KeyboardInterrupt:
        print("\nCapture stopped by user.")

    except PermissionError:
        print("\nPermission denied.")
        print("Run Command Prompt or Terminal as Administrator.")

    except Exception as error:
        print(f"\nError while capturing packets: {error}")


if __name__ == "__main__":
    main()
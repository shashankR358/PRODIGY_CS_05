def analyze_packets(filename):
    try:
        with open(filename, "r") as file:
            packets = file.readlines()

        print("=" * 50)
        print("NETWORK PACKET ANALYZER")
        print("=" * 50)

        for count, packet in enumerate(packets, start=1):
            source, destination, protocol, payload = packet.strip().split(",")

            print(f"\nPacket #{count}")
            print("-" * 30)
            print("Source IP      :", source)
            print("Destination IP :", destination)
            print("Protocol       :", protocol)
            print("Payload        :", payload)

    except FileNotFoundError:
        print("Packet file not found!")

analyze_packets("packets.txt")
import socket
import threading
import argparse
import time

open_ports = []
lock = threading.Lock()

def scan(target, port, timeout):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)

    try:
        if s.connect_ex((target, port)) == 0:
            with lock:
                open_ports.append(port)
            try:
                s.send(b"Hello\r\n")
                banner = s.recv(1024)
                print(f"[OPEN] Port {port} | Banner: {banner.decode().strip()}")
            except:
                print(f"[OPEN] Port {port}")
    except:
        pass

    s.close()


def main():
    parser = argparse.ArgumentParser(description="Simple Multi-threaded Port Scanner")
    parser.add_argument("target", help="Target IP address")
    parser.add_argument("-s", "--start", type=int, default=1, help="Start port (default: 1)")
    parser.add_argument("-e", "--end", type=int, default=1024, help="End port (default: 1024)")
    parser.add_argument("-t", "--timeout", type=float, default=0.5, help="Timeout (default: 0.5s)")

    args = parser.parse_args()

    print(f"\nScanning {args.target} from port {args.start} to {args.end}")
    print("-" * 50)

    start_time = time.time()

    threads = []

    for port in range(args.start, args.end + 1):
        thread = threading.Thread(target=scan, args=(args.target, port, args.timeout))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.time()

    print("\nScan Complete!")
    print("Open Ports:", open_ports)
    print(f"Time Taken: {round(end_time - start_time, 2)} seconds")


if __name__ == "__main__":
    main()
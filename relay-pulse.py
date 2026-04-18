import serial
import time
import argparse

# ================== DEFAULT CONFIG ==================
DEFAULT_PORT = "COM5"   # ←←←←←← CHANGE THIS TO YOUR ACTUAL COM PORT
BAUD_RATE = 9600
# ===================================================

def send_command(ser, cmd):
    """Send AT command and return the device's reply"""
    ser.write((cmd + "\r\n").encode('ascii'))
    time.sleep(0.08)
    response = ser.readline().decode(errors='ignore').strip()
    return response

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Control DSD TECH SH-UR01A USB Relay")
    parser.add_argument("--on", action="store_true", help="Turn relay ON permanently")
    parser.add_argument("--off", action="store_true", help="Turn relay OFF")
    parser.add_argument("--pulse", type=int, metavar="MS", help="Turn relay ON for X milliseconds then OFF (e.g. --pulse 100)")
    parser.add_argument("--test", action="store_true", help="Test connection")
    parser.add_argument("--port", default=DEFAULT_PORT, help=f"COM port (default: {DEFAULT_PORT})")

    args = parser.parse_args()

    # Open the serial port
    try:
        ser = serial.Serial(args.port, BAUD_RATE, timeout=1)
        print(f"✅ Connected to {args.port}")
    except Exception as e:
        print(f"❌ Failed to open {args.port}: {e}")
        print("   Check Device Manager → Ports (COM & LPT)")
        exit(1)

    try:
        if args.test:
            reply = send_command(ser, "AT")
            print(f"Device replied: {reply or 'OK (normal)'}")

        elif args.pulse:
            if args.pulse < 10:
                print("⚠️  Pulse too short (minimum recommended 10ms)")
            print(f"🔄 Pulsing relay ON for {args.pulse} ms...")
            send_command(ser, "AT+CH1=1")
            time.sleep(args.pulse / 1000.0)      # convert ms to seconds
            send_command(ser, "AT+CH1=0")
            print("✅ Pulse finished – relay is now OFF")

        elif args.on:
            send_command(ser, "AT+CH1=1")
            print("✅ RELAY TURNED ON permanently (use --off to turn off)")

        elif args.off:
            send_command(ser, "AT+CH1=0")
            print("❌ RELAY TURNED OFF")

        else:
            print("Usage examples:")
            print("   python relay.py --pulse 100     # 100ms pulse (what you asked for)")
            print("   python relay.py --pulse 500     # 0.5 second pulse")
            print("   python relay.py --on")
            print("   python relay.py --off")
            print("   python relay.py --test")
            print("   python relay.py --port COM10 --pulse 50")

    finally:
        ser.close()
        print("Serial port closed.")
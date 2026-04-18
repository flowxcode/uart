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
    time.sleep(0.08)                    # small delay for reliable response
    response = ser.readline().decode(errors='ignore').strip()
    return response

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Control DSD TECH SH-UR01A USB Relay")
    parser.add_argument("--on", action="store_true", help="Turn relay ON (connects COM + NO wires)")
    parser.add_argument("--off", action="store_true", help="Turn relay OFF (disconnects wires)")
    parser.add_argument("--test", action="store_true", help="Test connection with AT command")
    parser.add_argument("--port", default=DEFAULT_PORT, help=f"COM port (default: {DEFAULT_PORT})")

    args = parser.parse_args()

    # Open the serial port (only once)
    try:
        ser = serial.Serial(args.port, BAUD_RATE, timeout=1)
        print(f"✅ Connected to {args.port} at {BAUD_RATE} baud")
    except Exception as e:
        print(f"❌ Failed to open port {args.port}: {e}")
        print("   → Check Device Manager → Ports (COM & LPT) for the correct COM number")
        exit(1)

    try:
        if args.test:
            print("Testing connection...")
            reply = send_command(ser, "AT")
            print(f"Device replied: {reply or 'No response (OK is normal)'}")

        elif args.on:
            reply = send_command(ser, "AT+CH1=1")
            print("✅ RELAY TURNED **ON**  →  the two wires are now electrically CONNECTED")
            print(f"Device reply: {reply}")

        elif args.off:
            reply = send_command(ser, "AT+CH1=0")
            print("❌ RELAY TURNED **OFF** →  the two wires are now DISCONNECTED")
            print(f"Device reply: {reply}")

        else:
            print("No command given. Usage examples:")
            print("   python relay.py --on")
            print("   python relay.py --off")
            print("   python relay.py --test")
            print("   python relay.py --port COM10 --on")

    finally:
        ser.close()
        print("Serial port closed.")
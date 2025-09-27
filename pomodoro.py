import time, argparse

def timer(minutes, label):
    secs = int(minutes*60)
    while secs:
        m, s = divmod(secs, 60)
        print(f"{label}: {m:02d}:{s:02d}", end="\r")
        time.sleep(1)
        secs -= 1
    print(f"\n{label} done!")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", type=int, default=25)
    ap.add_argument("--break", dest="rest", type=int, default=5)
    ap.add_argument("--cycles", type=int, default=4)
    args = ap.parse_args()
    for i in range(1, args.cycles+1):
        print(f"Cycle {i}/{args.cycles}")
        timer(args.work, "Work")
        if i < args.cycles:
            timer(args.rest, "Break")

if __name__ == "__main__":
    main()

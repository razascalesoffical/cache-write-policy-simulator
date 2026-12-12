from cache import Cache

def ask(prompt):
    return input(prompt).strip().lower() == "y"

def main():
    wb = ask("Write-back? (y/n): ")
    wa = ask("Write-allocate? (y/n): ")
    c = Cache(size=64, block=16, ways=2, write_back=wb, write_allocate=wa)
    print("Commands: R 0 | W 32 | q (quit)")
    while True:
        parts = input("> ").upper().split()
        if parts == ["Q"]:
            break
        if len(parts) != 2 or parts[0] not in ("R", "W") or not parts[1].isdigit():
            print("Format: R <address> ya W <address>")
            continue
        before = c.hits
        c.access(parts[0], int(parts[1]))
        print("HIT" if c.hits > before else "MISS",
              f"| mem read={c.mem_reads}B write={c.mem_writes}B")
        for i, s in enumerate(c.sets):
            blocks = [f"tag {t}{' (dirty)' if d else ''}" for t, d in s.items()]
            print(f"  set {i}: {blocks}")
    c.flush()
    print(f"Final: hits={c.hits} misses={c.misses} read={c.mem_reads}B write={c.mem_writes}B")

if __name__ == "__main__":
    main()
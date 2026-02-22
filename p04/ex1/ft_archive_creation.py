def main() -> None:
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===")
    filename = "new_discovery.txt"
    print(f"\nInitializing new storage unit: {filename}")
    try:
        f = open(filename, "w")
    except Exception as e:
        print(f"ERROR: Unable to create storage unit. ({e})")
        return
    print("Storage unit created successfully...\n")
    print("Inscribing preservation data...")

    data = [
        "New quantum algorithm discovered",
        "Efficiency increased by 347%",
        "Archived by Data Archivist trainee"
    ]
    i = 1
    for line in data:
        l: str = f"[ENTRY {i:03}] {line}"
        f.write(l + "\n")
        print(l)
        i += 1

    f.close()
    print("\nData inscription complete. Storage unit sealed.")
    print(f"Archive '{filename}' ready for long-term preservation.")


if __name__ == "__main__":
    main()

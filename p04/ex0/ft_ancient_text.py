def main() -> None:
    filename = "ancient_fragment.txt"

    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print(f"Accessing Storage Vault: {filename}")

    try:
        f = open(filename, 'r')
    except (FileNotFoundError, IsADirectoryError):
        print("ERROR: Storage vault not found.")
        return
    print("Connection established...\n")
    print("RECOVERED DATA:")
    data = f.read()
    print(data)
    f.close()
    print("\nData recovery complete. Storage unit disconnected.")


if __name__ == "__main__":
    main()

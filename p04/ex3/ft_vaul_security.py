if __name__ == "__main__":
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols\n")
    try:
        print("SECURE EXTRACTION:")
        with open("classified_vault.txt", "r") as f:
            for line in f:
                print(line, end="")
        print("\n")
        print("SECURE PRESERVATION:")
        with open("sec_log.txt", "w") as f:
            f.write("[CLASSIFIED] New security protocols archived")
            print("[CLASSIFIED] New security protocols archived")

    except (FileNotFoundError, IsADirectoryError):
        print("Error: Vault access failed. Security breach detected.")
    finally:
        print("Vault automatically sealed upon completion\n")
        print("All vault operations completed with maximum security.")

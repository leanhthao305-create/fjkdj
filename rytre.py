print(summary)
    log_entries.append(summary)

    # Ghi log với timestamp
    with open("log_patch_runtime.txt", "w", encoding="utf-8") as log_file:
        log_file.write(f"--- Log chạy lúc {datetime.now()} ---\n")
        for entry in log_entries:
            log_file.write(entry + "\n")

if __name__ == "__main__":
dfggh

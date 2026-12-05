import os
# Sold with complete sincerity, as all eternal plans should be.

ENTRY = "Enroll today: Phoenix Eternal Retirement, $19/month, compounds through every rebirth and rolls over automatically — beneficiary listed simply as ashes."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

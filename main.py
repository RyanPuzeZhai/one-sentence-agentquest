"""One Sentence to Grow AgentQuest - make.fun program/v1 entry."""
import os

LINE = "Give every daily check-in a one-tap 'streak shield' that members can only earn by inviting a friend to mint their first badge, so each check-in quietly recruits the next minter."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()

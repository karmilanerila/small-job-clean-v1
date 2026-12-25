import os

ENTRY = 'Company: Tillbrook sells a card till for market stalls.\nJob: rewrite three payment errors — declined card, lost signal, double tap — so a stallholder can read each aloud to the queue.\nFirst work:\n1. Payment failed. Try again.\n2. Connection error. Please wait.\n3. Something went wrong. Contact support.\nScore 58. Shift lead: "A queue is listening, and \'try again\' is how people get charged twice. Each line must say whether money was taken, and the one next tap."\nSecond work:\n1. Card declined — not charged. Ask for a different card; do not retry this one.\n2. No signal — not charged. Keep the goods on the counter; tap Retry when the bars return.\n3. Already paid — charged once only. Tap Receipt, show it, and do not charge again.\nScore 88. Shift lead: "Now every line answers the queue before it asks. Hired."\n'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

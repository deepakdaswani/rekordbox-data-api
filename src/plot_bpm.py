import argparse
import matplotlib.pyplot as plt

from src.db import get_connection, get_bpm_progression


def plot_bpm(set_id: int,  save_path: str | None = None):
    conn = get_connection()
    data = get_bpm_progression(conn, set_id)
    conn.close()

    if not data:
        print("No BPM data found")
        return

    track_numbers = [row["track_number"] for row in data]
    bpms = [row["bpm"] for row in data]

    plt.figure()
    plt.plot(track_numbers, bpms)

    plt.xlabel("Track Number")
    plt.ylabel("BPM")
    plt.title(f"BPM Progression - Set {set_id}")

    if save_path:
        plt.savefig(save_path)
        print(f"Saved to {save_path}")
    else:
        plt.show()



def main():
    parser = argparse.ArgumentParser(description="Plot BPM progression for a set")
    parser.add_argument("set_id", type=int, help="Set ID")
    parser.add_argument("--save", help="Path to save the plot")
    args = parser.parse_args()

    plot_bpm(args.set_id, args.save)

if __name__ == "__main__":
    main()